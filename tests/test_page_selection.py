"""Which pages page-classification classifies (atrium-project#84 decision 4; shared
`atrium_page_selection`) on docproc 1.1 (the draft in ARUP-CAS/aiscr-docs-pipeline#21): the pages
digital-convert routes `atr` on its own docproc, the forced pages on the assembled one, and the pages
with figure blocks (decision 6).

Run: pytest tests/test_page_selection.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

_SHARED = Path(__file__).resolve().parents[1] / "docs" / "templates" / "shared"
if str(_SHARED) not in sys.path:
    sys.path.insert(0, str(_SHARED))

import atrium_page_selection as sel  # noqa: E402


def _page(number, *types, figure_text=False):
    blocks = [{"id": f"p{number}-b{i}", "type": t, "readingOrder": i} for i, t in enumerate(types)]
    if figure_text:
        blocks.append(
            {
                "id": f"p{number}-b{len(blocks)}",
                "type": "text",
                "readingOrder": len(blocks),
                "readingOrderRole": "figure-text",
                "parent": f"p{number}-b0",
            }
        )
    return {"pageNumber": number, "blocks": blocks}


def _route(page, route, verdict, forced=False, reason=None):
    row = {"page": page, "route": route, "text_layer_verdict": verdict, "forced": forced}
    if forced:
        row["forced_reason"] = reason
    elif reason:
        row["reason"] = reason
    return row


def digital_convert():
    """digital-convert's own docproc: page 2 has no text layer (routed `atr`, routing only), page 3 shows a
    photo, page 4 is a table, page 5 is blank, page 6 a plan whose labels are figure text."""
    return {
        "version": "1.1",
        "pageCount": 6,
        "pages": [
            _page(1, "paragraph"),
            _page(3, "paragraph", "figure"),
            _page(4, "table"),
            _page(6, "figure", figure_text=True),
        ],
        "metadata": {
            "routing": {
                "pages": [
                    _route(1, "digital-convert", "digital"),
                    _route(2, "atr", "none", reason="no_text_layer"),
                    _route(3, "digital-convert", "digital"),
                    _route(4, "digital-convert", "digital"),
                    _route(5, "empty", "blank"),
                    _route(6, "digital-convert", "digital"),
                ]
            }
        },
    }


def assembled(*, unforced_atr=False):
    """The assembled docproc of the same document: page 2 forced and read by the ATR; with `unforced_atr`
    page 4 too, read by the ATR without being forced (the November whole-document call)."""
    doc = digital_convert()
    doc["pages"].insert(1, _page(2, "figure", "text"))
    routing = doc["metadata"]["routing"]["pages"]
    routing[1] = _route(2, "atr", "none", forced=True, reason="no_text_layer")
    if unforced_atr:
        routing[3] = _route(4, "atr", "digital")
    return doc


def test_digital_converts_atr_pages_are_routing_entries():
    assert sel.atr_pages(digital_convert()) == [2]
    assert sel.forced_pages(digital_convert()) == []


def test_the_assembled_docprocs_forced_pages_are_the_forced_entries_not_its_atr_routes():
    assert sel.forced_pages(assembled()) == [2]
    assert sel.forced_pages(assembled(unforced_atr=True)) == [2]
    assert sel.atr_pages(assembled(unforced_atr=True)) == [2, 4]


def test_figure_pages_read_figure_image_and_chart_blocks_not_figure_text():
    assert sel.figure_pages(digital_convert()) == [3, 6]
    assert sel.figure_pages(assembled()) == [2, 3, 6]


def test_the_selection_is_forced_and_figure_pages_on_either_docproc():
    assert sel.select_pages(digital_convert(), assembled=False) == [2, 3, 6]
    assert sel.select_pages(assembled(), assembled=True) == [2, 3, 6]
    assert sel.select_pages(assembled(unforced_atr=True), assembled=True) == [2, 3, 6]


def test_the_caller_says_which_docproc_it_passes():
    with pytest.raises(TypeError):
        sel.select_pages(digital_convert())  # type: ignore[call-arg]


def test_a_rule_has_a_statement_and_an_unknown_rule_fails():
    assert "not selected" in sel.rule_statement(sel.FORCED_AND_FIGURES)
    assert set(sel.RULES) == {"forced+figures", "explicit", "all"}
    with pytest.raises(ValueError):
        sel.rule_statement("graphics")


def test_the_pages_as_page_classification_takes_them():
    assert sel.as_page_list([3, 2, 3]) == "2,3"
