#!/usr/bin/env python3
"""atr_standin.py — the E2E's stand-in for the ATR on a mixed document (atrium-project#84, H4, H6).

docproc 1.1 (the draft in ARUP-CAS/aiscr-docs-pipeline#21, pending #22): digital-convert reports what it
finds, the pipeline forces the pages digital-convert routes `atr`, the ATR reads the whole document with
those pages forced, and the pipeline assembles the stored docproc one source per page
(`tools/e2e/docproc_assemble.py`). CI has no ATR, so this writes a docproc in the shape the open ATR
(ARUP-CAS/aiscr-atr, `atr/adapters/assembler/docproc.py` at 91214a1) writes today, from digital-convert's
own docproc of the same file. The shape is the ATR's on purpose, not 1.1's, so that the assembler's
normalisation of it is exercised:

  * `version` 1.1 and `pageCount`; no run data (`pipeline`, `processedAt`, `sourceFormat`) and no
    `imageRef`, as the open ATR writes it;
  * every page in `metadata.routing.pages[]` with the ATR's route (`forced`, `digital`, `empty`), its
    `reason`, `text_layer` (a boolean) and `text_layer_verdict` (digital-convert's);
  * a forced page (`--forced PAGE=REASON`, by default every page digital-convert routes `atr`, with its
    `reason`) is read from `--ocr-text PAGE=FILE`: a `figure` block for the page's picture and a `text`
    block holding the file's lines, each line with a box and `bbox_precision: derived`, as the ATR writes
    lines it derives from the block. A forced page without a text file keeps the figure alone;
  * a page digital-convert reads (`digital-convert`) gets the ATR's fast path over the text layer: two
    consecutive blocks become one `text` block (a table stays a table, a figure with a box a figure),
    with new ids `p<page>-b<n>`, the union of their boxes and their text as `content`;
  * the page size comes from digital-convert's page, or for a page it routes `atr` (routing only) from
    the PDF the ATR reads (`--pdf`: the original, or an office document's rendering).

Usage:
    python tools/e2e/atr_standin.py work/docproc/scan_page-pdf.docproc.json \\
        --pdf work/digital_in/scan_page.pdf \\
        --ocr-text 2=fixtures/e2e/mixed/scan_page.page2.txt \\
        --out work/docproc/scan_page-pdf.atr.docproc.json

Exit 0 when written, 1 when nothing is forced (no mixed document to stand in for), 2 for a usage error.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

RENDER_DPI = 200
#: The forced page's picture keeps this margin to the page edge, its OCR text a further one.
MARGIN = 36.0
LINE_HEIGHT = 14.0
#: digital-convert's block types the stand-in keeps as one ATR block each.
SINGLE_TYPES = ("table", "figure")
#: The open ATR's `sourceEngine` labels.
ENGINE_LAYER = "text-layer"
ENGINE_OCR = "paddle-text"
ENGINE_LAYOUT = "layout"


def _union(boxes: Sequence[Sequence[float]]) -> Optional[List[float]]:
    boxes = [b for b in boxes if b]
    if not boxes:
        return None
    return [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)]


def _text(block: Dict[str, Any]) -> str:
    lines = [str(row.get("text") or "") for row in block.get("lines") or [] if isinstance(row, dict)]
    return "\n".join(lines) if lines else str(block.get("content") or "")


def _text_layer_blocks(number: int, blocks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """The ATR's fast-path blocks over digital-convert's: pairs of text blocks, tables and figures kept."""
    groups: List[List[Dict[str, Any]]] = []
    for block in sorted(blocks, key=lambda b: int(b.get("readingOrder", 0))):
        if block.get("type") == "figure" and not block.get("bbox"):
            continue
        if block.get("readingOrderRole") == "figure-text":
            continue  # the ATR's layout reads a figure's labels as part of the figure
        single = block.get("type") in SINGLE_TYPES
        if single or not groups or groups[-1][0].get("type") in SINGLE_TYPES or len(groups[-1]) == 2:
            groups.append([block])
        else:
            groups[-1].append(block)
    out: List[Dict[str, Any]] = []
    for group in groups:
        box = _union([b.get("bbox") for b in group])
        if box is None:
            continue
        entry: Dict[str, Any] = {
            "id": f"p{number}-b{len(out)}",
            "type": "text",
            "bbox": box,
            "readingOrder": len(out),
            "confidence": 1.0,
        }
        if group[0].get("type") == "table":
            entry["type"] = "table"
            entry["content"] = str(group[0].get("content") or "")
            if isinstance(group[0].get("cellGrid"), dict):
                entry["cellGrid"] = group[0]["cellGrid"]
            entry["sourceEngine"] = ENGINE_LAYER
        elif group[0].get("type") == "figure":
            entry["type"] = "figure"
            entry["content"] = ""
            entry["sourceEngine"] = ENGINE_LAYOUT
        else:
            entry["content"] = "\n".join(_text(b) for b in group)
            entry["sourceEngine"] = ENGINE_LAYER
        out.append(entry)
    return out


def _forced_blocks(number: int, width: float, height: float, lines: List[str]) -> List[Dict[str, Any]]:
    blocks: List[Dict[str, Any]] = [
        {
            "id": f"p{number}-b0",
            "type": "figure",
            "bbox": [MARGIN, MARGIN, width - MARGIN, height - MARGIN],
            "readingOrder": 0,
            "confidence": 0.9,
            "content": "",
            "sourceEngine": ENGINE_LAYOUT,
        }
    ]
    if lines:
        top, left, right = MARGIN * 2, MARGIN * 2, width - MARGIN * 2
        bottom = min(height - MARGIN * 2, top + LINE_HEIGHT * len(lines))
        blocks.append(
            {
                "id": f"p{number}-b1",
                "type": "text",
                "bbox": [left, top, right, bottom],
                "readingOrder": 1,
                "confidence": 0.9,
                "content": "\n".join(lines),
                "sourceEngine": ENGINE_OCR,
                "lines": [
                    {
                        "text": line,
                        "bbox": [left, top + LINE_HEIGHT * i, right, top + LINE_HEIGHT * (i + 1)],
                        "bbox_precision": "derived",
                    }
                    for i, line in enumerate(lines)
                ],
            }
        )
    return blocks


def _pdf_sizes(pdf: Optional[Path]) -> Dict[int, Tuple[float, float]]:
    """Each page's displayed size in points (after /Rotate), as the ATR measures it."""
    if pdf is None:
        return {}
    import pypdfium2 as pdfium  # noqa: PLC0415  (tools/e2e/requirements.txt)

    document = pdfium.PdfDocument(str(pdf))
    try:
        sizes = {}
        for index in range(len(document)):
            page = document[index]
            width, height = page.get_size()  # the CropBox, rotated
            sizes[index + 1] = (round(float(width), 2), round(float(height), 2))
            page.close()
        return sizes
    finally:
        document.close()


