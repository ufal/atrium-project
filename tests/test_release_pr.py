"""Tests for scripts/release_pr.py — the release pull request that a squash-merge never conflicts with (#40).

Each case builds a throwaway repository with a bare `origin` whose default branch is `main`, a `test`
branch and release tags, then runs the script against it. A squash-merge is simulated on the remote as
GitHub makes one: a commit with the pull request's tree, whose only parent is the default branch.

Run: pytest tests/test_release_pr.py
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

_HUB_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_HUB_ROOT / "scripts"))

import release_pr as rp  # noqa: E402

pytestmark = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")

_ENV = {
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.org",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.org",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}


def _git(cwd: Path, *args: str) -> str:
    env = {**os.environ, **_ENV}
    return subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True, text=True).stdout.strip()


def _commit(repo: Path, text: str, message: str) -> None:
    (repo / "notes.txt").write_text(text, encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", message)


def _release(repo: Path, tag: str, text: str) -> None:
    """A change on `test`, pushed and tagged."""
    _commit(repo, text, tag)
    _git(repo, "push", "-q", "origin", "test")
    _git(repo, "tag", "-a", tag, "-m", tag)
    _git(repo, "push", "-q", "origin", f"refs/tags/{tag}")


def _squash(origin: Path, branch: str) -> None:
    """GitHub's squash-merge of `branch` into `main`: its tree, with `main` as the only parent."""
    tree = _git(origin, "rev-parse", f"refs/heads/{branch}^{{tree}}")
    main = _git(origin, "rev-parse", "refs/heads/main")
    squashed = _git(origin, "commit-tree", tree, "-p", main, "-m", f"Squash {branch}")
    _git(origin, "update-ref", "refs/heads/main", squashed)
    _git(origin, "update-ref", "-d", f"refs/heads/{branch}")


@pytest.fixture
def tool(tmp_path, monkeypatch):
    for key, value in _ENV.items():
        monkeypatch.setenv(key, value)
    origin = tmp_path / "origin.git"
    _git(tmp_path, "init", "--bare", "-q", "-b", "main", str(origin))
    repo = tmp_path / "tool"
    _git(tmp_path, "clone", "-q", str(origin), str(repo))
    _git(repo, "checkout", "-q", "-b", "main")
    _commit(repo, "line one\n", "start")
    _git(repo, "push", "-q", "origin", "main")
    _git(repo, "checkout", "-q", "-b", "test")
    _git(repo, "push", "-q", "origin", "test")
    return repo, origin


def _run(repo: Path, *argv: str) -> int:
    return rp.main([*argv, "--repo", str(repo), "--gh", ""])


def _heads(origin: Path) -> list[str]:
    return sorted(line.split()[1] for line in _git(origin, "show-ref", "--heads").splitlines())


def test_the_release_branch_holds_the_tags_tree_on_the_default_branch(tool, capsys):
    repo, origin = tool
    _release(repo, "v1.0.0-beta", "line one\nline two\n")
    assert _run(repo, "v1.0.0-beta") == 0
    assert _heads(origin) == ["refs/heads/main", "refs/heads/release/v1.0.0-beta", "refs/heads/test"]
    branch = "refs/heads/release/v1.0.0-beta"
    assert _git(origin, "rev-parse", f"{branch}^{{tree}}") == _git(origin, "rev-parse", "v1.0.0-beta^{tree}")
    assert _git(origin, "rev-parse", f"{branch}^") == _git(origin, "rev-parse", "refs/heads/main")
    assert "compare/" not in capsys.readouterr().out, "a local remote has no GitHub URL to print"


def test_two_releases_squash_without_a_conflict_where_test_into_main_would_conflict(tool):
    """The reason for the script: after one squash, `test` and `main` share no history past the start,
    and both changed the same line, so a merge of `test` into `main` conflicts; the release branch does not."""
    repo, origin = tool
    _release(repo, "v1.0.0-beta", "line one, first release\n")
    assert _run(repo, "v1.0.0-beta") == 0
    _squash(origin, "release/v1.0.0-beta")
    _release(repo, "v1.1.0-beta", "line one, second release\n")

    _git(repo, "fetch", "-q", "origin")
    merged = subprocess.run(
        ["git", "merge-tree", "--write-tree", "origin/main", "origin/test"],
        cwd=repo,
        capture_output=True,
        text=True,
    )
    assert merged.returncode == 1, "a pull request from test into main would conflict"

    assert _run(repo, "v1.1.0-beta") == 0
    _squash(origin, "release/v1.1.0-beta")
    assert _run(repo, "v1.1.0-beta", "--verify") == 0
    assert _git(origin, "rev-parse", "refs/heads/main^{tree}") == _git(origin, "rev-parse", "v1.1.0-beta^{tree}")


def test_verify_fails_before_the_merge(tool, capsys):
    repo, _ = tool
    _release(repo, "v1.0.0-beta", "line one\nline two\n")
    assert _run(repo, "v1.0.0-beta", "--verify") == 1
    assert "notes.txt" in capsys.readouterr().err


def test_a_tag_not_on_the_remote_is_refused(tool, capsys):
    repo, origin = tool
    _commit(repo, "unreleased\n", "unreleased")
    _git(repo, "tag", "-a", "v9.0.0-beta", "-m", "v9.0.0-beta")  # local only
    assert _run(repo, "v9.0.0-beta") == 1
    assert "is not on origin" in capsys.readouterr().err
    assert _heads(origin) == ["refs/heads/main", "refs/heads/test"]


