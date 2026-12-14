"""Tests for scripts/record_from_answer.py (atrium-project#84, 13 December: answer 4).

AMČR stores the record exactly as the record builder writes it, and the pipeline checks its SHA-512
before it hands the record over. The chain sample's last record (`fixtures/chain/CTX000000003/records/
4_kw.json`) is what keyword-extract wrote, and its run names it by SHA-512: wrapped in a service
answer however that answer is serialised, the script gives the same bytes back, or writes nothing.
"""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest

_HUB_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_HUB_ROOT / "docs" / "templates" / "shared"))

import atrium_rocrate as rc  # noqa: E402
from atrium_document import record_bytes  # noqa: E402

_spec = importlib.util.spec_from_file_location("record_from_answer", _HUB_ROOT / "scripts" / "record_from_answer.py")
record_from_answer = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(record_from_answer)

CHAIN = _HUB_ROOT / "fixtures" / "chain" / "CTX000000003"
RECORD = CHAIN / "records" / "4_kw.json"
RUN = next((CHAIN / "paradata" / "keyword-extract").glob("*.json"))


def _answer():
    """keyword-extract's answer as a service gives it: the record and the call's CreateAction."""
    action = rc.action_from_paradata(json.loads(RUN.read_text(encoding="utf-8")))
    return {"document_json": json.loads(RECORD.read_text(encoding="utf-8")), "paradata": action}


@pytest.mark.parametrize(
    "dump",
    [
        lambda a: json.dumps(a, ensure_ascii=False, separators=(",", ":")),  # Starlette's JSONResponse
        lambda a: json.dumps(a),  # \\u escapes
        lambda a: json.dumps(a, indent=4, ensure_ascii=False),
    ],
    ids=["compact", "ascii", "indented"],
)
def test_the_stored_bytes_come_back_from_the_answer(tmp_path, dump):
    path = tmp_path / "answer.json"
    path.write_text(dump(_answer()), encoding="utf-8")
    out = tmp_path / "record.json"
    assert record_from_answer.main([str(path), "--out", str(out)]) == 0
    assert out.read_bytes() == RECORD.read_bytes()


def test_a_record_that_is_not_the_one_the_paradata_name_writes_nothing(tmp_path, capsys):
    answer = _answer()
    answer["document_json"]["doc_id"] = "CTX000000004"
    path = tmp_path / "answer.json"
    path.write_text(json.dumps(answer), encoding="utf-8")
    out = tmp_path / "record.json"
    assert record_from_answer.main([str(path), "--out", str(out)]) == 1
    assert "cannot be recovered" in capsys.readouterr().err
    assert not out.exists()


def test_a_record_handed_back_unchanged_is_checked_against_the_version_read():
    answer = _answer()
    action = copy.deepcopy(answer["paradata"])
    action["object"] = [dict(e) for e in action["result"] if e.get("name") == "atrium/document-json"]
    action["result"] = []
    data = record_from_answer.stored_record({"document_json": answer["document_json"], "paradata": action})
    assert hashlib.sha512(data).hexdigest() == hashlib.sha512(RECORD.read_bytes()).hexdigest()


@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda a: a.pop("document_json"), "no record"),
        (lambda a: a.pop("paradata"), "no paradata"),
        (lambda a: a["paradata"].update(result=[], object=[]), "name no atrium/document-json version"),
    ],
)
def test_an_answer_that_cannot_be_checked_is_refused(mutate, message):
    answer = _answer()
    mutate(answer)
    with pytest.raises(record_from_answer.AnswerError, match=message):
        record_from_answer.stored_record(answer)


def test_the_stored_form_is_the_builders():
    record = json.loads(RECORD.read_text(encoding="utf-8"))
    assert record_bytes(record) == RECORD.read_bytes()
    assert not RECORD.read_bytes().endswith(b"\n")
