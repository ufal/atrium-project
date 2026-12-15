"""The pipeline's assemble step for a mixed PDF (`tools/e2e/docproc_assemble.py`; docproc 1.1, the draft
in ARUP-CAS/aiscr-docs-pipeline#21, routing in #22): one source per page, the ATR's current output
normalised, the caption check, and every gap an error.

The draft's own example (`mixed-six-pages.json`) is rebuilt from what the two producers write. The schema
is digital-convert's vendored copy, read from a sibling checkout as Hub Self-Check clones it; without one
the schema checks are skipped (and say so).

Run: pytest tests/test_docproc_assemble.py
"""

from __future__ import annotations

import copy
import importlib.util
import json
import sys
from pathlib import Path

import pytest

HUB = Path(__file__).resolve().parents[1]
SCHEMA = HUB.parent / "atrium-digital-convert" / "schemas" / "docproc" / "1.1" / "docproc.schema.json"
EXAMPLE = SCHEMA.parent / "examples" / "mixed-six-pages.json"


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HUB / "tools" / "e2e" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


assemble_mod = _load("docproc_assemble")
standin_mod = _load("atr_standin")
docproc_assert = _load("docproc_assert")


def _schema():
    if not SCHEMA.is_file():
        pytest.skip(f"no digital-convert checkout beside the hub ({SCHEMA})")
    return json.loads(SCHEMA.read_text(encoding="utf-8"))


def _line(text, box, precision="measured"):
    return {"text": text, "bbox": box, "bboxPrecision": precision}


def _page(number, blocks):
    return {"pageNumber": number, "width": 600, "height": 800, "coordinateUnit": "pt", "rotation": 0, "blocks": blocks}


def _route(page, route, verdict, reason=None):
    row = {"page": page, "route": route, "text_layer_verdict": verdict, "forced": False}
    if reason:
        row["reason"] = reason
    return row


def _example():
    """The draft's six-page example; its own copy when the checkout is beside the hub, else a minimal twin."""
    if EXAMPLE.is_file():
        return json.loads(EXAMPLE.read_text(encoding="utf-8"))
    pytest.skip(f"no digital-convert checkout beside the hub ({EXAMPLE})")


def _producers(example):
    """digital-convert's own docproc and the ATR's, as each writes them, for the example's document.

    digital-convert reads pages 1-4 (on 2 and 4 a figure with only a footer, or a header and a caption),
    routes page 5 `atr` (an earlier OCR layer; routing only) and page 6 `empty`. The ATR reads the whole
    document with 2, 4 and 5 forced, in its current shape: routes `digital`/`forced`, `bbox_precision`."""
    pages = {p["pageNumber"]: p for p in example["pages"]}
    dc_pages = [copy.deepcopy(pages[1]), copy.deepcopy(pages[3])]
    dc_pages.append(
        _page(
            2,
            [
                {"id": "p2-b0", "type": "figure", "bbox": [50, 40, 550, 700], "readingOrder": 0},
                {
                    "id": "p2-b1",
                    "type": "footer",
                    "bbox": [286, 734, 310, 750],
                    "readingOrder": 1,
                    "content": "2",
                    "lines": [_line("2", [286, 734, 310, 750])],
                },
            ],
        )
    )
    dc_pages.append(
        _page(
            4,
            [
                {
                    "id": "p4-b0",
                    "type": "header",
                    "bbox": [55, 10, 165, 25],
                    "readingOrder": 0,
                    "content": "Survey report",
                    "lines": [_line("Survey report", [55, 10, 165, 25])],
                },
                {
                    "id": "p4-b1",
                    "type": "figure",
                    "bbox": [50, 40, 550, 480],
                    "readingOrder": 1,
                    "captionBlockId": "p4-b2",
                },
                {
                    "id": "p4-b2",
                    "type": "caption",
                    "bbox": [50, 490, 300, 505],
                    "readingOrder": 2,
                    "content": "Obr. 4 Plan of trench A",
                    "readingOrderRole": "caption",
                    "parentBlockId": "p4-b1",
                    "lines": [_line("Obr. 4 Plan of trench A", [50, 490, 300, 505])],
                },
            ],
        )
    )
    digital = {
        "version": "1.1",
        "pageCount": 6,
        "metadata": {
            "routing": {
                "pages": [
                    _route(1, "digital-convert", "digital"),
                    _route(2, "digital-convert", "digital"),
                    _route(3, "digital-convert", "digital"),
                    _route(4, "digital-convert", "digital"),
                    _route(5, "atr", "ocr", "suspected_ocr_layer: an invisible text layer over the page image"),
                    _route(6, "empty", "blank"),
                ]
            }
        },
        "pages": sorted(dc_pages, key=lambda p: p["pageNumber"]),
    }
    atr_pages = []
    for number in (2, 4, 5):
        page = copy.deepcopy(pages[number])
        for block in page["blocks"]:
            for line in block.get("lines") or []:
                line["bbox_precision"] = line.pop("bboxPrecision")
        atr_pages.append(page)
    forced = {2: "figure_with_limited_text", 4: "figure_with_limited_text", 5: "suspected_ocr_layer"}
    rows = []
    for number in range(1, 7):
        verdict = {5: "ocr", 6: "blank"}.get(number, "digital")
        if number in forced:
            rows.append(
                {
                    "page": number,
                    "route": "forced",
                    "reason": forced[number],
                    "forced_reason": forced[number],
                    "text_layer": True,
                    "text_layer_verdict": verdict,
                    "classifier_label": "text",
                }
            )
        elif number == 6:
            rows.append(
                {
                    "page": number,
                    "route": "empty",
                    "reason": "no_layout_blocks",
                    "text_layer": False,
                    "text_layer_verdict": verdict,
                }
            )
        else:
            rows.append(
                {"page": number, "route": "digital", "reason": "ok", "text_layer": True, "text_layer_verdict": verdict}
            )
    atr = {"version": "1.1", "pageCount": 6, "metadata": {"routing": {"pages": rows}}, "pages": atr_pages}
    return digital, atr, forced