def default_forced(digital: Dict[str, Any]) -> Dict[int, str]:
    """The pages the pipeline forces by default: those digital-convert routes `atr`, with its reason."""
    rows = ((digital.get("metadata") or {}).get("routing") or {}).get("pages") or []
    return {
        int(r["page"]): str(r.get("reason") or "needs_atr").split(":")[0]
        for r in rows
        if isinstance(r, dict) and r.get("route") == "atr"
    }


def standin(
    digital: Dict[str, Any],
    ocr: Dict[int, List[str]],
    forced: Dict[int, str],
    sizes: Optional[Dict[int, Tuple[float, float]]] = None,
) -> Dict[str, Any]:
    """The open ATR's docproc of the document (see the module docstring)."""
    sizes = sizes or {}
    pages = {p["pageNumber"]: p for p in digital.get("pages") or [] if isinstance(p, dict)}
    routing = sorted(
        (r for r in ((digital.get("metadata") or {}).get("routing") or {}).get("pages") or [] if isinstance(r, dict)),
        key=lambda r: r["page"],
    )
    out_pages: List[Dict[str, Any]] = []
    out_routing: List[Dict[str, Any]] = []
    for row in routing:
        number = int(row["page"])
        verdict = row.get("text_layer_verdict") or "none"
        entry: Dict[str, Any] = {"page": number}
        page = pages.get(number)
        width, height = (
            (float(page.get("width") or 0), float(page.get("height") or 0)) if page else sizes.get(number, (0.0, 0.0))
        )
        if number in forced:
            if not (width and height):
                raise ValueError(f"page {number} is forced, but its size is unknown: pass --pdf")
            lines = [line for line in ocr.get(number, []) if line.strip()]
            blocks = _forced_blocks(number, width, height, lines)
            entry.update(route="forced", reason=forced[number], forced_reason=forced[number])
        elif row.get("route") == "empty" or page is None:
            blocks = []
            entry.update(route="empty", reason="text_layer_blank" if verdict == "blank" else "no_layout_blocks")
        else:
            blocks = _text_layer_blocks(number, [b for b in page.get("blocks") or [] if isinstance(b, dict)])
            entry.update(route="digital" if blocks else "empty", reason="ok" if blocks else "no_layout_blocks")
        entry["text_layer"] = verdict in ("digital", "garbled", "ocr")
        entry["text_layer_verdict"] = verdict
        out_routing.append(entry)
        if blocks:
            out_page: Dict[str, Any] = {
                "pageNumber": number,
                "width": width,
                "height": height,
                "coordinateUnit": "pt",
                "rotation": 0,
                "renderDpi": RENDER_DPI,
            }
            if page and page.get("userUnit"):
                out_page["userUnit"] = page["userUnit"]
            out_page["blocks"] = blocks
            out_pages.append(out_page)
    document: Dict[str, Any] = {
        "version": "1.1",
        "pageCount": int(digital.get("pageCount") or len(out_routing)),
        "metadata": {"routing": {"pages": out_routing}},
        "pages": out_pages,
    }
    if digital.get("documentLanguage"):
        document["documentLanguage"] = digital["documentLanguage"]
    return document


