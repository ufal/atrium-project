"""Tests for the E2E lanes' docproc tools (atrium-project#84; docproc 1.1, the draft in
ARUP-CAS/aiscr-docs-pipeline#21): `tools/e2e/docproc_assert.py`, which checks a docproc before the record is
built from it, `tools/e2e/alto_to_docproc.py`, which writes the scanned lane's stored docproc from its ALTO
fixtures, and `tools/e2e/atr_standin.py`, which writes the open ATR's output for a mixed document.

Run: pytest tests/test_e2e_docproc.py
"""

from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path

import pytest

_HUB_ROOT = Path(__file__).resolve().parents[1]
_FIXTURES = _HUB_ROOT / "fixtures" / "e2e"
_SCHEMA = _HUB_ROOT.parent / "atrium-digital-convert" / "schemas" / "docproc" / "1.1" / "docproc.schema.json"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, _HUB_ROOT / "tools" / "e2e" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


da = _load("docproc_assert")
a2d = _load("alto_to_docproc")
ats = _load("atr_standin")


def _schema():
    if not _SCHEMA.is_file():
        pytest.skip(f"no digital-convert checkout beside the hub ({_SCHEMA})")
    return json.loads(_SCHEMA.read_text(encoding="utf-8"))


def _row(page, route, verdict, **extra):
    return {"page": page, "route": route, "text_layer_verdict": verdict, "forced": False, **extra}


def _paragraph(page, n, text, box):
    return {
        "id": f"p{page}-b{n}",
        "type": "paragraph",
        "bbox": box,
        "readingOrder": n,
        "content": text,
        "lines": [{"text": text, "bbox": box, "bboxPrecision": "measured"}],
    }


def _digital():
    """digital-convert's own docproc 1.1: page 1 read, page 2 routed `atr` (routing only), page 3 empty."""
    return {
        "version": "1.1",
        "pageCount": 3,
        "metadata": {
            "routing": {
                "pages": [
                    _row(1, "digital-convert", "digital"),
                    _row(2, "atr", "none", reason="no_text_layer"),
                    _row(3, "empty", "blank"),
                ]
            }
        },
        "pages": [
            {
                "pageNumber": 1,
                "width": 595,
                "height": 842,
                "coordinateUnit": "pt",
                "blocks": [_paragraph(1, 0, "Nálezová zpráva", [72, 70, 250, 90])],
            }
        ],
    }


def test_a_sound_docproc_holds_and_validates():
    assert da.check(_digital(), _schema(), expect_atr="2", unassembled=True) == []


def test_every_page_is_routed_once_up_to_the_page_count():
    doc = _digital()
    doc["metadata"]["routing"]["pages"].pop()
    assert any("page 3 is not in metadata.routing" in p for p in da.check(doc, unassembled=True))
    doc = _digital()
    doc["metadata"]["routing"]["pages"].append(_row(1, "digital-convert", "digital"))
    assert any("more than one routing entry" in p for p in da.check(doc, unassembled=True))
    doc = _digital()
    del doc["pageCount"]
    assert any("pageCount is None" in p for p in da.check(doc, unassembled=True))


def test_an_atr_page_is_routing_only_in_digital_converts_docproc_and_a_page_in_the_stored_one():
    doc = _digital()
    assert da.check(doc, unassembled=True) == []
    assert any("routed 'atr' but has no pages[] entry" in p for p in da.check(doc))
    doc["pages"].append(
        {
            "pageNumber": 2,
            "width": 595,
            "height": 842,
            "coordinateUnit": "pt",
            "blocks": [_paragraph(2, 0, "garbled", [1, 1, 2, 2])],
        }
    )
    assert any("only the ATR's page of it is stored" in p for p in da.check(doc, unassembled=True))
    assert da.check(doc) == [], "in a stored docproc the page is the ATR's"


def test_nothing_is_forced_in_digital_converts_docproc_and_a_forced_page_is_the_atrs():
    doc = _digital()
    doc["metadata"]["routing"]["pages"][1].update(forced=True, forced_reason="no_text_layer")
    assert any("forced=True in digital-convert's own docproc" in p for p in da.check(doc, unassembled=True))
    doc["metadata"]["routing"]["pages"][0].update(forced=True, forced_reason="x")
    assert any("page 1: forced but routed 'digital-convert'" in p for p in da.check(doc))


