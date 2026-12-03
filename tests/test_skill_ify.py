"""Tests for tools/skill_ify.py's `apply`: the materialized tree holds what `derive` decided (#77 C)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

_HUB_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_HUB_ROOT / "tools"))

import skill_ify  # noqa: E402


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def _commit(repo: Path, files: dict, message: str) -> None:
    for path, text in files.items():
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-q", "-m", message)


@pytest.fixture
def repo(tmp_path):
    """A repository whose `test` branch is the tool and whose `agent-skill` branch adds the skill."""
    root = tmp_path / "tool"
    root.mkdir()
    _git(root, "init", "-q", "-b", "test")
    (root / "run.sh").write_text("#!/bin/sh\n", encoding="utf-8")
    (root / "run.sh").chmod(0o755)
    _commit(root, {"README.md": "test readme\n", "service/api.py": "app = None\n", "tests/test_x.py": "\n"}, "tool")
    _git(root, "checkout", "-q", "-b", "agent-skill")
    _commit(
        root,
        {
            "README.md": "skill readme\n",
            "SKILL.md": "---\nname: tool\n---\n",
            "small_data_samples/a.txt": "skill only\n",
            "extra.txt": "orphan\n",
        },
        "skill",
    )
    return root


def test_apply_writes_the_overlay_and_leaves_orphans_out(repo, tmp_path):
    into = tmp_path / "out"
    assert skill_ify.cmd_apply(repo, "test", "agent-skill", into) == 0
    assert (into / "small_data_samples" / "a.txt").read_text(encoding="utf-8") == "skill only\n"
    assert not (into / "extra.txt").exists()
    assert (into / "README.md").read_text(encoding="utf-8") == "skill readme\n"
    assert (into / "SKILL.md").is_file() and (into / "service" / "api.py").is_file()
    assert not (into / "tests").exists()


def test_apply_keeps_the_executable_bit(repo, tmp_path):
    into = tmp_path / "out"
    assert skill_ify.cmd_apply(repo, "test", "agent-skill", into) == 0
    assert (into / "run.sh").stat().st_mode & 0o111
    assert not (into / "service" / "api.py").stat().st_mode & 0o111


def test_a_file_keeps_its_own_mode_whatever_shares_its_content(repo, tmp_path):
    """`test` held an executable empty `tests/__init__.py`, and every empty file (`data/.gitkeep`) came out
    executable: the mode was looked up by blob, which files with the same content share (2026-12-03)."""
    _git(repo, "checkout", "-q", "test")
    (repo / "tests" / "__init__.py").write_text("", encoding="utf-8")
    (repo / "tests" / "__init__.py").chmod(0o755)
    _commit(repo, {"data/.gitkeep": ""}, "empty files")
    into = tmp_path / "out"
    assert skill_ify.cmd_apply(repo, "test", "agent-skill", into) == 0
    assert (into / "data" / ".gitkeep").is_file()
    assert not (into / "data" / ".gitkeep").stat().st_mode & 0o111
    assert (into / "run.sh").stat().st_mode & 0o111


def test_data_the_image_ships_stays_on_the_skill_branch(repo, tmp_path):
    """keyword-extract's vocabulary: `data_samples/` is excluded and the runtime files re-included."""
    _git(repo, "checkout", "-q", "test")
    _commit(
        repo,
        {
            ".dockerignore": "# samples\ndata_samples/\n!data_samples/vocab/union_nested.json\n",
            "data_samples/vocab/union_nested.json": "{}\n",
            "data_samples/review/sheet.csv": "a\n",
        },
        "vocabulary",
    )
    derived = skill_ify.derive(repo, "test", "agent-skill")
    assert "data_samples/vocab/union_nested.json" in derived
    assert "data_samples/review/sheet.csv" not in derived


def test_data_the_image_leaves_out_is_trimmed(repo, tmp_path):
    """The translator's sample outputs: the image excludes them, so the skill branch does too."""
    _git(repo, "checkout", "-q", "test")
    _commit(
        repo,
        {
            ".dockerignore": "data_samples/in-place_translated_files/\n**/*.log\n",
            "data_samples/vocabulary.csv": "cs,en\n",
            "data_samples/in-place_translated_files/a.xml": "<a/>\n",
            "data_samples/run.log": "x\n",
        },
        "outputs",
    )
    derived = skill_ify.derive(repo, "test", "agent-skill")
    assert "data_samples/vocabulary.csv" in derived
    assert "data_samples/in-place_translated_files/a.xml" not in derived
    assert "data_samples/run.log" not in derived