def _page_arg(value: str) -> Tuple[int, str]:
    page, _, rest = value.partition("=")
    if not page.isdigit() or not rest:
        raise argparse.ArgumentTypeError(f"expected PAGE=VALUE, got {value!r}")
    return int(page), rest


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("docproc", type=Path, help="digital-convert's own docproc of the document")
    parser.add_argument("--pdf", type=Path, default=None, help="the PDF the ATR reads (page sizes)")
    parser.add_argument(
        "--ocr-text", type=_page_arg, action="append", default=[], metavar="PAGE=FILE", help="a forced page's OCR text"
    )
    parser.add_argument(
        "--forced",
        type=_page_arg,
        action="append",
        default=None,
        metavar="PAGE=REASON",
        help="a page the pipeline forces (default: every page digital-convert routes `atr`)",
    )
    parser.add_argument("--out", type=Path, required=True, help="the ATR-shaped docproc to write")
    args = parser.parse_args(argv)
    try:
        digital = json.loads(args.docproc.read_text(encoding="utf-8"))
        ocr = {page: Path(path).read_text(encoding="utf-8").splitlines() for page, path in args.ocr_text}
        sizes = _pdf_sizes(args.pdf)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"atr_standin: {exc}", file=sys.stderr)
        return 2
    forced = dict(args.forced) if args.forced is not None else default_forced(digital)
    if not forced:
        print(f"atr_standin: nothing is forced for {args.docproc}: there is no mixed document", file=sys.stderr)
        return 1
    try:
        document = standin(digital, ocr, forced, sizes)
    except ValueError as exc:
        print(f"atr_standin: {exc}", file=sys.stderr)
        return 2
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {args.out} (forced pages {sorted(forced)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