def test_an_existing_release_branch_is_refused(tool, capsys):
    repo, _ = tool
    _release(repo, "v1.0.0-beta", "line one\nline two\n")
    assert _run(repo, "v1.0.0-beta") == 0
    assert _run(repo, "v1.0.0-beta") == 1
    assert "already exists" in capsys.readouterr().err


def test_nothing_is_pushed_when_the_default_branch_already_holds_the_release(tool, capsys):
    repo, origin = tool
    _release(repo, "v1.0.0-beta", "line one\nline two\n")
    assert _run(repo, "v1.0.0-beta") == 0
    _squash(origin, "release/v1.0.0-beta")
    assert _run(repo, "v1.0.0-beta") == 0
    assert "nothing to release" in capsys.readouterr().out
    assert _heads(origin) == ["refs/heads/main", "refs/heads/test"]


def test_a_dry_run_pushes_nothing(tool, capsys):
    repo, origin = tool
    _release(repo, "v1.0.0-beta", "line one\nline two\n")
    assert _run(repo, "v1.0.0-beta", "--dry-run") == 0
    assert "would push release/v1.0.0-beta" in capsys.readouterr().out
    assert _heads(origin) == ["refs/heads/main", "refs/heads/test"]


def test_the_hub_releases_test_under_a_named_branch(tool):
    repo, origin = tool
    _commit(repo, "hub change\n", "hub change")
    _git(repo, "push", "-q", "origin", "test")
    _git(repo, "fetch", "-q", "origin")
    assert _run(repo, "origin/test") == 1, "a ref that is not a tag needs --branch"
    assert _run(repo, "origin/test", "--branch", "release/2026-12-04") == 0
    tree = _git(origin, "rev-parse", "refs/heads/release/2026-12-04^{tree}")
    assert tree == _git(origin, "rev-parse", "refs/heads/test^{tree}")


def test_the_working_tree_is_not_touched(tool):
    repo, _ = tool
    _release(repo, "v1.0.0-beta", "line one\nline two\n")
    (repo / "scratch.txt").write_text("a file of my own\n", encoding="utf-8")
    head = _git(repo, "rev-parse", "HEAD")
    assert _run(repo, "v1.0.0-beta") == 0
    assert _git(repo, "rev-parse", "HEAD") == head
    assert (repo / "scratch.txt").read_text(encoding="utf-8") == "a file of my own\n"


def _web_edit(origin: Path, name: str, text: str) -> None:
    """A change made on the default branch only, as an admin's web edit makes one."""
    web = origin.parent / f"web-{len(list(origin.parent.glob('web-*')))}"
    _git(origin.parent, "clone", "-q", "-b", "main", str(origin), str(web))
    (web / name).write_text(text, encoding="utf-8")
    _git(web, "add", ".")
    _git(web, "commit", "-q", "-m", f"Update {name}")
    _git(web, "push", "-q", "origin", "main")


def test_a_release_that_undoes_a_change_made_on_the_default_branch_only_is_refused(tool, capsys):
    # An admin fixes the default branch directly (decided 2026-12-07); the release's tree would undo it.
    repo, origin = tool
    _release(repo, "v1.0.0-beta", "line one, first release\n")
    assert _run(repo, "v1.0.0-beta") == 0
    _squash(origin, "release/v1.0.0-beta")
    _web_edit(origin, "notes.txt", "line one, fixed on main\n")
    _web_edit(origin, "README.md", "added on main\n")
    _release(repo, "v1.1.0-beta", "line one, second release\n")

    assert _run(repo, "v1.1.0-beta", "--dry-run") == 1
    assert _run(repo, "v1.1.0-beta") == 1
    err = capsys.readouterr().err
    assert "  README.md\n  notes.txt\n" in err and "--allow-revert" in err
    assert _heads(origin) == ["refs/heads/main", "refs/heads/test"]


def test_allow_revert_releases_without_the_change_and_lists_it(tool, capsys):
    repo, origin = tool
    _web_edit(origin, "README.md", "added on main\n")
    _release(repo, "v1.0.0-beta", "line one\nline two\n")
    assert _run(repo, "v1.0.0-beta", "--allow-revert") == 0
    assert "--allow-revert: the release undoes" in capsys.readouterr().err
    branch = "refs/heads/release/v1.0.0-beta"
    assert _git(origin, "rev-parse", f"{branch}^{{tree}}") == _git(origin, "rev-parse", "v1.0.0-beta^{tree}")


def test_a_change_made_on_test_too_is_released(tool):
    # The same fix on `test`, even changed again there afterwards, is in the release's history.
    repo, origin = tool
    _web_edit(origin, "README.md", "fixed\n")
    (repo / "README.md").write_text("fixed\n", encoding="utf-8")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-q", "-m", "the README fix of main")
    (repo / "README.md").write_text("fixed, and more\n", encoding="utf-8")
    _git(repo, "commit", "-q", "-am", "more")
    _release(repo, "v1.0.0-beta", "line one\nline two\n")
    assert _run(repo, "v1.0.0-beta") == 0


def test_a_shallow_clone_is_refused(tool, capsys):
    repo, origin = tool
    _release(repo, "v1.0.0-beta", "line one\nline two\n")
    shallow = origin.parent / "shallow"
    _git(origin.parent, "clone", "-q", "--depth", "1", "-b", "main", f"file://{origin}", str(shallow))
    assert _run(shallow, "v1.0.0-beta") == 1
    assert "shallow" in capsys.readouterr().err