def test_no_dockerignore_keeps_the_old_trim():
    assert skill_ify.is_trimmed("data_samples/x.csv")
    assert skill_ify.is_trimmed("data_samples/x.csv", skill_ify.dockerignore_rules("data_samples/\n"))
    assert not skill_ify.is_trimmed("data_samples/x.csv", skill_ify.dockerignore_rules(""))


def test_trimmed_file_names_match_at_any_depth():
    """`setup/requirements-test.txt` (page-classification, ocr-postprocess) is development material too."""
    assert skill_ify.is_trimmed("setup/requirements-test.txt")
    assert skill_ify.is_trimmed("requirements-test.txt")
    assert skill_ify.is_trimmed("decisions/page_routes.v2.json")
    assert not skill_ify.is_trimmed("setup/requirements.txt")


def test_a_frontend_the_default_branch_carries_is_ported(repo):
    _git(repo, "checkout", "-q", "test")
    _commit(repo, {"service/frontend/script.js": "test version\n"}, "frontend on test")
    _git(repo, "checkout", "-q", "agent-skill")
    _commit(repo, {"service/frontend/script.js": "old skill version\n"}, "frontend on skill")
    derived = skill_ify.derive(repo, "test", "agent-skill")
    blob = subprocess.run(
        ["git", "-C", str(repo), "cat-file", "blob", derived["service/frontend/script.js"]],
        capture_output=True,
        check=True,
    ).stdout
    assert blob == b"test version\n"


def test_a_skill_authored_frontend_stays_where_the_default_branch_has_none(repo):
    _commit(repo, {"service/frontend/index.html": "<p>skill</p>\n"}, "skill frontend")
    assert "service/frontend/index.html" in skill_ify.derive(repo, "test", "agent-skill")


def test_a_skill_only_file_outside_the_overlay_is_an_orphan(repo):
    """`extra.txt` is neither overlay nor on the default branch: `plan` lists it for deletion."""
    assert skill_ify.orphans(repo, "test", "agent-skill") == ["extra.txt"]
    assert "extra.txt" not in skill_ify.derive(repo, "test", "agent-skill")
    assert "SKILL.md" in skill_ify.derive(repo, "test", "agent-skill")


def test_the_dockerfile_stages_are_closure_roots(repo):
    _git(repo, "checkout", "-q", "test")
    _commit(
        repo,
        {
            "Dockerfile": (
                'FROM python AS batch\nENTRYPOINT ["python3", "/app/entrypoint.py"]\nCMD ["--help"]\n'
                'FROM python AS api\nENTRYPOINT ["python", "-m", "service.api"]\n'
                'HEALTHCHECK --interval=30s \\\n    CMD ["python", "/app/service/healthcheck.py"]\n'
            ),
            "entrypoint.py": "import engine\n",
            "engine.py": "try:\n    import optional_engine\nexcept ImportError:\n    optional_engine = None\n",
            "optional_engine.py": "\n",
            "research.py": "\n",
            "service/healthcheck.py": "\n",
        },
        "stages",
    )
    files = set(skill_ify.tree(repo, "test"))
    text = subprocess.run(["git", "-C", str(repo), "show", "test:Dockerfile"], capture_output=True).stdout.decode()
    assert skill_ify.dockerfile_roots(text, files) == {"entrypoint.py", "service/api.py", "service/healthcheck.py"}
    derived = skill_ify.derive(repo, "test", "agent-skill")
    assert {"entrypoint.py", "engine.py", "optional_engine.py"} <= set(derived)
    assert "research.py" not in derived


def test_commands_named_only_by_the_default_branch_readme_are_not_carried(repo):
    """page-classification's developer README names the parked `decide_pages.py`; the skill README does not."""
    _git(repo, "checkout", "-q", "test")
    _commit(repo, {"README.md": "Run `decide_pages.py`.\n", "decide_pages.py": "\n"}, "parked tool")
    assert "decide_pages.py" not in skill_ify.derive(repo, "test", "agent-skill")
    _git(repo, "checkout", "-q", "agent-skill")
    _commit(repo, {"README.md": "Run `decide_pages.py`.\n"}, "skill names it")
    assert "decide_pages.py" in skill_ify.derive(repo, "test", "agent-skill")