def test_the_drafts_example_is_rebuilt_from_the_two_producers():
    example = _example()
    digital, atr, forced = _producers(example)
    document, report = assemble_mod.assemble(digital, atr, forced)
    rows = [{k: v for k, v in row.items() if k != "reason"} for row in document["metadata"]["routing"]["pages"]]
    assert rows == example["metadata"]["routing"]["pages"]
    assert document["pages"] == example["pages"]
    assert report["pages"] == {"digital-convert": [1, 3], "atr": [2, 4, 5], "empty": [6]}
    assert report["warnings"] == {"4": ["possible_caption_loss"]}
    assert report["atr_routes"]["1"] == "digital: ok"
    assert assemble_mod.validate(document, _schema()) == []
    assert docproc_assert.check(document, _schema(), expect_forced="2,4,5", expect_atr="2,4,5") == []


def test_a_caption_the_atr_kept_gives_no_warning():
    digital, atr, forced = _producers(_example())
    page4 = next(p for p in atr["pages"] if p["pageNumber"] == 4)
    page4["blocks"].append(
        {
            "id": "p4-b9",
            "type": "caption",
            "bbox": [50, 490, 300, 505],
            "readingOrder": 2,
            "content": "Obr.  4 plan of   trench A",
            "confidence": 0.9,
        }
    )
    document, report = assemble_mod.assemble(digital, atr, forced)
    assert report["warnings"] == {}
    assert all("warnings" not in row for row in document["metadata"]["routing"]["pages"])


@pytest.mark.parametrize(
    "atr_text, found",
    [
        ("Obr. 12. Řez sondou S3, pohled od severu", True),  # read as is
        ("obr. 12. Žez sondou S3, pohled od sevcru", True),  # OCR's letter slips
        ("Obr. 12. Rez sondou S3,\npohled od severu", True),  # diacritics lost, another line break
        ("Obr. 14. Řez sondou S3, pohled od severu", False),  # a sibling caption with another number
        ("Pohled na výkop od jihu", False),  # another text
        ("", False),
    ],
)
def test_a_caption_counts_as_read_despite_ocr_slips_but_not_for_a_sibling(atr_text, found):
    """The cluster run of 15 December (aiscr-docs-pipeline#22): an exact match warned on 18 of 44 pages whose
    captions were all read, with OCR errors in Czech letters or other line breaks. Invented captions."""
    assert assemble_mod.caption_found("Obr. 12. Řez sondou S3, pohled od severu", atr_text) is found