def test_a_page_warning_only_on_a_page_the_atr_read():
    doc = _digital()
    doc["metadata"]["routing"]["pages"][0]["warnings"] = ["possible_caption_loss"]
    assert any(
        "warnings ['possible_caption_loss'] on a page the ATR did not read" in p
        for p in da.check(doc, unassembled=True)
    )


@pytest.mark.parametrize("key", ["run_uuid", "license", "provenance"])
def test_run_data_or_a_licence_in_docproc_fails(key):
    doc = _digital()
    doc["pages"][0]["blocks"][0][key] = "x"
    assert any("run data or a licence" in p for p in da.check(doc, unassembled=True))


def test_the_expected_atr_pages_are_checked():
    assert any("expected [1, 2]" in p for p in da.check(_digital(), expect_atr="all", unassembled=True))
    assert any("expected []" in p for p in da.check(_digital(), expect_atr="none", unassembled=True))


def test_the_schema_is_applied():
    doc = _digital()
    doc["sourceFormat"] = "pdf-digital"
    doc["metadata"]["routing"]["pages"][0]["route"] = "text-layer"
    problems = da.check(doc, _schema(), unassembled=True)
    assert any("sourceFormat" in p for p in problems), "no run data or source format in 1.1"
    assert any("text-layer" in p for p in problems), "the 1.0 route name is gone"


def test_the_command_says_which_check_failed(tmp_path, capsys):
    path = tmp_path / "d.docproc.json"
    path.write_text(json.dumps(_digital()), encoding="utf-8")
    assert da.main([str(path), "--unassembled", "--expect-atr-pages", "2"]) == 0
    assert da.main([str(path), "--unassembled", "--expect-atr-pages", "none"]) == 1
    assert "expected []" in capsys.readouterr().out


def test_the_scanned_stand_in_is_a_stored_1_1_docproc_and_current():
    """The committed stand-ins are what the tool writes from the committed ALTO (`--check`)."""
    altos = sorted((_FIXTURES / "ALTO").glob("*.alto.xml"))
    assert altos
    assert a2d.main([*map(str, altos), "--out-dir", str(_FIXTURES / "docproc"), "--check"]) == 0
    doc = a2d.convert(_FIXTURES / "ALTO" / "CTX000000003.alto.xml")
    assert not {"pipeline", "processedAt", "sourceFormat"} & set(doc)
    (page,) = doc["pages"]
    assert (page["pageNumber"], page["coordinateUnit"], page["renderDpi"]) == (1, "pt", 200)
    assert (page["width"], page["height"]) == (595.44, 842.04), "1654 × 2339 px at 200 DPI"
    assert page["blocks"][0]["content"] == "Náčrt sondy.\n1998", "a line break per visual line (ask 7)"
    assert doc["metadata"]["routing"]["pages"] == [
        {"page": 1, "route": "atr", "text_layer_verdict": "none", "forced": True, "forced_reason": "no_text_layer"}
    ]
    assert da.check(copy.deepcopy(doc), _schema(), expect_atr="all", expect_forced="1") == []


def test_a_stale_stand_in_is_reported(tmp_path):
    alto = _FIXTURES / "ALTO" / "CTX000000003.alto.xml"
    (tmp_path / "CTX000000003.atr.docproc.json").write_text("{}\n", encoding="utf-8")
    assert a2d.main([str(alto), "--out-dir", str(tmp_path), "--check"]) == 1


def test_an_empty_page_with_a_pages_entry_fails():
    """H5, D29: a page routed `empty` has no `pages[]` entry."""
    doc = _digital()
    doc["metadata"]["routing"]["pages"][0] = _row(1, "empty", "blank")
    assert any("routed 'empty' but has a pages[] entry" in p for p in da.check(doc, unassembled=True))


