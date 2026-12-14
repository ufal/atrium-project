"""Tests for scripts/merge_paradata.py and the chain sample's merged paradata (atrium-project#84 Q23).

The chain sample (`fixtures/chain/CTX000000003/`) keeps what four tools wrote for one document: eight
run files, since nlp-enrich ran as four stages and their pipeline run. Its `merged/` is the job crate
and the paradata of the two stored distributions merged from them, and `crate/` the record's crate,
one action per step. Both are rebuilt here and compared byte for byte, and the three ways to build a
job crate (run by run, merged at the end, or a mix) must give the same bytes.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import sys
from pathlib import Path

import pytest

_HUB_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_HUB_ROOT / "docs" / "templates" / "shared"))

import atrium_rocrate as rc  # noqa: E402


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


merge_paradata = _load("merge_paradata", _HUB_ROOT / "scripts" / "merge_paradata.py")
rocrate_check = _load("rocrate_check_for_merge", _HUB_ROOT / "tools" / "ci" / "rocrate_check.py")

CHAIN = _HUB_ROOT / "fixtures" / "chain" / "CTX000000003"
RECORD = CHAIN / "records" / "4_kw.json"
TEITOK = CHAIN / "teitok" / "CTX000000003.teitok.xml"
STORE = ["--store", "atrium/document-json={}".format(RECORD), "--store", "atr/teitok-xml={}".format(TEITOK)]
SERVICES = ["ocr-postprocess", "page-classification", "nlp-enrich", "keyword-extract"]


def _run_files():
    return sorted((CHAIN / "paradata").glob("*/*.json"))


def _files(root: Path):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def test_the_committed_merge_is_what_the_script_writes(tmp_path):
    out = tmp_path / "merged"
    argv = ["--job-dir", str(CHAIN), "--doc-id", "CTX000000003", "--out", str(out), "--expect", *SERVICES, *STORE]
    assert merge_paradata.main(argv) == 0
    assert _files(out) == _files(CHAIN / "merged")
    assert sorted(_files(out)) == [
        "job/ro-crate-metadata.json",
        "paradata/atr/teitok-xml/ro-crate-metadata.json",
        "paradata/atrium/document-json/ro-crate-metadata.json",
    ]


def test_the_records_paradata_are_its_four_steps_in_chain_order():
    crate = json.loads(
        (CHAIN / "merged" / "paradata" / "atrium" / "document-json" / "ro-crate-metadata.json").read_text()
    )
    by_id = {e["@id"]: e for e in crate["@graph"]}
    programs = [
        json.loads(by_id[m["@id"]]["paradataRecord"]).get("program") or "nlp-enrich" for m in by_id["./"]["mentions"]
    ]
    assert programs == SERVICES
    digest = hashlib.sha512(RECORD.read_bytes()).hexdigest()
    assert by_id["./"]["about"] == {"@id": "#atrium/document-json@" + digest[:16]}
    # Distributions only: the page image page-classification read is no input of the stored paradata.
    assert "CTX000000003-1.png" not in json.dumps(crate)


def test_the_committed_record_crate_has_one_action_per_step(tmp_path):
    out = rocrate_check.build_record(RECORD, [str(p) for p in _run_files()], tmp_path / "crate")
    assert (out / "ro-crate-metadata.json").read_bytes() == (CHAIN / "crate" / "ro-crate-metadata.json").read_bytes()
    crate = json.loads((out / "ro-crate-metadata.json").read_text())
    assert len([e for e in crate["@graph"] if e.get("@type") == "CreateAction"]) == 4


def _in_time_order(paths):
    return sorted(paths, key=lambda p: json.loads(p.read_text())["start_time"])


def test_run_by_run_at_the_end_or_a_mix_give_the_same_bytes(tmp_path):
    runs = _in_time_order(_run_files())
    # 1. Created first, then each run added as it finishes (what ATRIUM_PARADATA_JOB does).
    job = tmp_path / "accumulated.job.json"
    assert rc._cli(["--job", str(job), "--job-init", "--doc-id", "CTX000000003"]) == 0
    for path in runs:
        rc.add_to_job_file(str(job), [json.loads(path.read_text())])
    # 2. Merged at the end from the run files alone.
    assert (
        merge_paradata.main(
            ["--job-dir", str(CHAIN), "--doc-id", "CTX000000003", "--out", str(tmp_path / "end"), *STORE]
        )
        == 0
    )
    # 3. A mix: the first half accumulated, the rest returned as actions by services.
    mixed = tmp_path / "mix"
    (mixed / "actions").mkdir(parents=True)
    half = len(runs) // 2
    rc.add_to_job_file(
        str(mixed / "CTX000000003.job.json"), [json.loads(p.read_text()) for p in runs[:half]], doc_id="CTX000000003"
    )
    for n, path in enumerate(runs[half:]):
        action = rc.action_from_paradata(merge_paradata.load(path))
        (mixed / "actions" / "{}.json".format(n)).write_text(json.dumps(action), encoding="utf-8")
    assert merge_paradata.main(["--job-dir", str(mixed), "--out", str(tmp_path / "mixed"), *STORE]) == 0
    end = (tmp_path / "end" / "job" / "ro-crate-metadata.json").read_bytes()
    assert job.read_bytes() == end == (tmp_path / "mixed" / "job" / "ro-crate-metadata.json").read_bytes()
    assert _files(tmp_path / "mixed" / "paradata") == _files(tmp_path / "end" / "paradata")


def test_collect_skips_hidden_files_and_its_own_output(tmp_path):
    shutil.copytree(CHAIN / "paradata", tmp_path / "work" / "paradata")
    (tmp_path / "work" / "paradata" / ".state_x.json").write_text("{}", encoding="utf-8")
    assert (
        merge_paradata.main(["--job-dir", str(tmp_path / "work"), "--out", str(tmp_path / "work" / "paradata" / "out")])
        == 0
    )
    found = merge_paradata.collect(tmp_path / "work", tmp_path / "work" / "paradata" / "out")
    assert len(found) == len(_run_files()) and not [p for p in found if p.name.startswith(".")]


def test_a_merge_problem_writes_nothing_and_exits_1(tmp_path, capsys):
    stale = ["--store", "atrium/document-json={}".format(CHAIN / "records" / "3_nlp.json")]
    assert (
        merge_paradata.main(["--job-dir", str(CHAIN), "--out", str(tmp_path / "out"), *stale, "--expect", "translator"])
        == 1
    )
    err = capsys.readouterr().err
    assert "not the end of its chain" in err and "no run of translator" in err
    assert not (tmp_path / "out").exists()


def test_a_hand_edited_job_crate_is_refused(tmp_path, capsys):
    job = tmp_path / "CTX000000003.job.json"
    job.write_bytes((CHAIN / "merged" / "job" / "ro-crate-metadata.json").read_bytes())
    assert rc._cli(["--job", str(job), "--job-verify", "--expect", *SERVICES]) == 0
    job.write_text(job.read_text().replace('"version": "2.0.2-beta"', '"version": "9.9.9"', 1), encoding="utf-8")
    assert rc._cli(["--job", str(job), "--job-verify"]) == 1
    assert "not the rendering of its blocks" in capsys.readouterr().err


def test_nothing_to_merge_is_a_usage_error(tmp_path):
    with pytest.raises(SystemExit) as exc:
        merge_paradata.main(["--out", str(tmp_path)])
    assert exc.value.code == 2


def test_the_original_name_the_workflow_passed_is_taken(tmp_path, capsys):
    """atrium-project#84, 13 December: the original's distribution name is whatever the workflow
    passes in. The chain sample starts at the docproc, so no step names the original and the merge
    is the same under any name; a name that is another distribution's is a usage error."""
    out = tmp_path / "merged"
    argv = ["--job-dir", str(CHAIN), "--doc-id", "CTX000000003", "--out", str(out), "--expect", *SERVICES, *STORE]
    assert merge_paradata.main(argv + ["--original-name", "soubor/pdf"]) == 0
    assert _files(out) == _files(CHAIN / "merged")
    bad = ["--job-dir", str(CHAIN), "--out", str(tmp_path / "bad"), "--original-name", "atrium/document-json"]
    assert merge_paradata.main(bad) == 2
    assert "cannot name the original" in capsys.readouterr().err
    assert not (tmp_path / "bad").exists()
