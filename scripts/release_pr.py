#!/usr/bin/env python3
"""release_pr.py — the release pull request into the default branch, squash-merged without conflicts.

Run from a tool repository checkout (or pass --repo), once the Release Bundle run of the tag is green:

    python3 ../atrium-project/scripts/release_pr.py v2.0.2-beta
    python3 ../atrium-project/scripts/release_pr.py v2.0.2-beta --verify     # after the squash-merge

The hub has no version tags; its release is `test` as it stands:

    python3 scripts/release_pr.py origin/test --branch release/2026-12-04

WHY THIS EXISTS (atrium-project#40, decided 2026-12-03). Every pull request is squash-merged, into `test`
and into the default branch alike. A squash gives the default branch a commit `test` never has, so a pull
request from `test` into the default branch would be computed from their last common ancestor and conflict
on every line two releases touched. This script does not open the pull request from `test`. It cuts
`release/<ref>` from the default branch with one commit whose tree IS the release's tree (`git commit-tree`;
the working tree is not touched). The pull request's diff is then exactly what the release changes against
the default branch, and its squash never conflicts, however `test` and the default branch have diverged.

A CHANGE MADE ON THE DEFAULT BRANCH ONLY (decided 2026-12-07). An admin may push to the default branch
directly, e.g. a web edit of the README. The release's tree replaces the default branch's, so such a change
is undone by the next release unless `test` has it too. The script refuses a release that would undo one: a
file whose version on the default branch differs from the release's and never was on the release's history.
Make the change on `test` too and release a tag that holds it, or pass `--allow-revert` to release without
it; the pull request then lists what it undoes. `tag_release.py` makes the same check before the tag.

It refuses a tag that is not on the remote, and a branch name that already exists there. When the default
branch already holds the release's tree, it pushes nothing and says so. Otherwise it pushes that one branch
and, with the `gh` CLI, opens the pull request into the default branch; without `gh` it prints the URL to
open it. `--verify` checks, after the merge, that the default branch's tree is the release's.

Exit status: 0 done (or, with --dry-run, would be; with --verify, the trees match); 1 refused or, with
--verify, the trees differ; 2 usage error. stdlib only. Tested by tests/test_release_pr.py.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional

TAG_RE = re.compile(r"^v\d+\.\d+\.\d+(-[0-9A-Za-z]+(\.[0-9A-Za-z]+)*)?$")


class Refusal(Exception):
    """A reason not to open the pull request; the message says what to do instead."""


def git(repo: Path, *args: str, check: bool = True) -> str:
    proc = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if check and proc.returncode != 0:
        raise Refusal(f"git {' '.join(args)} failed: {proc.stderr.strip() or proc.stdout.strip()}")
    return proc.stdout.strip()


def repo_slug(url: str) -> Optional[str]:
    """`owner/name` of a GitHub remote URL (https or ssh), or None."""
    match = re.search(r"github\.com[:/]+([^/]+)/([^/]+?)(?:\.git)?/?$", url)
    return f"{match.group(1)}/{match.group(2)}" if match else None


def default_branch(repo: Path, remote: str) -> str:
    """The remote's default branch, as its HEAD names it (`main`, `master`, `vit`)."""
    out = git(repo, "ls-remote", "--symref", remote, "HEAD")
    match = re.search(r"^ref: refs/heads/(\S+)\s+HEAD$", out, re.MULTILINE)
    if not match:
        raise Refusal(f"{remote} names no default branch (HEAD); pass --default")
    return match.group(1)


def release_commit(repo: Path, ref: str, remote: str) -> str:
    """The commit of the release: a tag that is on the remote, or any other ref (`origin/test`)."""
    if TAG_RE.match(ref):
        if not git(repo, "ls-remote", "--tags", remote, f"refs/tags/{ref}"):
            raise Refusal(f"the tag {ref} is not on {remote}: tag the release first (scripts/tag_release.py)")
        git(repo, "fetch", "--quiet", remote, f"refs/tags/{ref}:refs/tags/{ref}")
        return git(repo, "rev-parse", f"refs/tags/{ref}^{{commit}}")
    commit = git(repo, "rev-parse", "-q", "--verify", f"{ref}^{{commit}}", check=False)
    if not commit:
        raise Refusal(f"{ref!r} is neither a release tag (vX.Y.Z[-suffix]) nor a ref of this checkout")
    return commit


