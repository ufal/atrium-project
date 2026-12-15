#!/usr/bin/env python3
"""docproc_assemble.py — the pipeline's assemble step for a mixed PDF, as the E2E lanes and the cluster
checks run it (docproc 1.1, the draft in ARUP-CAS/aiscr-docs-pipeline#21; routing in #22).

digital-convert reports what it finds on every page; the pipeline (Temporal) chooses the pages the ATR
reads (`forced`), the ATR reads the document with those pages forced, and this step builds the ONE docproc
that is stored, one source per page, in the original's page order:

  * a forced page is the ATR's page: route `atr`, `forced: true`, `forced_reason` the caller's reason,
    `reason` the ATR's own when it gives one. The ATR must return it; a forced page the ATR did not
    return is an error, never a gap;
  * any other page is digital-convert's: route `digital-convert` with its page, or `empty` for a page it
    verified blank. A page digital-convert routes `atr` that was not forced is an error: nobody read it;
  * `text_layer_verdict` is digital-convert's, for every page; `pageCount` the original's, which both
    producers must agree on;
  * the ATR's current output (ARUP-CAS/aiscr-atr at 91214a1) is normalised to 1.1: its routes
    (`forced`, `ocr`, `digital`) are replaced by the stored page's, a line's `bbox_precision` becomes
    `bboxPrecision`, a line without a box becomes `absent`, and the routing's `text_layer` boolean and
    classifier fields are dropped. A line that says nothing of its box's precision is an error, never
    `measured`;
  * **the caption check** (#22, page 4): a digital-convert caption on a forced page whose first line the
    ATR's text of that page does not hold adds `warnings: ["possible_caption_loss"]` to the page's routing
    entry. A warning never stops the job; AMČR finds the page by it in the stored docproc. The line is
    held when it occurs in the page's text, both folded (case, diacritics and white space ignored), or when
    a stretch of that text as long as the line matches it to `CAPTION_MATCH` (`difflib`) and holds all of its
    numbers: OCR's letter errors and line breaks do not warn (the cluster run of 15 December warned on 18 of
    44 pages with every caption read), a sibling caption with another number (`Obr. 48` for a lost `Obr. 46`)
    does not hide a loss.

The output is validated against the docproc 1.1 schema (`--schema`, digital-convert's vendored copy);
an invalid result is an error and nothing is written. With `--paradata-dir` the step records its run
(`atrium_paradata`, joining the job crate `ATRIUM_PARADATA_JOB` names): digital-convert's docproc as
`atr/docproc-json` and the ATR's as `docproc-atr`, both read and not stored, and the assembled docproc as
the stored `atr/docproc-json`, each by its SHA-512 (aiscr-docs-pipeline#13).

Usage:
    python tools/e2e/docproc_assemble.py work/docproc/scan_page-pdf.docproc.json \\
        work/docproc/scan_page-pdf.atr.docproc.json --forced 2=no_text_layer \\
        --schema work/digital-convert-src/schemas/docproc/1.1/docproc.schema.json \\
        --out work/docproc/scan_page-pdf.assembled.docproc.json --report work/docproc/scan_page-pdf.assemble.json

Without `--forced`, the forced pages are those digital-convert routes `atr`, each with its `reason`.
Exit 0 when written, 1 when the inputs cannot be assembled (every problem is printed), 2 for a usage error.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

_SHARED_DIR = Path(__file__).resolve().parents[2] / "docs" / "templates" / "shared"

VERSION = "1.1"
PROGRAM = "docproc-assemble"
REPOSITORY = "https://github.com/ufal/atrium-project"
#: The only page warning docproc 1.1 knows.
CAPTION_LOSS = "possible_caption_loss"
#: How closely a stretch of the ATR's page text must match a caption's first line (`difflib` ratio, folded
#: texts) for the caption to count as read; the stretch must also hold all of the line's numbers.
CAPTION_MATCH = 0.85
#: A stored page's keys (docproc 1.1 `Page`); anything else of the ATR's page is dropped.
PAGE_KEYS = (
    "pageNumber",
    "width",
    "height",
    "coordinateUnit",
    "rotation",
    "renderDpi",
    "pixelRatio",
    "language",
    "blocks",
    "userUnit",
)
PRECISIONS = ("measured", "derived", "absent")
_SPACE = re.compile(r"\s+")


class AssembleError(ValueError):
    """The inputs cannot be assembled; `problems` lists every reason."""

    def __init__(self, problems: List[str]) -> None:
        super().__init__("; ".join(problems))
        self.problems = problems


def _routing(docproc: Dict[str, Any]) -> Dict[int, Dict[str, Any]]:
    rows = ((docproc.get("metadata") or {}).get("routing") or {}).get("pages") or []
    return {int(row["page"]): row for row in rows if isinstance(row, dict) and isinstance(row.get("page"), int)}


def _pages(docproc: Dict[str, Any]) -> Dict[int, Dict[str, Any]]:
    return {int(p["pageNumber"]): p for p in docproc.get("pages") or [] if isinstance(p, dict)}


def _norm(text: str) -> str:
    return _SPACE.sub(" ", str(text or "")).strip().casefold()


def _block_text(block: Dict[str, Any]) -> str:
    lines = [str(line.get("text") or "") for line in block.get("lines") or [] if isinstance(line, dict)]
    return "\n".join(lines) if lines else str(block.get("content") or "")


def _page_text(page: Dict[str, Any]) -> str:
    return _norm(" ".join(_block_text(b) for b in page.get("blocks") or [] if isinstance(b, dict)))


def captions(page: Optional[Dict[str, Any]]) -> List[str]:
    """The first line of each caption block digital-convert found on the page."""
    out = []
    for block in (page or {}).get("blocks") or []:
        if isinstance(block, dict) and block.get("type") == "caption":
            first = _block_text(block).strip().splitlines()
            if first and first[0].strip():
                out.append(first[0].strip())
    return out


def _fold(text: str) -> str:
    """Case, diacritics and white space ignored: OCR's commonest slips in a Czech caption (ř read as r)."""
    decomposed = unicodedata.normalize("NFD", str(text or ""))
    return _norm("".join(ch for ch in decomposed if not unicodedata.combining(ch)))


