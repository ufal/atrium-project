#!/usr/bin/env python3
"""merge_paradata.py — one document's runs, merged into what AMČR stores (atrium-project#84 Q23).

Each step of a job leaves its run somewhere: a command line writes a paradata file (and, with
``ATRIUM_PARADATA_JOB`` set, adds it to the job crate), a service returns its ``CreateAction`` (and
the job crate it was given, with its run added). This script collects all of them for ONE document
and writes, with ``atrium_rocrate.merge_job()``:

* ``<out>/job/ro-crate-metadata.json`` — the job crate: every run, one block per service;
* ``<out>/paradata/<distribution>/ro-crate-metadata.json`` — the paradata of each stored
  distribution (contract §6/§8): the steps of its chain, in data order.

What it reads under ``--job-dir`` (path-sorted, so the result does not depend on the file system):

* job crates: ``**/*.job.json``;
* paradata files: ``**/paradata/**/*.json``;
* the actions services returned: ``**/actions/*.json``;

never a hidden file (a running stage's ``.state_*`` file), a crate this script wrote
(``ro-crate-metadata.json``: its runs are projected, not as the steps wrote them) nor anything under
``--out``. ``--source``
adds files by name. ``--original-name`` is the original file's distribution name as the workflow passed
it to every step (``original`` by default): no tool renames it, so a step that named it otherwise is a
problem (atrium-project#84, 13 December). The merge fails fast and writes nothing when the runs do not give one complete
chain for what is stored (exit 1, every problem on stderr). ``--validate`` then checks every crate
written with the RO-Crate validator (RO-Crate 1.2, Process Run Crate 0.5; ``tools/ci/rocrate_check.py``,
after ``pip install -r tools/ci/requirements-rocrate.txt``).

Usage::

    python3 scripts/merge_paradata.py --job-dir work --doc-id CTX000000003 --out work/merged \\
        --store atrium/document-json=work/records/4_kw.json --expect ocr-postprocess keyword-extract --validate
    python3 scripts/merge_paradata.py --job-dir work --out work/merged --original-name soubor/pdf

Exit 0: written (and valid); 1: a merge problem or a validator issue; 2: usage error.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, List, Optional, Sequence

_HUB_ROOT = Path(__file__).resolve().parents[1]
_SHARED = _HUB_ROOT / "docs" / "templates" / "shared"
if str(_SHARED) not in sys.path:
    sys.path.insert(0, str(_SHARED))

import atrium_rocrate as rc  # noqa: E402  (needs the path above)
from atrium_paradata import migrate_paradata  # noqa: E402

#: The patterns a job directory is read by, relative to it.
PATTERNS = ("**/*.job.json", "**/paradata/**/*.json", "**/actions/*.json")


def collect(job_dir: Path, out: Optional[Path] = None) -> List[Path]:
    """The files under `job_dir` the merge reads, each once, path-sorted: no hidden file, no
    `ro-crate-metadata.json`, nothing under `out`."""
    found = set()
    out_abs = out.resolve() if out else None
    for pattern in PATTERNS:
        for path in job_dir.glob(pattern):
            rel = path.relative_to(job_dir)
            if not path.is_file() or any(part.startswith(".") for part in rel.parts):
                continue
            if path.name == rc.METADATA_FILENAME:
                continue
            if out_abs and (path.resolve() == out_abs or out_abs in path.resolve().parents):
                continue
            found.add(path)
    return sorted(found)


def load(path: Path) -> Any:
    """A source as the merge takes it: a crate or an action as it is, a paradata record read as 3.0."""
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if isinstance(data, dict) and not data.get("@graph") and data.get("@type") != "CreateAction":
        data = migrate_paradata(data)
    return data


def _stored(pairs: Sequence[str]) -> Optional[dict]:
    if not pairs:
        return None
    stored = {}
    for pair in pairs:
        name, _, path = pair.partition("=")
        if not name or not path:
            raise SystemExit("--store takes NAME=FILE, not {!r}".format(pair))
        stored[name] = rc.hashlib.sha512(Path(path).read_bytes()).hexdigest()
    return stored


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--job-dir", type=Path, default=None, help="where the job's runs are (see PATTERNS)")
    parser.add_argument("--source", nargs="+", default=[], type=Path, help="more files to merge, by name")
    parser.add_argument("--out", type=Path, required=True, help="where job/ and paradata/ are written")
    parser.add_argument("--doc-id", default=None, help="the document's id (else the job crate's)")
    parser.add_argument(
        "--store", action="append", default=[], metavar="NAME=FILE", help="a stored distribution's file"
    )
    parser.add_argument("--expect", nargs="+", default=[], metavar="SERVICE", help="services that must have run")
    parser.add_argument(
        "--on-rerun", choices=rc.RERUN_POLICIES, default=None, help="a re-run of a step on the same inputs"
    )
    parser.add_argument("--projection", choices=rc.PROJECTIONS, default="distributions")
    parser.add_argument(
        "--original-name",
        default=None,
        metavar="NAME",
        help="the original file's distribution name, as the workflow passed it to every step (default: original)",
    )
    parser.add_argument("--views", default="job,paradata", help="which views to write (job, paradata)")
    parser.add_argument("--validate", action="store_true", help="check every crate written with the RO-Crate validator")
    parser.add_argument("--validator", default="rocrate-validator", help="the validator command, with --validate")
    args = parser.parse_args(argv)

    paths = (collect(args.job_dir, args.out) if args.job_dir else []) + list(args.source)
    if not paths:
        parser.error("nothing to merge: give --job-dir or --source")
    try:
        result = rc.merge_job(
            [load(p) for p in paths],
            doc_id=args.doc_id,
            stored=_stored(args.store),
            expect=args.expect,
            on_rerun=args.on_rerun,
            projection=args.projection,
            original_name=args.original_name,
        )
    except rc.MergeError as exc:
        for problem in exc.problems:
            print("PROBLEM: " + problem, file=sys.stderr)
        print("❌ {} problem(s) in {} file(s); nothing written".format(len(exc.problems), len(paths)), file=sys.stderr)
        return 1
    except ValueError as exc:  # a usage error: --original-name that cannot be the original's
        print("PROBLEM: " + str(exc), file=sys.stderr)
        return 2
    written = rc.write_job(result, str(args.out), [v.strip() for v in args.views.split(",") if v.strip()])
    for path in written:
        print(path)
    print("✅ {} file(s) merged into {} crate(s)".format(len(paths), len(written)))
    if not args.validate:
        return 0

    import shlex
    import shutil

    sys.path.insert(0, str(_HUB_ROOT / "tools" / "ci"))
    import rocrate_check

    validator = shlex.split(args.validator)
    if not shutil.which(validator[0]):
        raise SystemExit("{} not found: pip install -r tools/ci/requirements-rocrate.txt".format(validator[0]))
    gates = {"ro-crate-1.2": "required", "process-run-crate-0.5": "required"}
    failures = sum(rocrate_check.validate(Path(p).parent, gates, validator) for p in written)
    if failures:
        print("❌ {} gating validator issue(s)".format(failures), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
