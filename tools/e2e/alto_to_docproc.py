#!/usr/bin/env python3
"""alto_to_docproc.py — the E2E's stand-in for the ATR: a docproc in the ATR's shape from an ALTO fixture.

The scanned lane of e2e-pipeline-smoke.yml needs the docproc the pipeline stores for a scanned document:
docproc 1.1 (`atr/docproc-json`, the draft in ARUP-CAS/aiscr-docs-pipeline#21, pending #22), from which
ocr-postprocess builds the record. digital-convert finds no text layer on any page, so the pipeline forces
every page to the ATR and the stored docproc is the ATR's pages. CI has no ATR, so this writes one from
the lane's ALTO fixture, the same file the page image is rendered from (tools/e2e/render_alto_page.py):
the page's text and boxes agree with what page-classification sees.

It is a FIXTURE tool, not the converter of D31 (PCSS ALTO into docproc, unassigned in the contract):

  * one docproc page per ALTO `Page` (`PHYSICAL_IMG_NR`, else the page's position). The ALTO is in
    pixels of the page rendered at `RENDER_DPI`, as the ATR renders a PDF page; docproc 1.1 is in points
    of the displayed page (`coordinateUnit: pt`), so every size and box is scaled by 72 / `RENDER_DPI`
    and the page records `renderDpi`;
  * one `text` block per `TextBlock`, in document order (`readingOrder`), its id `p<page>-b<n>`, its box
    the block's, its `content` the lines joined by a line break, one per visual line (ask 7), so the
    record gets visual lines, not one-unit blocks (D18 rule 5);
  * the routing lists every page once, `pageCount` of them (H5): a page with text is routed `atr`,
    forced (`no_text_layer`, digital-convert's reason) with the text-layer verdict `none`; a page with no
    text block is `empty` with the verdict `blank`, and has no `pages[]` entry (H5, D29);
  * no run data (no `pipeline`, `processedAt`, `sourceFormat`): those are the paradata's.

Usage:
    python tools/e2e/alto_to_docproc.py fixtures/e2e/ALTO/CTX000000003.alto.xml \\
        --out fixtures/e2e/docproc/CTX000000003.atr.docproc.json
    python tools/e2e/alto_to_docproc.py fixtures/e2e/ALTO/*.alto.xml --out-dir fixtures/e2e/docproc
    python tools/e2e/alto_to_docproc.py ... --check     # the committed files are what this writes

Exit 0 when written (or, with --check, when every file is current), 1 when --check finds a stale one.
"""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional

#: The resolution the ALTO's pixels are at: the ATR's rendering of a PDF page (A4 is 1654 × 2339 px).
RENDER_DPI = 200
#: Why the pipeline forced a scanned page to the ATR: digital-convert's reason.
FORCED_REASON = "no_text_layer"


def _pt(value: float) -> float:
    return round(value * 72.0 / RENDER_DPI, 2)


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _children(node: ET.Element, name: str) -> List[ET.Element]:
    return [child for child in node.iter() if _local(child.tag) == name]


def _num(node: ET.Element, attr: str) -> float:
    return float(node.get(attr) or 0)


def _line_text(line: ET.Element) -> str:
    words = [s.get("CONTENT") or "" for s in line if _local(s.tag) == "String"]
    return " ".join(w for w in words if w)


def convert(alto_path: Path) -> Dict[str, Any]:
    """The docproc document for one ALTO file (see the module docstring)."""
    root = ET.parse(alto_path).getroot()
    pages: List[Dict[str, Any]] = []
    routing: List[Dict[str, Any]] = []
    languages: Counter = Counter()
    for position, page in enumerate(_children(root, "Page"), start=1):
        number = int(page.get("PHYSICAL_IMG_NR") or position)
        blocks: List[Dict[str, Any]] = []
        for block in _children(page, "TextBlock"):
            lines = [_line_text(line) for line in block if _local(line.tag) == "TextLine"]
            lines = [text for text in lines if text.strip()]
            if not lines:
                continue
            x, y = _num(block, "HPOS"), _num(block, "VPOS")
            entry: Dict[str, Any] = {
                "id": f"p{number}-b{len(blocks)}",
                "type": "text",
                "bbox": [_pt(x), _pt(y), _pt(x + _num(block, "WIDTH")), _pt(y + _num(block, "HEIGHT"))],
                "readingOrder": len(blocks),
                "content": "\n".join(lines),
            }
            lang = (block.get("LANG") or "")[:2].lower()
            if len(lang) == 2 and lang.isalpha():
                entry["language"] = lang
                languages[lang] += len(lines)
            blocks.append(entry)
        if blocks:
            pages.append(
                {
                    "pageNumber": number,
                    "width": _pt(_num(page, "WIDTH")),
                    "height": _pt(_num(page, "HEIGHT")),
                    "coordinateUnit": "pt",
                    "renderDpi": RENDER_DPI,
                    "blocks": blocks,
                }
            )
        if blocks:
            routing.append(
                {
                    "page": number,
                    "route": "atr",
                    "text_layer_verdict": "none",
                    "forced": True,
                    "forced_reason": FORCED_REASON,
                }
            )
        else:
            routing.append({"page": number, "route": "empty", "text_layer_verdict": "blank", "forced": False})
    if not routing:
        raise ValueError(f"{alto_path}: no ALTO Page")
    document: Dict[str, Any] = {
        "version": "1.1",
        "pageCount": len(routing),
        "pages": pages,
        "metadata": {"routing": {"pages": routing}},
    }
    if languages:
        document["documentLanguage"] = languages.most_common(1)[0][0]
    return document


def _target(alto: Path, out: Optional[Path], out_dir: Optional[Path]) -> Path:
    if out is not None:
        return out
    stem = alto.name[: -len(".alto.xml")] if alto.name.endswith(".alto.xml") else alto.stem
    return (out_dir or alto.parent) / f"{stem}.atr.docproc.json"


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("alto", nargs="+", type=Path, help="ALTO fixture(s)")
    parser.add_argument("--out", type=Path, default=None, help="the docproc to write (one ALTO only)")
    parser.add_argument("--out-dir", type=Path, default=None, help="where <id>.atr.docproc.json goes")
    parser.add_argument("--check", action="store_true", help="write nothing; fail when a file is not current")
    args = parser.parse_args(argv)
    if args.out is not None and len(args.alto) != 1:
        parser.error("--out takes one ALTO file")
    stale = 0
    for alto in args.alto:
        target = _target(alto, args.out, args.out_dir)
        text = json.dumps(convert(alto), ensure_ascii=False, indent=2) + "\n"
        if args.check:
            if not target.is_file() or target.read_text(encoding="utf-8") != text:
                print(f"STALE: {target} is not what {alto} gives (re-run without --check)")
                stale += 1
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        print(f"wrote {target}")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