def caption_found(first_line: str, page_text: str, threshold: float = CAPTION_MATCH) -> bool:
    """Whether the ATR's text of a page holds a caption's first line (see the module docstring)."""
    line, text = _fold(first_line), _fold(page_text)
    if not line or line in text:
        return True
    wanted = re.findall(r"\d+", line)
    for start in [0] + [m.end() for m in re.finditer(" ", text)]:
        stretch = text[start : start + len(line)]
        held = re.findall(r"\d+", stretch)
        if all(n in held for n in wanted) and SequenceMatcher(None, line, stretch, autojunk=False).ratio() >= threshold:
            return True
    return False


def lost_captions(digital_page: Optional[Dict[str, Any]], atr_page: Dict[str, Any]) -> List[str]:
    """digital-convert's captions whose first line the ATR's text of the page does not hold."""
    text = _page_text(atr_page)
    return [caption for caption in captions(digital_page) if not caption_found(caption, text)]


def _normalise_line(line: Dict[str, Any], where: str, problems: List[str]) -> Dict[str, Any]:
    out = {k: v for k, v in line.items() if k not in ("bbox_precision", "bboxPrecision", "bbox")}
    precision = line.get("bboxPrecision", line.get("bbox_precision"))
    box = line.get("bbox")
    if box is None:
        precision = "absent"
    elif precision not in PRECISIONS or precision == "absent":
        problems.append(f"{where}: a line with a box says {precision!r} of its precision (measured or derived)")
        precision = "derived"
    if box is not None:
        out["bbox"] = box
    out["bboxPrecision"] = precision
    return out


def normalise_atr_page(page: Dict[str, Any], problems: List[str]) -> Dict[str, Any]:
    """The ATR's page in the 1.1 shape (see the module docstring)."""
    out = {k: page[k] for k in PAGE_KEYS if k in page}
    blocks = []
    for block in page.get("blocks") or []:
        if not isinstance(block, dict):
            continue
        entry = dict(block)
        if "lines" in entry:
            where = f"page {page.get('pageNumber')} block {block.get('id')}"
            entry["lines"] = [_normalise_line(ln, where, problems) for ln in entry["lines"] if isinstance(ln, dict)]
            if not entry["lines"]:
                del entry["lines"]
        blocks.append(entry)
    out["blocks"] = blocks
    return out


def default_forced(digital: Dict[str, Any]) -> Dict[int, str]:
    """digital-convert's `atr` pages, each with its reason's code (the part before `:`)."""
    return {
        n: str(row.get("reason") or "needs_atr").split(":")[0].strip() or "needs_atr"
        for n, row in _routing(digital).items()
        if row.get("route") == "atr"
    }