_EMPTY_PAGE_ALTO = """<?xml version="1.0" encoding="UTF-8"?>
<alto xmlns="http://www.loc.gov/standards/alto/ns-v3#">
<Description><MeasurementUnit>pixel</MeasurementUnit></Description>
<Layout>
<Page ID="Page1" PHYSICAL_IMG_NR="1" HEIGHT="2339" WIDTH="1654">
<PrintSpace HEIGHT="2039" WIDTH="1254" VPOS="150" HPOS="200">
<TextBlock ID="P1_Block1" HEIGHT="40" WIDTH="600" VPOS="160" HPOS="220" LANG="cs">
<TextLine HEIGHT="40" WIDTH="600" VPOS="160" HPOS="220"><String CONTENT="Náčrt" HEIGHT="34" WIDTH="120" VPOS="160"
 HPOS="220"/><SP WIDTH="20" VPOS="160" HPOS="340"/><String CONTENT="sondy." HEIGHT="34" WIDTH="130" VPOS="160"
 HPOS="360"/></TextLine>
</TextBlock>
</PrintSpace>
</Page>
<Page ID="Page2" PHYSICAL_IMG_NR="2" HEIGHT="2339" WIDTH="1654">
<PrintSpace HEIGHT="2039" WIDTH="1254" VPOS="150" HPOS="200"></PrintSpace>
</Page>
</Layout>
</alto>
"""


def test_the_stand_in_leaves_an_empty_page_out_of_pages(tmp_path):
    # A synthetic two-page ALTO whose second page holds no text block (the real scans that showed it were
    # removed with atrium-project#16: AMČR documents do not live in the ufal repositories).
    alto = tmp_path / "CTX000000099.alto.xml"
    alto.write_text(_EMPTY_PAGE_ALTO, encoding="utf-8")
    doc = a2d.convert(alto)
    empty = [row["page"] for row in doc["metadata"]["routing"]["pages"] if row["route"] == "empty"]
    assert empty == [2] and not {page["pageNumber"] for page in doc["pages"]} & set(empty)
    assert doc["metadata"]["routing"]["pages"][1]["text_layer_verdict"] == "blank"
    assert da.check(doc, _schema(), expect_atr="all") == []


# ── the open ATR's stand-in on a mixed document (`atr_standin.py`) ─────────────────────────────


def _mixed_digital():
    """digital-convert's docproc of a three-page report: page 2 a pasted scan for the ATR (routing only)."""
    return {
        "version": "1.1",
        "pageCount": 3,
        "documentLanguage": "cs",
        "metadata": {
            "routing": {
                "pages": [
                    _row(1, "digital-convert", "digital"),
                    _row(
                        2,
                        "atr",
                        "none",
                        reason="picture_only: the rendered page shows text the document's text does not place there",
                    ),
                    _row(3, "empty", "blank"),
                ]
            }
        },
        "pages": [
            {
                "pageNumber": 1,
                "width": 595.3,
                "height": 841.9,
                "coordinateUnit": "pt",
                "blocks": [
                    _paragraph(1, 0, "Nálezová zpráva", [72, 70, 250, 90]),
                    _paragraph(1, 1, "Na následující straně je plán.", [72, 100, 400, 112]),
                    _paragraph(1, 2, "Strana 1", [280, 800, 320, 810]),
                ],
            }
        ],
    }


def test_the_stand_in_writes_the_open_atrs_shape():
    digital = _mixed_digital()
    forced = ats.default_forced(digital)
    assert forced == {2: "picture_only"}
    doc = ats.standin(digital, {2: ["Plán sondy S1", "M 1:50"]}, forced, {2: (595.3, 841.9)})
    assert doc["version"] == "1.1" and doc["pageCount"] == 3
    assert not {"pipeline", "processedAt", "sourceFormat"} & set(doc) and "imageRef" not in json.dumps(doc)
    page1, page2 = doc["pages"]
    assert [b["id"] for b in page1["blocks"]] == ["p1-b0", "p1-b1"], "two text blocks become one ATR block"
    assert page1["blocks"][0]["content"] == "Nálezová zpráva\nNa následující straně je plán."
    assert page1["blocks"][0]["bbox"] == [72, 70, 400, 112]
    figure, text = page2["blocks"]
    assert (figure["type"], figure["content"], text["type"]) == ("figure", "", "text")
    assert text["content"] == "Plán sondy S1\nM 1:50"
    assert {line["bbox_precision"] for line in text["lines"]} == {"derived"}, "the ATR's own key"
    routes = [
        (r["page"], r["route"], r.get("forced_reason"), r["text_layer"]) for r in doc["metadata"]["routing"]["pages"]
    ]
    assert routes == [(1, "digital", None, True), (2, "forced", "picture_only", False), (3, "empty", None, False)]