def test_a_caption_lost_beside_its_sibling_still_warns():
    digital, atr, forced = _producers(_example())
    page4 = next(p for p in digital["pages"] if p["pageNumber"] == 4)
    caption = next(b for b in page4["blocks"] if b["type"] == "caption")
    caption["content"], caption["lines"][0]["text"] = "Obr. 13. Řez sondou S3", "Obr. 13. Řez sondou S3"
    atr_page4 = next(p for p in atr["pages"] if p["pageNumber"] == 4)
    atr_page4["blocks"].append(
        {
            "id": "p4-b9",
            "type": "caption",
            "bbox": [50, 490, 300, 505],
            "readingOrder": 2,
            "content": "obr. 14. Žez sondou S3",
            "confidence": 0.9,
        }
    )
    _, report = assemble_mod.assemble(digital, atr, forced)
    assert report["warnings"] == {"4": ["possible_caption_loss"]}
    atr_page4["blocks"][-1]["content"] = "obr. 13. Žez sondou S3"
    _, report = assemble_mod.assemble(digital, atr, forced)
    assert report["warnings"] == {}


def test_the_atrs_lines_are_normalised_and_a_line_without_precision_fails():
    digital, atr, forced = _producers(_example())
    page5 = next(p for p in atr["pages"] if p["pageNumber"] == 5)
    page5["blocks"][0]["lines"].append({"text": "no box", "bbox": None, "bbox_precision": "derived"})
    document, _ = assemble_mod.assemble(digital, atr, forced)
    lines = next(p for p in document["pages"] if p["pageNumber"] == 5)["blocks"][0]["lines"]
    assert lines[-1] == {"text": "no box", "bboxPrecision": "absent"}
    assert all("bbox_precision" not in line for line in lines)
    page5["blocks"][0]["lines"].append({"text": "silent", "bbox": [1, 2, 3, 4]})
    with pytest.raises(assemble_mod.AssembleError, match="says None of its precision"):
        assemble_mod.assemble(digital, atr, forced)


def test_every_gap_is_an_error_never_a_missing_page():
    digital, atr, forced = _producers(_example())
    missing = copy.deepcopy(atr)
    missing["pages"] = [p for p in missing["pages"] if p["pageNumber"] != 4]
    with pytest.raises(assemble_mod.AssembleError, match="page 4 was forced, but the ATR returned no page"):
        assemble_mod.assemble(digital, missing, forced)
    with pytest.raises(assemble_mod.AssembleError, match="page 5: digital-convert routes it 'atr'"):
        assemble_mod.assemble(digital, atr, {2: "figure_with_limited_text", 4: "figure_with_limited_text"})
    shorter = copy.deepcopy(atr)
    shorter["pageCount"] = 5
    with pytest.raises(assemble_mod.AssembleError, match="the ATR counts 5 pages"):
        assemble_mod.assemble(digital, shorter, forced)
    with pytest.raises(assemble_mod.AssembleError, match="there is no ATR docproc"):
        assemble_mod.assemble(digital, None, forced)


def test_a_document_digital_convert_reads_whole_needs_no_atr():
    digital, _, _ = _producers(_example())
    rows = digital["metadata"]["routing"]["pages"]
    rows[4] = _route(5, "digital-convert", "digital")
    digital["pages"].append(
        _page(
            5,
            [
                {
                    "id": "p5-b0",
                    "type": "paragraph",
                    "bbox": [1, 1, 2, 2],
                    "readingOrder": 0,
                    "content": "x",
                    "lines": [_line("x", [1, 1, 2, 2])],
                }
            ],
        )
    )
    digital["pages"].sort(key=lambda p: p["pageNumber"])
    document, report = assemble_mod.assemble(digital, None, {})
    assert report["pages"]["atr"] == [] and report["pages"]["empty"] == [6]
    assert assemble_mod.default_forced(digital) == {}


