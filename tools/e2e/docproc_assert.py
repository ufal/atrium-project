#!/usr/bin/env python3
"""docproc_assert.py — the E2E checks on a docproc document (`atr/docproc-json`, atrium-project#84).

Since record schema 2.0 digital-convert writes docproc, not the record; ocr-postprocess builds the
record from it (`build_record.py`). The E2E lanes check the docproc on its own before the record is
built. The shape is docproc 1.1, the draft in ARUP-CAS/aiscr-docs-pipeline#21 (pending #22):

  * the schema: the 1.1 draft as digital-convert vendors it (`schemas/docproc/1.1/docproc.schema.json`),
    passed with `--schema` from the lane's checkout. With `--flow-schema` (digital-convert's
    `docproc.flow.schema.json`), a docproc without full geometry (a page without `width`/`height`, a
    block without `bbox`: an office text box or drawing the rendering could not place) is validated
    against that profile instead, as digital-convert validates it (`docproc_writer.schema_of`); the
    lanes pass it for office documents only, so a PDF is always held to the draft;
  * the routing lists every page 1..`pageCount` exactly once, each `digital-convert`, `atr` or `empty`
    (H5, D29); a page routed `empty` has no `pages[]` entry, a page routed `digital-convert` has one;
    a page routed `atr` has one in a stored (assembled) docproc, the ATR's, and none in digital-convert's
    own docproc (`--unassembled`), where its route says only that digital-convert cannot read it;
  * in digital-convert's own docproc nothing is forced yet (`forced: false` everywhere): the pipeline
    forces pages, and the assembled docproc says which (`forced: true`, `forced_reason`);
    `--expect-forced` names exactly the forced pages;
  * a page warning (`possible_caption_loss`) only on a page the ATR read;
  * nothing is refused (H12): a page the converter cannot use is routed to the ATR;
  * no run data and no licence anywhere in it (D1, D2): no `run_uuid`, `provenance`, `license`;
  * a routing entry says nothing of what the page shows: no `graphics` or `tables` (#84 decision 6, ask 14
    withdrawn); what a page shows is its blocks. A `figure` block holds where a picture is, not the
    picture: no `lines`, no `imageRef`, no text in `content` (answer 12). A figure's text is a `text`
    block with `readingOrderRole: figure-text` whose `parent` is a figure of its page; a caption with
    `readingOrderRole: caption` names a block of its page in `parentBlockId`;
  * `--expect-atr-pages`: `none`, `all` (every page not routed `empty`), or a comma-separated list of
    the page numbers routed `atr`;
  * `--expect-figure-pages`: `none` or a comma-separated list of the pages holding a `figure` block (#84
    decisions 4 and 6): with the forced pages, the pages for page-classification.

Usage:
    python tools/e2e/docproc_assert.py work/docproc/minimal.docproc.json \\
        --schema work/digital-convert-src/schemas/docproc/1.1/docproc.schema.json \\
        --unassembled --expect-atr-pages none

Exit 0 when every check holds, 1 when one fails (each failure is printed), 2 for a usage error.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set

ROUTES = ("digital-convert", "atr", "empty")
#: Keys that would carry run data or a licence into docproc (D1, D2).
BANNED_KEYS = ("run_uuid", "provenance", "license", "license_url", "license_detail", "effective_license")
#: What a page shows is its blocks, not its routing (#84 decision 6: ask 14 withdrawn).
WITHDRAWN_ROUTING_KEYS = ("graphics", "tables")
#: What a figure block never carries: the docproc holds where a picture is, not the picture.
FIGURE_KEYS_ABSENT = ("lines", "imageRef")


def _walk_keys(node: Any) -> Iterable[str]:
    if isinstance(node, dict):
        for key, value in node.items():
            yield str(key)
            yield from _walk_keys(value)
    elif isinstance(node, list):
        for item in node:
            yield from _walk_keys(item)


def _expected(spec: Optional[str], pages: List[int], empty: Set[int]) -> Optional[Set[int]]:
    if spec is None:
        return None
    if spec == "none":
        return set()
    if spec == "all":
        return set(pages) - empty
    return {int(part) for part in spec.split(",") if part.strip()}


def _check_blocks(number: int, page: Dict[str, Any], problems: List[str]) -> bool:
    """The figure, figure-text and caption rules on one page; whether it holds a figure block."""
    blocks = [b for b in page.get("blocks") or [] if isinstance(b, dict)]
    by_id = {b.get("id"): b for b in blocks}
    has_figure = False
    for block in blocks:
        if block.get("type") == "figure":
            has_figure = True
            carried = sorted(set(block) & set(FIGURE_KEYS_ABSENT))
            if carried or (block.get("content") or "").strip():
                problems.append(
                    f"page {number}: figure {block.get('id')} carries {carried or ['content']}: a figure block holds "
                    "where a picture is, not the picture (#84 decision 6)"
                )
        role = block.get("readingOrderRole")
        if role == "figure-text":
            parent = by_id.get(block.get("parent"))
            if parent is None or parent.get("type") not in ("figure", "image", "chart"):
                problems.append(
                    f"page {number}: figure text {block.get('id')} names parent {block.get('parent')!r}, not a figure "
                    "of its page"
                )
        if role == "caption" and block.get("parentBlockId") not in by_id:
            problems.append(
                f"page {number}: caption {block.get('id')} names {block.get('parentBlockId')!r}, not a block of its page"
            )
    return has_figure


def missing_geometry(document: Dict[str, Any]) -> int:
    """How many pages without a size and blocks without a box the docproc has: the geometry the 1.1 draft
    requires (digital-convert's `docproc_writer.has_geometry`, mirrored: the hub cannot import it)."""
    count = 0
    for page in document.get("pages") or []:
        if not isinstance(page, dict):
            continue
        if not (page.get("width") and page.get("height")):
            count += 1
        count += sum(1 for block in page.get("blocks") or [] if isinstance(block, dict) and "bbox" not in block)
    return count


def check(
    document: Dict[str, Any],
    schema: Optional[Dict[str, Any]] = None,
    expect_atr: Optional[str] = None,
    expect_forced: Optional[str] = None,
    expect_figures: Optional[str] = None,
    unassembled: bool = False,
) -> List[str]:
    """The failures of `document` (empty when every check holds). `unassembled`: digital-convert's own
    docproc, before the pipeline forced or assembled anything."""
    problems: List[str] = []
    if schema is not None:
        import jsonschema  # noqa: PLC0415  (tools/e2e/requirements.txt)

        validator = jsonschema.Draft202012Validator(schema)
        for error in sorted(validator.iter_errors(document), key=lambda e: list(e.absolute_path)):
            where = "/".join(str(p) for p in error.absolute_path) or "(root)"
            problems.append(f"schema: {where}: {error.message[:200]}")

    pages = {p.get("pageNumber"): p for p in document.get("pages") or [] if isinstance(p, dict)}
    routing = [
        row
        for row in ((document.get("metadata") or {}).get("routing") or {}).get("pages") or []
        if isinstance(row, dict)
    ]
    routes = {row.get("page"): row.get("route") for row in routing}
    count = document.get("pageCount")
    if not isinstance(count, int) or count < 1:
        problems.append(f"pageCount is {count!r}: docproc 1.1 gives the number of pages of the original")
        count = max([n for n in set(pages) | set(routes) if isinstance(n, int)] or [0])
    numbers = list(range(1, count + 1))
    twice = sorted(n for n, k in Counter(row.get("page") for row in routing).items() if k > 1)
    if twice:
        problems.append(f"pages {twice} have more than one routing entry")
    outside = sorted(n for n in set(pages) | set(routes) if not isinstance(n, int) or not 1 <= n <= count)
    if outside:
        problems.append(f"pages {outside} are outside 1..pageCount ({count})")
    for number in numbers:
        route = routes.get(number)
        if number not in routes:
            problems.append(f"page {number} is not in metadata.routing.pages[] (H5: the routing lists every page)")
            continue
        if route not in ROUTES:
            problems.append(f"page {number} is routed {route!r}, not one of {list(ROUTES)}")
        listed = number in pages
        if route == "empty" and listed:
            problems.append(f"page {number} is routed 'empty' but has a pages[] entry (H5: an empty page has none)")
        if route == "digital-convert" and not listed:
            problems.append(f"page {number} is routed 'digital-convert' but has no pages[] entry")
        if route == "atr" and unassembled and listed:
            problems.append(
                f"page {number} is routed 'atr' in digital-convert's own docproc but has a pages[] entry: "
                "only the ATR's page of it is stored"
            )
        if route == "atr" and not unassembled and not listed:
            problems.append(f"page {number} is routed 'atr' but has no pages[] entry: a missing page is an error")

    for row in routing:
        number = row.get("page")
        if row.get("forced") is True and row.get("route") != "atr":
            problems.append(f"page {number}: forced but routed {row.get('route')!r}, not 'atr'")
        if unassembled and row.get("forced") is not False:
            problems.append(f"page {number}: forced={row.get('forced')!r} in digital-convert's own docproc")
        if row.get("warnings") and row.get("route") != "atr":
            problems.append(f"page {number}: warnings {row.get('warnings')} on a page the ATR did not read")
        withdrawn = sorted(set(row) & set(WITHDRAWN_ROUTING_KEYS))
        if withdrawn:
            problems.append(
                f"page {number}: routing carries {withdrawn}: what a page shows is its blocks, not "
                "its routing (#84 decision 6)"
            )

    banned = sorted(set(_walk_keys(document)) & set(BANNED_KEYS))
    if banned:
        problems.append(f"docproc carries run data or a licence: {banned} (D1, D2)")
    figure_pages = {number for number, page in pages.items() if _check_blocks(number, page, problems)}

    wanted = _expected(expect_atr, numbers, {n for n, route in routes.items() if route == "empty"})
    if wanted is not None:
        atr = {n for n, route in routes.items() if route == "atr"}
        if atr != wanted:
            problems.append(f"pages routed to the ATR are {sorted(atr)}, expected {sorted(wanted)}")
    forced_wanted = _expected(expect_forced, numbers, set())
    if forced_wanted is not None:
        forced = {row.get("page") for row in routing if row.get("forced") is True}
        if forced != forced_wanted:
            problems.append(f"the routing forces pages {sorted(forced)}, expected {sorted(forced_wanted)} (D27)")
    figures_wanted = _expected(expect_figures, numbers, set())
    if figures_wanted is not None and figure_pages != figures_wanted:
        problems.append(
            f"pages with figure blocks are {sorted(figure_pages)}, expected {sorted(figures_wanted)} (#84 decision 4)"
        )
    return problems


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("docproc", type=Path, help="the docproc document to check")
    parser.add_argument("--schema", type=Path, default=None, help="the docproc JSON Schema to validate against")
    parser.add_argument(
        "--flow-schema",
        type=Path,
        default=None,
        help="the flow profile, for a docproc without full geometry (an office document's unplaced text box or "
        "drawing): validated against it instead of --schema",
    )
    parser.add_argument(
        "--unassembled",
        action="store_true",
        help="digital-convert's own docproc: its `atr` pages are routing only, and nothing is forced",
    )
    parser.add_argument(
        "--expect-atr-pages",
        default=None,
        help="`none`, `all`, or comma-separated page numbers that must be routed to the ATR",
    )
    parser.add_argument(
        "--expect-forced",
        default=None,
        help="`none` or comma-separated page numbers the routing must mark `forced: true`",
    )
    parser.add_argument(
        "--expect-figure-pages",
        default=None,
        help="`none` or comma-separated page numbers that must hold a `figure` block (#84 decisions 4 and 6)",
    )
    args = parser.parse_args(argv)
    try:
        document = json.loads(args.docproc.read_text(encoding="utf-8"))
        schema = json.loads(args.schema.read_text(encoding="utf-8")) if args.schema else None
        unplaced = missing_geometry(document) if args.flow_schema else 0
        if unplaced:
            schema = json.loads(args.flow_schema.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"docproc_assert: {exc}", file=sys.stderr)
        return 2
    if unplaced:
        print(f"ℹ️  {args.docproc.name}: flow profile: {unplaced} page(s) or block(s) without a size or box")
    problems = check(
        document, schema, args.expect_atr_pages, args.expect_forced, args.expect_figure_pages, args.unassembled
    )
    for problem in problems:
        print(f"❌ {args.docproc.name}: {problem}")
    if problems:
        return 1
    routes = ((document.get("metadata") or {}).get("routing") or {}).get("pages") or []
    summary = ", ".join(f"{row.get('page')}:{row.get('route')}" for row in routes)
    print(f"✅ docproc_assert.py: {args.docproc.name} holds (routing {summary})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
