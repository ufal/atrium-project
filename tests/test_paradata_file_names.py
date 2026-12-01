"""The file a run's paradata go to (`atrium_paradata.ParadataLogger.paradata_ref`, atrium-project#84).

`run_id` has a one-second resolution, so the old name `<run_id>_<program>.json` let two runs of one
program, started in the same second into one directory, write one file: the later overwrote the
earlier. The name now carries the first 8 hex digits of the run's `run_uuid` as well, and keeps the
`_<program>.json` ending the tools' globs read (`*_nlp-enrich.json`, `*_pipeline-run.json`).
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

_SHARED = Path(__file__).resolve().parents[1] / "docs" / "templates" / "shared"
sys.path.insert(0, str(_SHARED))

import atrium_paradata as ap  # noqa: E402

NAME = re.compile(r"^\d{6}-\d{6}-[0-9a-f]{8}_translator\.json$")


def _logger(tmp_path):
    return ap.ParadataLogger(program="translator", config={}, paradata_dir=str(tmp_path))


def test_the_file_name_is_run_id_uuid_fragment_and_program(tmp_path):
    logger = _logger(tmp_path)
    name = Path(logger.paradata_ref).name
    assert NAME.match(name), name
    assert name.startswith(logger.run_id + "-")
    assert logger.run_uuid.rsplit(":", 1)[-1].startswith(name.split("-")[2].split("_")[0])
    assert logger.file_stem + ".json" == name


def test_two_runs_in_the_same_second_write_two_files(tmp_path):
    first, second = _logger(tmp_path), _logger(tmp_path)
    second._run_id = first._run_id  # the same second
    first.finalize()
    second.finalize()
    files = sorted(tmp_path.glob("*_translator.json"))
    assert len(files) == 2, "the later run must not overwrite the earlier"
    assert Path(first.paradata_ref) != Path(second.paradata_ref)


def test_a_logger_without_a_directory_still_names_its_run_uuid():
    logger = ap.ParadataLogger(program="translator", config={}, paradata_dir=None)
    assert logger.paradata_ref == logger.run_uuid


def test_a_restored_logger_keeps_the_file_it_started_with(tmp_path):
    logger = _logger(tmp_path)
    restored = ap.ParadataLogger._from_state_dict(logger._to_state_dict())
    assert restored.paradata_ref == logger.paradata_ref


def test_the_bash_stages_state_file_carries_the_same_stem(tmp_path):
    """`atrium_paradata.py start` prints the state file the shell stages pass on."""
    result = subprocess.run(
        [
            sys.executable,
            str(_SHARED / "atrium_paradata.py"),
            "start",
            "--program",
            "nlp-enrich",
            "--paradata-dir",
            str(tmp_path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    state = Path(result.stdout.strip().splitlines()[-1])
    assert state.exists()
    assert re.match(r"^\.state_\d{6}-\d{6}-[0-9a-f]{8}_nlp-enrich\.json$", state.name), state.name