def test_the_default_forced_pages_are_digital_converts_atr_pages_by_reason_code():
    digital, _, _ = _producers(_example())
    assert assemble_mod.default_forced(digital) == {5: "suspected_ocr_layer"}


def test_the_cli_writes_the_docproc_its_report_and_its_run(tmp_path, monkeypatch):
    schema = _schema()
    digital, atr, forced = _producers(_example())
    paths = {}
    for name, value in (
        ("digital", digital),
        ("atr", atr),
        ("schema", schema),
        ("forced", {str(k): v for k, v in forced.items()}),
    ):
        paths[name] = tmp_path / f"{name}.json"
        paths[name].write_text(json.dumps(value), encoding="utf-8")
    monkeypatch.setenv("ATRIUM_HUB_VERSION", "test")
    monkeypatch.delenv("ATRIUM_PARADATA_JOB", raising=False)
    out = tmp_path / "out" / "assembled.json"
    code = assemble_mod.main(
        [
            str(paths["digital"]),
            str(paths["atr"]),
            "--forced-json",
            str(paths["forced"]),
            "--schema",
            str(paths["schema"]),
            "--out",
            str(out),
            "--report",
            str(tmp_path / "r.json"),
            "--paradata-dir",
            str(tmp_path / "para"),
        ]
    )
    assert code == 0
    data = out.read_bytes()
    (run_path,) = (tmp_path / "para").glob("*.json")
    run = json.loads(run_path.read_text(encoding="utf-8"))
    assert run["program"] == "docproc-assemble" and run["repository"] == "https://github.com/ufal/atrium-project"
    assert [(i["name"], i.get("stored")) for i in run["inputs"]] == [
        ("atr/docproc-json", False),
        ("docproc-atr", False),
    ]
    import hashlib

    assert run["outputs"][0]["name"] == "atr/docproc-json"
    assert run["outputs"][0]["sha512"] == hashlib.sha512(data).hexdigest()
    assert run["parameters"]["page_warnings"] == {"4": ["possible_caption_loss"]}
    assert run["parameters"]["caption_match"] == assemble_mod.CAPTION_MATCH


def test_the_cli_writes_nothing_when_a_page_is_missing(tmp_path, capsys):
    schema = _schema()
    digital, atr, _ = _producers(_example())
    for name, value in (("digital", digital), ("atr", atr), ("schema", schema)):
        (tmp_path / f"{name}.json").write_text(json.dumps(value), encoding="utf-8")
    out = tmp_path / "assembled.json"
    code = assemble_mod.main(
        [
            str(tmp_path / "digital.json"),
            str(tmp_path / "atr.json"),
            "--forced",
            "2=x",
            "--schema",
            str(tmp_path / "schema.json"),
            "--out",
            str(out),
        ]
    )
    assert code == 1 and not out.exists()
    assert "page 5: digital-convert routes it 'atr'" in capsys.readouterr().out


def test_the_stand_in_and_the_assembler_give_a_valid_stored_docproc():
    """What the born-digital lane runs: digital-convert's docproc → the ATR stand-in → assembled → checked."""
    schema = _schema()
    digital, _, _ = _producers(_example())
    forced = standin_mod.default_forced(digital)
    atr = standin_mod.standin(digital, {5: ["Zpráva o výzkumu", "Sonda 1"]}, forced, {5: (600.0, 800.0)})
    assert {r["page"]: r["route"] for r in atr["metadata"]["routing"]["pages"]} == {
        1: "digital",
        2: "digital",
        3: "digital",
        4: "digital",
        5: "forced",
        6: "empty",
    }
    assert "pipeline" not in atr and "processedAt" not in atr and "imageRef" not in json.dumps(atr)
    document, report = assemble_mod.assemble(digital, atr, forced)
    assert report["pages"] == {"digital-convert": [1, 2, 3, 4], "atr": [5], "empty": [6]}
    assert assemble_mod.validate(document, schema) == []
    assert docproc_assert.check(document, schema, expect_atr="5", expect_forced="5", expect_figures="1,2,3,4,5") == []
    assert docproc_assert.check(digital, schema, expect_atr="5", expect_forced="none", unassembled=True) == []
