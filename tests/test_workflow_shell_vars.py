"""No hub workflow's `run:` body may expand an upper-case variable that nothing sets.

WHY THIS EXISTS. PR #122 dropped docproc's flow profile (ARUP-CAS/aiscr-docs-pipeline#21) and
with it `FLOW_SCHEMA` from `e2e-digital-smoke.yml`, but one service case still passed
`--schema "$FLOW_SCHEMA"`. Under `set -u` the step died on an unbound variable, and only after
the lane had pulled both images and run every case before it; without `set -u` the same line
would have passed an empty `--schema` instead. Neither actionlint nor ShellCheck reports it: both
take an upper-case name for an environment variable the runner may provide (SC2154 skips them).

So this test reads every hub workflow and, per step, every `$NAME` / `${NAME...}` its `run:`
body expands with an upper-case NAME, and requires that something sets it:

  * the workflow's, the job's or the step's `env:`;
  * the body itself (`NAME=`, `export`/`local`/`declare`/`readonly NAME=`, `for NAME in`,
    `read ... NAME`, `mapfile`/`readarray NAME`);
  * an earlier step of the same job, through `NAME=... >> "$GITHUB_ENV"`;
  * the runner (`GITHUB_*`, `RUNNER_*`, `HOME`, `PATH` and the other names in `_RUNNER`).

An expansion with a default or an alternative (`${NAME:-x}`, `${NAME:+x}`, `${NAME-x}`,
`${NAME:=x}`) is guarded and not checked. `${{ ... }}` expressions are GitHub's, not the
shell's; full-line comments and the bodies of quoted here-documents (`<<'PY'`) are never
expanded; none of them is read.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
_WORKFLOW_DIR = REPO_ROOT / ".github" / "workflows"
_WORKFLOWS = sorted([*_WORKFLOW_DIR.glob("*.yml"), *_WORKFLOW_DIR.glob("*.yaml")])

_RUNNER = re.compile(
    r"^(GITHUB_\w+|RUNNER_\w+|ACTIONS_\w+|CI|HOME|PATH|PWD|OLDPWD|USER|UID|EUID|PPID|SHELL|TMPDIR"
    r"|HOSTNAME|LANG|LC_\w+|IFS|RANDOM|LINENO|SECONDS|OPTARG|OPTIND|PIPESTATUS|FUNCNAME|BASH\w*"
    r"|XDG_\w+|DOCKER_\w+|LD_LIBRARY_PATH|PKG_CONFIG_PATH)$"
)
_NAME = r"[A-Z][A-Z0-9_]*"
_EXPANSION = re.compile(rf"\$(?:\{{({_NAME})(:?[-+=?])?|({_NAME}))")
_QUOTED_HEREDOC = re.compile(r"<<-?\s*(['\"])(\w+)\1")
_EXPRESSION = re.compile(r"\$\{\{.*?\}\}", re.S)
_ASSIGNED = (
    re.compile(
        rf"(?:^|[\s;(&|`])(?:export\s+|local\s+|readonly\s+|declare\s+(?:-\w+\s+)*)?({_NAME})(?:\[[^\]]*\])?\+?=",
        re.M,
    ),
    re.compile(rf"\bfor\s+({_NAME})\s+in\b"),
    re.compile(rf"\b(?:mapfile|readarray)\s+(?:-\w+\s+(?:\S+\s+)?)*({_NAME})\b"),
)
_READ = re.compile(r"\bread\s+(?:-\w+\s+)*([A-Za-z_][A-Za-z0-9_ ]*)")
_TO_GITHUB_ENV = re.compile(rf"({_NAME})=[^\n]*>>\s*\"?\$\{{?GITHUB_ENV")


def _shell_of(run: str) -> str:
    """The body as the shell expands it: no `${{ }}` expressions, no full-line comments, no
    quoted here-document bodies."""
    lines, closing = [], None
    for line in _EXPRESSION.sub("", run).splitlines():
        if closing is not None:
            if line.strip() == closing:
                closing = None
            continue
        if line.lstrip().startswith("#"):
            continue
        lines.append(line)
        match = _QUOTED_HEREDOC.search(line)
        if match:
            closing = match.group(2)
    return "\n".join(lines)


def _set_in(body: str) -> set[str]:
    names = {name for pattern in _ASSIGNED for name in pattern.findall(body)}
    names |= {word for words in _READ.findall(body) for word in words.split()}
    return names


def _unguarded(body: str) -> set[str]:
    names = set()
    for braced, operator, bare in _EXPANSION.findall(body):
        if braced and not operator:
            names.add(braced)
        elif bare:
            names.add(bare)
    return names


def _unset_expansions(path: Path) -> list[str]:
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    workflow_env = set(doc.get("env") or {})
    found = []
    for job_name, job in (doc.get("jobs") or {}).items():
        from_earlier_steps: set[str] = set()
        for step in job.get("steps") or []:
            run = step.get("run")
            if not run:
                continue
            body = _shell_of(run)
            known = workflow_env | set(job.get("env") or {}) | set(step.get("env") or {})
            known |= _set_in(body) | from_earlier_steps
            for name in sorted(_unguarded(body) - known):
                if not _RUNNER.match(name):
                    found.append(f"{job_name} / {step.get('name', '(unnamed step)')}: ${name}")
            from_earlier_steps |= set(_TO_GITHUB_ENV.findall(body))
    return found


@pytest.mark.parametrize("path", _WORKFLOWS, ids=lambda p: p.name)
def test_every_variable_a_run_body_expands_is_set(path: Path) -> None:
    unset = _unset_expansions(path)
    assert not unset, (
        f"{path.name}: a `run:` body expands a variable that no env:, assignment or earlier "
        "$GITHUB_ENV line sets (an unbound variable under `set -u`, an empty word without):\n  " + "\n  ".join(unset)
    )


def test_the_check_catches_the_flow_schema_left_behind(tmp_path: Path) -> None:
    """The defect that prompted this file, in miniature: it must fail, and the fix must pass."""
    workflow = {
        "env": {"IMAGE_TAG": "test"},
        "jobs": {
            "lane": {
                "steps": [
                    {"name": "cache", "run": 'echo "MOUNT=--volume=a:b" >> "$GITHUB_ENV"'},
                    {
                        "name": "cases",
                        "run": (
                            "set -euo pipefail\n"
                            "SCHEMA=work/docproc.schema.json\n"
                            'docker run ${MOUNT:+"$MOUNT"} "img:${IMAGE_TAG}"\n'
                            "python - <<'PY'\nprint('$NOT_SHELL')\nPY\n"
                            'python assert.py --schema "$FLOW_SCHEMA" --tag "${{ env.IMAGE_TAG }}"\n'
                        ),
                    },
                ]
            }
        },
    }
    path = tmp_path / "lane.yml"
    path.write_text(yaml.safe_dump(workflow), encoding="utf-8")
    assert _unset_expansions(path) == ["lane / cases: $FLOW_SCHEMA"]

    workflow["jobs"]["lane"]["steps"][1]["run"] = workflow["jobs"]["lane"]["steps"][1]["run"].replace(
        "$FLOW_SCHEMA", "$SCHEMA"
    )
    path.write_text(yaml.safe_dump(workflow), encoding="utf-8")
    assert _unset_expansions(path) == []