def release_tree(repo: Path, ref: str, remote: str) -> str:
    """The tree of the release (see `release_commit`)."""
    return git(repo, "rev-parse", f"{release_commit(repo, ref, remote)}^{{tree}}")


def _blobs(repo: Path, commit: str) -> Dict[str, str]:
    """{path: blob id} of every file in `commit`'s tree."""
    blobs = {}
    for entry in git(repo, "ls-tree", "-r", "-z", commit).split("\0"):
        meta, _, path = entry.partition("\t")
        fields = meta.split()
        if len(fields) == 3 and fields[1] == "blob":
            blobs[path] = fields[2]
    return blobs


def default_only_changes(repo: Path, base: str, release: str) -> List[str]:
    """The files whose version on `base` (the default branch) the release would undo.

    A file counts when `base` holds it in a version that differs from the release's and that no commit in
    the release's history ever had: a change made on the default branch only, such as an admin's web edit,
    or on `test` after the release's commit. An older version of `test`'s, or a file the release adds, does
    not count. The history is read in one `git log`, with each merge's own changes (`-m`), so it needs the
    full history: a shallow clone is refused.
    """
    if git(repo, "rev-parse", "--is-shallow-repository") == "true":
        raise Refusal("this clone is shallow, so the release's history cannot be read: `git fetch --unshallow` first")
    on_base, on_release = _blobs(repo, base), _blobs(repo, release)
    seen = set()
    tokens = git(repo, "log", "--format=", "--raw", "-m", "--root", "--no-abbrev", "--no-renames", "-z", release)
    tokens = [token.lstrip("\n") for token in tokens.split("\0")]
    index = 0
    while index < len(tokens) - 1:  # ":<old mode> <new mode> <old blob> <new blob> <status>", then the path
        fields = tokens[index].split()
        if tokens[index].startswith(":") and len(fields) >= 4:
            seen.add((tokens[index + 1], fields[3]))
            index += 2
        else:
            index += 1
    return sorted(path for path, blob in on_base.items() if on_release.get(path) != blob and (path, blob) not in seen)


def reverted_message(paths: List[str], base: str, ref: str) -> str:
    """What the default-only changes are, and the two ways on."""
    listed = "\n".join(f"  {path}" for path in paths)
    return (
        f"the release would undo changes on {base} that {ref} does not hold (made on {base} only, "
        f"or on test after {ref}):\n{listed}\n"
        f"make each on test too (a pull request, or a maintainer's direct push) and release a tag that holds it, "
        f"or pass --allow-revert to release without them"
    )


def branch_name(ref: str, explicit: Optional[str]) -> str:
    if explicit:
        return explicit
    if TAG_RE.match(ref):
        return f"release/{ref}"
    raise Refusal(f"{ref} is not a tag: name the release branch with --branch (e.g. release/2026-12-04)")