def test_the_stand_in_keeps_a_text_layer_pages_figure_and_drops_its_labels():
    """#84 decision 6: a picture on a text-layer page is a `figure` block; its labels are the figure's."""
    digital = _mixed_digital()
    digital["pages"][0]["blocks"].insert(
        2, {"id": "p1-b3", "type": "figure", "bbox": [72, 200, 300, 400], "readingOrder": 3, "children": ["p1-b4"]}
    )
    digital["pages"][0]["blocks"].insert(
        3,
        {
            "id": "p1-b4",
            "type": "text",
            "bbox": [80, 210, 120, 220],
            "readingOrder": 4,
            "content": "S1",
            "readingOrderRole": "figure-text",
            "parent": "p1-b3",
            "lines": [{"text": "S1", "bbox": [80, 210, 120, 220], "bboxPrecision": "measured"}],
        },
    )
    doc = ats.standin(digital, {2: ["Plán sondy S1"]}, {2: "picture_only"}, {2: (595.3, 841.9)})
    blocks = doc["pages"][0]["blocks"]
    assert [(b["id"], b["type"]) for b in blocks] == [("p1-b0", "text"), ("p1-b1", "text"), ("p1-b2", "figure")]
    assert blocks[2]["bbox"] == [72, 200, 300, 400] and blocks[2]["content"] == ""
    assert blocks[1]["content"] == "Strana 1", "a figure ends the text pair before it"


def test_a_forced_page_without_ocr_text_keeps_its_figure_and_needs_its_size():
    doc = ats.standin(_mixed_digital(), {}, {2: "picture_only"}, {2: (595.3, 841.9)})
    assert [b["type"] for b in doc["pages"][1]["blocks"]] == ["figure"]
    with pytest.raises(ValueError, match="pass --pdf"):
        ats.standin(_mixed_digital(), {}, {2: "picture_only"})


def test_the_stand_in_refuses_a_document_nothing_is_forced_on(tmp_path, capsys):
    digital = _mixed_digital()
    digital["metadata"]["routing"]["pages"][1] = _row(2, "empty", "blank")
    path = tmp_path / "d.docproc.json"
    path.write_text(json.dumps(digital), encoding="utf-8")
    assert ats.main([str(path), "--out", str(tmp_path / "out.json")]) == 1
    assert "no mixed document" in capsys.readouterr().err


def test_the_expected_forced_pages_are_checked():
    doc = _digital()
    doc["metadata"]["routing"]["pages"][1].update(forced=True, forced_reason="no_text_layer")
    doc["pages"].append(
        {
            "pageNumber": 2,
            "width": 595,
            "height": 842,
            "coordinateUnit": "pt",
            "blocks": [_paragraph(2, 0, "OCR", [1, 1, 2, 2])],
        }
    )
    assert da.check(doc, expect_forced="2") == []
    assert any("forces pages [2], expected []" in p for p in da.check(doc, expect_forced="none"))


def test_the_pages_with_figure_blocks_are_checked(tmp_path):
    """#84 decisions 4 and 6: what a page shows is its blocks; the pages with a `figure` block are, with
    the forced pages, the pages for page-classification."""
    doc = _digital()
    doc["pages"][0]["blocks"].append({"id": "p1-b1", "type": "figure", "bbox": [0, 0, 595, 842], "readingOrder": 1})
    assert da.check(doc, expect_figures="1", unassembled=True) == []
    assert any(
        "figure blocks are [1], expected []" in p for p in da.check(doc, expect_figures="none", unassembled=True)
    )
    docproc = tmp_path / "d.docproc.json"
    docproc.write_text(json.dumps(doc), encoding="utf-8")
    assert da.main([str(docproc), "--unassembled", "--expect-figure-pages", "1"]) == 0
    assert da.main([str(docproc), "--unassembled", "--expect-figure-pages", "2"]) == 1