def assemble(
    digital: Dict[str, Any], atr: Optional[Dict[str, Any]], forced: Dict[int, str]
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """The stored docproc and a report (pages per source, warnings, the ATR's own routes)."""
    problems: List[str] = []
    count = digital.get("pageCount")
    if not isinstance(count, int) or count < 1:
        raise AssembleError([f"digital-convert's docproc has pageCount {count!r}"])
    d_routes, d_pages = _routing(digital), _pages(digital)
    a_routes, a_pages = (_routing(atr), _pages(atr)) if atr else ({}, {})
    if forced and atr is None:
        problems.append(f"pages {sorted(forced)} are forced, but there is no ATR docproc")
    if atr is not None and atr.get("pageCount") not in (None, count):
        problems.append(f"the ATR counts {atr.get('pageCount')} pages, digital-convert {count}")
    outside = sorted(n for n in forced if not 1 <= n <= count)
    if outside:
        problems.append(f"forced pages {outside} are outside 1..{count}")
    routing: List[Dict[str, Any]] = []
    pages: List[Dict[str, Any]] = []
    report: Dict[str, Any] = {
        "pageCount": count,
        "pages": {"digital-convert": [], "atr": [], "empty": []},
        "warnings": {},
        "lost_captions": {},
        "atr_routes": {},
    }
    for number in range(1, count + 1):
        d_row = d_routes.get(number)
        if d_row is None:
            problems.append(f"page {number}: digital-convert's routing has no entry")
            continue
        verdict = d_row.get("text_layer_verdict")
        a_row = a_routes.get(number)
        if a_row is not None:
            report["atr_routes"][str(number)] = f"{a_row.get('route')}: {a_row.get('reason') or ''}".rstrip(": ")
        entry: Dict[str, Any] = {"page": number}
        if number in forced:
            a_page = a_pages.get(number)
            if a_page is None or not a_page.get("blocks"):
                problems.append(
                    f"page {number} was forced, but the ATR returned no page for it "
                    f"(its route: {report['atr_routes'].get(str(number), 'none')})"
                )
                continue
            page = normalise_atr_page(a_page, problems)
            entry.update(route="atr", text_layer_verdict=verdict, forced=True, forced_reason=forced[number])
            if a_row is not None and a_row.get("reason"):
                entry["reason"] = str(a_row["reason"])
            lost = lost_captions(d_pages.get(number), page)
            if lost:
                entry["warnings"] = [CAPTION_LOSS]
                report["warnings"][str(number)] = [CAPTION_LOSS]
                report["lost_captions"][str(number)] = len(lost)
            pages.append(page)
            report["pages"]["atr"].append(number)
        elif d_row.get("route") == "digital-convert":
            page = d_pages.get(number)
            if page is None:
                problems.append(f"page {number} is routed digital-convert, but digital-convert has no page for it")
                continue
            entry.update(route="digital-convert", text_layer_verdict=verdict, forced=False)
            if d_row.get("reason"):
                entry["reason"] = str(d_row["reason"])
            pages.append(page)
            report["pages"]["digital-convert"].append(number)
        elif d_row.get("route") == "empty":
            entry.update(route="empty", text_layer_verdict=verdict, forced=False)
            if d_row.get("reason"):
                entry["reason"] = str(d_row["reason"])
            report["pages"]["empty"].append(number)
        else:
            problems.append(
                f"page {number}: digital-convert routes it {d_row.get('route')!r} ({d_row.get('reason') or 'no reason'}), "
                "but it was not forced: nobody read it"
            )
            continue
        routing.append(entry)
    if problems:
        raise AssembleError(problems)
    document: Dict[str, Any] = {"version": VERSION, "pageCount": count}
    language = digital.get("documentLanguage") or (atr or {}).get("documentLanguage")
    if language:
        document["documentLanguage"] = language
    document["metadata"] = {"routing": {"pages": routing}}
    document["pages"] = sorted(pages, key=lambda p: p["pageNumber"])
    return document, report


def validate(document: Dict[str, Any], schema: Dict[str, Any]) -> List[str]:
    import jsonschema  # noqa: PLC0415  (tools/e2e/requirements.txt)

    validator = jsonschema.Draft202012Validator(schema)
    return [
        f"schema: {'/'.join(str(p) for p in e.absolute_path) or '(root)'}: {e.message[:200]}"
        for e in sorted(validator.iter_errors(document), key=lambda e: list(e.absolute_path))
    ]


def document_bytes(document: Dict[str, Any]) -> bytes:
    """The bytes written and hashed."""
    return (json.dumps(document, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def _hub_version() -> str:
    if os.environ.get("ATRIUM_HUB_VERSION"):
        return os.environ["ATRIUM_HUB_VERSION"]
    try:
        sha = subprocess.run(
            ["git", "-C", str(_SHARED_DIR), "rev-parse", "--short=12", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        sha = ""
    return f"git-{sha}" if sha else "unversioned"


def write_paradata(
    paradata_dir: Path,
    digital_bytes: bytes,
    atr_bytes: Optional[bytes],
    out_bytes: bytes,
    forced: Dict[int, str],
    report: Dict[str, Any],
) -> str:
    """The step's run: what it read and wrote, by distribution name and SHA-512 (see the docstring)."""
    if str(_SHARED_DIR) not in sys.path:
        sys.path.insert(0, str(_SHARED_DIR))
    import atrium_paradata as ap  # noqa: PLC0415

    os.environ.setdefault("ATRIUM_RUNNER_REPO", REPOSITORY)
    logger = ap.ParadataLogger(
        PROGRAM, {"script": "tools/e2e/docproc_assemble.py"}, paradata_dir=str(paradata_dir), version=_hub_version()
    )
    logger.add_input("atr/docproc-json", digital_bytes, media_type="application/json", stored=False)
    if atr_bytes is not None:
        logger.add_input(ap.ATR_DOCPROC_DISTRIBUTION, atr_bytes, media_type="application/json", stored=False)
    logger.add_output("atr/docproc-json", out_bytes, media_type="application/json")
    logger.set_parameter("forced_pages", {str(n): forced[n] for n in sorted(forced)})
    logger.set_parameter("caption_match", CAPTION_MATCH)
    if report["warnings"]:
        logger.set_parameter("page_warnings", report["warnings"])
    logger.log_document_success()
    return logger.finalize()


def _forced_arg(value: str) -> Tuple[int, str]:
    page, _, reason = value.partition("=")
    if not page.isdigit() or not reason:
        raise argparse.ArgumentTypeError(f"expected PAGE=REASON, got {value!r}")
    return int(page), reason


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("digital", type=Path, help="digital-convert's own docproc 1.1 of the document")
    parser.add_argument("atr", type=Path, nargs="?", default=None, help="the ATR's docproc (forced pages)")
    parser.add_argument(
        "--forced",
        type=_forced_arg,
        action="append",
        default=None,
        metavar="PAGE=REASON",
        help="a page the pipeline forced (default: every page digital-convert routes `atr`)",
    )
    parser.add_argument("--forced-json", type=Path, default=None, help='the forced pages as {"page": "reason"}')
    parser.add_argument("--schema", type=Path, required=True, help="the docproc 1.1 JSON Schema")
    parser.add_argument("--out", type=Path, required=True, help="the assembled docproc to write")
    parser.add_argument("--report", type=Path, default=None, help="where the report goes (JSON)")
    parser.add_argument("--paradata-dir", type=Path, default=None, help="write the step's run here")
    args = parser.parse_args(argv)
    try:
        digital_bytes = args.digital.read_bytes()
        atr_bytes = args.atr.read_bytes() if args.atr else None
        digital = json.loads(digital_bytes)
        atr = json.loads(atr_bytes) if atr_bytes is not None else None
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
        if args.forced_json is not None:
            forced = {int(k): str(v) for k, v in json.loads(args.forced_json.read_text(encoding="utf-8")).items()}
        elif args.forced is not None:
            forced = dict(args.forced)
        else:
            forced = default_forced(digital)
    except (OSError, ValueError) as exc:
        print(f"docproc_assemble: {exc}", file=sys.stderr)
        return 2
    try:
        document, report = assemble(digital, atr, forced)
    except AssembleError as exc:
        for problem in exc.problems:
            print(f"❌ {problem}")
        return 1
    problems = validate(document, schema)
    for problem in problems:
        print(f"❌ assembled docproc: {problem}")
    if problems:
        return 1
    data = document_bytes(document)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(data)
    if args.report is not None:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.paradata_dir is not None:
        write_paradata(args.paradata_dir, digital_bytes, atr_bytes, data, forced, report)
    sources = ", ".join(f"{k} {len(v)}" for k, v in report["pages"].items())
    print(
        f"✅ docproc_assemble.py: {args.out.name}: {report['pageCount']} pages ({sources}); "
        f"warnings on pages {sorted(map(int, report['warnings']))}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