def verify(repo: Path, ref: str, remote: str, base: str) -> int:
    """0 when the default branch holds the release's tree, else 1 with the differing paths."""
    git(repo, "fetch", "--quiet", remote, base)
    tree = release_tree(repo, ref, remote)
    base_tree = git(repo, "rev-parse", f"{remote}/{base}^{{tree}}")
    if base_tree == tree:
        print(f"release_pr: {remote}/{base} holds the tree of {ref} ({tree[:12]})")
        return 0
    changed = git(repo, "diff", "--name-only", base_tree, tree)
    print(
        f"release_pr: {remote}/{base} ({base_tree[:12]}) does not hold the tree of {ref} ({tree[:12]}); "
        f"they differ in:\n{changed}",
        file=sys.stderr,
    )
    return 1


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("ref", help="the release tag (v2.0.2-beta), or a ref such as origin/test for the hub")
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="the repository (default: here)")
    parser.add_argument("--remote", default="origin")
    parser.add_argument("--default", help="the default branch (default: the remote's HEAD)")
    parser.add_argument("--branch", help="the release branch (default: release/<tag>; needed for a ref)")
    parser.add_argument("--dry-run", action="store_true", help="check everything, push nothing")
    parser.add_argument("--verify", action="store_true", help="after the merge: does the default branch hold it?")
    parser.add_argument(
        "--allow-revert",
        action="store_true",
        help="release even when it undoes changes made on the default branch only (they are listed in the PR)",
    )
    parser.add_argument("--gh", default=shutil.which("gh"), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    repo = Path(git(args.repo, "rev-parse", "--show-toplevel", check=False) or args.repo)
    try:
        base = args.default or default_branch(repo, args.remote)
        if args.verify:
            return verify(repo, args.ref, args.remote, base)
        git(repo, "fetch", "--quiet", args.remote, base)
        release = release_commit(repo, args.ref, args.remote)
        tree = git(repo, "rev-parse", f"{release}^{{tree}}")
        parent = git(repo, "rev-parse", f"{args.remote}/{base}")
        if git(repo, "rev-parse", f"{parent}^{{tree}}") == tree:
            print(f"release_pr: {args.remote}/{base} already holds the tree of {args.ref}; nothing to release")
            return 0
        branch = branch_name(args.ref, args.branch)
        if git(repo, "ls-remote", "--heads", args.remote, f"refs/heads/{branch}"):
            raise Refusal(f"the branch {branch} already exists on {args.remote}: merge or delete it, or pass --branch")
        reverted = default_only_changes(repo, parent, release)
        if reverted and not args.allow_revert:
            raise Refusal(reverted_message(reverted, base, args.ref))
    except Refusal as exc:
        print(f"release_pr: refused: {exc}", file=sys.stderr)
        return 1

    changed = git(repo, "diff", "--shortstat", parent, tree)
    if reverted:
        print(f"release_pr: --allow-revert: the release undoes these changes made on {base} only:", file=sys.stderr)
        print("\n".join(f"  {path}" for path in reverted), file=sys.stderr)
    if args.dry_run:
        print(f"release_pr: would push {branch} ({base} {parent[:12]} + the tree of {args.ref}: {changed})")
        return 0

    title = f"Release {args.ref}"
    commit = git(repo, "commit-tree", tree, "-p", parent, "-m", title)
    try:
        git(repo, "push", args.remote, f"{commit}:refs/heads/{branch}")
    except Refusal as exc:
        print(f"release_pr: the push failed: {exc}", file=sys.stderr)
        return 1
    print(f"release_pr: pushed {branch} ({commit[:12]}: {base} + the tree of {args.ref}; {changed})")

    slug = repo_slug(git(repo, "remote", "get-url", args.remote, check=False))
    body = (
        f"The tree of `{args.ref}` on top of `{base}`, made by `scripts/release_pr.py` (atrium-project#40). "
        f"Squash-merge it; afterwards `release_pr.py {args.ref} --verify` checks that `{base}` holds the release."
    )
    if reverted:
        body += (
            f"\n\nIt undoes these changes made on `{base}` only (`--allow-revert`); make them on `test` for the "
            f"next release:\n" + "\n".join(f"- `{path}`" for path in reverted)
        )
    if args.gh and slug:
        proc = subprocess.run(
            [
                args.gh,
                "pr",
                "create",
                "--repo",
                slug,
                "--base",
                base,
                "--head",
                branch,
                "--title",
                title,
                "--body",
                body,
            ],
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0:
            print(f"release_pr: pull request: {proc.stdout.strip()}")
            return 0
        print(f"release_pr: gh could not open the pull request: {proc.stderr.strip()}", file=sys.stderr)
    if slug:
        print(f"release_pr: open it at https://github.com/{slug}/compare/{base}...{branch}?expand=1 (squash-merge)")
    else:
        print(f"release_pr: open a pull request from {branch} into {base} and squash-merge it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