def test_a_figure_block_holds_no_picture_and_its_text_names_it():
    """Answer 12: a figure block has a box and nothing of the picture: no `lines`, no `imageRef`, no text in
    `content`. Its labels are a `figure-text` block whose `parent` is the figure; a caption names its block."""
    doc = _digital()
    blocks = doc["pages"][0]["blocks"]
    blocks.append({"id": "p1-b1", "type": "figure", "bbox": [0, 0, 595, 842], "readingOrder": 1, "imageRef": "x.png"})
    assert any("carries ['imageRef']" in p for p in da.check(doc, unassembled=True))
    del blocks[1]["imageRef"]
    blocks.append(
        {
            "id": "p1-b2",
            "type": "text",
            "bbox": [1, 1, 2, 2],
            "readingOrder": 2,
            "content": "S1",
            "readingOrderRole": "figure-text",
            "parent": "p1-b0",
        }
    )
    assert any("names parent 'p1-b0', not a figure" in p for p in da.check(doc, unassembled=True))
    blocks[2]["parent"] = "p1-b1"
    blocks.append(
        {
            "id": "p1-b3",
            "type": "caption",
            "bbox": [1, 1, 2, 2],
            "readingOrder": 3,
            "content": "Obr. 1",
            "readingOrderRole": "caption",
            "parentBlockId": "p9-b9",
        }
    )
    assert any("caption p1-b3 names 'p9-b9'" in p for p in da.check(doc, unassembled=True))
    blocks[3]["parentBlockId"] = "p1-b1"
    assert da.check(doc, _schema(), unassembled=True) == []


def test_a_routing_entry_that_says_what_a_page_shows_fails():
    """Ask 14 is withdrawn (#84 decision 6): `graphics` and `tables` stay out of docproc."""
    doc = _digital()
    doc["metadata"]["routing"]["pages"][1].update(graphics=1, tables=0)
    assert any("routing carries ['graphics', 'tables']" in p for p in da.check(doc, unassembled=True))


def _flow_schema_path():
    path = _SCHEMA.parent / "docproc.flow.schema.json"
    if not path.is_file():
        pytest.skip(f"no digital-convert checkout beside the hub ({path})")
    return path


def test_an_unplaced_office_block_is_held_to_the_flow_profile_only_when_asked(tmp_path, capsys):
    """An office text box the rendering cannot place has no box (rich.docx's, on the digital lane):
    digital-convert validates such a docproc against the flow profile (`docproc_writer.schema_of`), and
    `--flow-schema` does the same here. Without it the draft holds, as for every PDF."""
    doc = _digital()
    doc["pages"][0]["blocks"].append(
        {
            "id": "p1-b1",
            "type": "paragraph",
            "readingOrder": 1,
            "content": "Poznámka v rámečku.",
            "lines": [{"text": "Poznámka v rámečku.", "bboxPrecision": "absent"}],
        }
    )
    assert da.missing_geometry(doc) == 1 and da.missing_geometry(_digital()) == 0
    path = tmp_path / "rich.docproc.json"
    path.write_text(json.dumps(doc), encoding="utf-8")
    assert da.main([str(path), "--unassembled", "--schema", str(_SCHEMA)]) == 1
    assert "'bbox' is a required property" in capsys.readouterr().out
    flow = _flow_schema_path()
    assert da.main([str(path), "--unassembled", "--schema", str(_SCHEMA), "--flow-schema", str(flow)]) == 0
    assert "flow profile: 1 page(s) or block(s) without a size or box" in capsys.readouterr().out
    whole = tmp_path / "whole.docproc.json"
    whole.write_text(json.dumps(_digital()), encoding="utf-8")
    assert da.main([str(whole), "--unassembled", "--schema", str(_SCHEMA), "--flow-schema", str(flow)]) == 0
    assert "flow profile" not in capsys.readouterr().out, "a docproc with its geometry keeps the draft"
