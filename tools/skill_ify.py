#!/usr/bin/env python3
"""
skill_ify.py — derive the trimmed `agent-skill` tree from a default-branch ref
(hub issue #31, strategy §5 branch anatomy / §12.2 branch sync).

§12.2 has been deferring "a scripted skill-ify transform" since the standard was written,
on the grounds that the branches were still churning. The cost of not having it is the
periodic hand-audit that keeps rediscovering the same drift, so this is that transform —
deliberately advisory: it prints or materializes a tree, and never commits or pushes.
The maintainer still lands the result, per §12.2's manual policy.

The skill branch is the default branch, minus development-only material (§5), plus the
skill overlay (SKILL.md, the client, samples, branch README) which lives only on the skill
branch and is carried across untouched.

Subcommands
-----------
    plan    print the add/update/delete delta between the derived tree and the current
            `agent-skill` branch — the review artifact
    apply   materialize the derived tree into a directory, to diff or commit by hand

Exit codes: 0 success (plan: 0 whether or not there is a delta) · 2 usage error.
stdlib-only, like the e2e tools.

Usage
-----
    python3 tools/skill_ify.py plan  --repo ../atrium-translator
    python3 tools/skill_ify.py apply --repo ../atrium-translator --into /tmp/translator-skill
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

# tools/ is this script's own directory when run as `python3 tools/skill_ify.py`; inserted
# explicitly too, so importing this module from elsewhere still finds its neighbour. The
# reachability answer has exactly one implementation, in skill_drift_check.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from shared_manifest import load_manifest  # noqa: E402
from skill_drift_check import closure_from, runtime_closure  # noqa: E402

_MANIFEST_PATH = Path(__file__).resolve().parent.parent / "docs" / "templates" / "shared" / "MANIFEST.json"


def _canonical_dests() -> set:
    """Tool-repo paths of the para-drift canonical files, from the single manifest (#59)."""
    try:
        return {entry["dest"] for entry in load_manifest(_MANIFEST_PATH)}
    except (OSError, ValueError):  # running against a checkout without the manifest
        return set()


# §5 "Removed relative to the default branch" — anything a *running* skill does not need.
TRIM_DIRS = (
    "tests/",
    # §5 names "dev-only frontends" for removal. The LINDAT frontend is the deployment-
    # specific one; service/frontend/ is the skill's own and is overlay-protected above.
    # It survived on three branches only because OVERLAY_DIRS' bare "service/frontend"
    # prefix matched it -- see the note there.
    "service/frontend-lindat/",
    "data_samples/",
    "agent_dev_logs/",
    "tools/",
    "supplementary/",
    "result/",
    "eval/",
    "annotation/",
    "paradata/",
    "data_scripts/",
    # digital-convert's Phase 0 exploration (its README: "Not shipped code"), 5 MB of samples.
    "digital_born/",
    # keyword-extract's two IDF pickles (26 MB): no shipped code reads them, and its
    # .dockerignore keeps them out of the image (removed from the branch on 2026-10-21).
    "ker_data/",
    # The decision models' rule files (atrium-project#83, parked during the pilot): only
    # tools/ and the parked decide_*.py command lines read them, never a service (2026-11-28).
    "decisions/",
)
# Matched by FILE NAME, at any depth: `setup/requirements-test.txt` (page-classification,
# ocr-postprocess) slipped through while this matched whole paths only (2026-11-28).
TRIM_FILES = (
    "ruff.toml",
    "pytest.ini",
    ".pre-commit-config.yaml",
    ".coveragerc",
    "requirements-test.txt",
    "CONTRIBUTING.md",
    "conftest.py",
)
# Root-level test scaffolding that lives outside tests/ (translator's atrium_test_support.py).
TRIM_SUFFIXES = ("_test_support.py",)
TRIM_PREFIXES = ("test_",)
# The skill branch keeps exactly one workflow: its own validation caller (§12.3).
KEEP_WORKFLOW = ".github/workflows/skill-validate.yml"

# Paths authored on the skill branch — never derived from the default branch, always
# carried across as-is even when the default branch has a file of the same name.
# The trailing slash on service/frontend/ is load-bearing. As a bare prefix it also matched
# `service/frontend-lindat/`, so the dev-only LINDAT frontends were treated as protected
# overlay and survived on three branches despite §5 naming "dev-only frontends" for removal.
OVERLAY_DIRS = ("scripts/", "small_data_samples/", "service/frontend/")
OVERLAY_FILES = ("SKILL.md", "README.md", "service/README.md", KEEP_WORKFLOW)
# A frontend the default branch carries is the default branch's: ocr-postprocess, page-
# classification and nlp-enrich serve one from `test`, and treating it as overlay kept their
# fixes (`line`/`categ`, `page.page ?? page.page_index`) off the skill branches. Only a repository
# whose default branch has no `service/frontend/` keeps a skill-authored one (2026-11-28).
TEST_OWNED_OVERLAY_DIRS = ("service/frontend/",)


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if result.returncode != 0:
        return ""
    return result.stdout.decode("utf-8", errors="replace")


def tree(repo: Path, ref: str) -> dict:
    """path -> blob sha at `ref`."""
    entries = {}
    for line in git(repo, "ls-tree", "-r", ref).splitlines():
        meta, _, path = line.partition("\t")
        parts = meta.split()
        if path and len(parts) >= 3:
            entries[path] = parts[2]
    return entries


def modes(repo: Path, ref: str) -> dict:
    """path -> git file mode (`100644`, `100755`, ...) at `ref`."""
    entries = {}
    for line in git(repo, "ls-tree", "-r", ref).splitlines():
        meta, _, path = line.partition("\t")
        parts = meta.split()
        if path and parts:
            entries[path] = parts[0]
    return entries


# Runtime data inside a trimmed directory. §5 trims data_samples/ as development material, but
# three images read files from it at run time: keyword-extract's vocabulary and taxonomy,
# the translator's vocabulary CSV, ocr-postprocess's configured defaults. A file here stays on
# the skill branch when the repository's .dockerignore lets it into the image, so a server
# built or started from the skill branch has what the published image has (2026-10-21).
IMAGE_DATA_DIRS = ("data_samples/",)


def dockerignore_rules(text: str) -> list:
    """`.dockerignore` as [(re-include?, compiled pattern)], in file order."""
    rules = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        include = line.startswith("!")
        pattern = line[1:].strip() if include else line
        pattern = pattern.strip("/")
        if not pattern:
            continue
        tokens = {"**/": "(?:.*/)?", "**": ".*", "*": "[^/]*", "?": "[^/]"}
        regex = "".join(tokens.get(part, re.escape(part)) for part in re.split(r"(\*\*/|\*\*|\*|\?)", pattern))
        rules.append((include, re.compile(rf"{regex}(/.*)?")))
    return rules


def in_image(path: str, rules: list) -> bool:
    """Whether Docker sends `path` to the build: the last matching rule decides (excluding a
    directory excludes what is in it); no rule, included."""
    included = True
    for include, pattern in rules:
        if pattern.fullmatch(path):
            included = include
    return included


def is_overlay(path: str, test_owned: tuple = ()) -> bool:
    """Skill-authored. `test_owned`: the TEST_OWNED_OVERLAY_DIRS the default branch carries."""
    if test_owned and path.startswith(test_owned):
        return False
    return path in OVERLAY_FILES or path.startswith(OVERLAY_DIRS)


def test_owned_dirs(test_paths) -> tuple:
    """The TEST_OWNED_OVERLAY_DIRS that the default branch's tree carries files under."""
    return tuple(d for d in TEST_OWNED_OVERLAY_DIRS if any(p.startswith(d) for p in test_paths))


def is_trimmed(path: str, image_rules: list = None) -> bool:
    """§5's trim. With the repository's `.dockerignore` rules, runtime data the image ships stays."""
    if path.startswith(".github/"):
        return path != KEEP_WORKFLOW
    if image_rules is not None and path.startswith(IMAGE_DATA_DIRS) and in_image(path, image_rules):
        return False
    name = path.rsplit("/", 1)[-1]
    if path.startswith(TRIM_DIRS) or name in TRIM_FILES:
        return True
    return name.endswith(TRIM_SUFFIXES) or name.startswith(TRIM_PREFIXES)


# `ENTRYPOINT`/`CMD`/`HEALTHCHECK` arguments that name a first-party script: `/app/run.py`,
# `/app/api_util/digital_to_json.py`, or a module run with `-m service.api`.
_DOCKER_LINE_RE = re.compile(r"^\s*(?:ENTRYPOINT|CMD|HEALTHCHECK\b.*?\bCMD)\s+(.*)$", re.M)
_DOCKER_TOKEN_RE = re.compile(r"/?[A-Za-z0-9_][A-Za-z0-9_./-]*\.py")


def dockerfile_roots(text: str, files: set) -> set:
    """The repository files a Dockerfile's ENTRYPOINT, CMD and HEALTHCHECK lines run, in every stage.

    The skill branch carries the default branch's Dockerfile, so whatever any of its stages starts
    must be on the branch: page-classification's `entrypoint.py` and digital-convert's
    `api_util/digital_to_json.py` (whose `--engine docling` path imports `digital_docling.py`
    behind a guard) were missing from the import closure of `service/` alone (2026-11-28).
    """
    roots = set()
    for args in _DOCKER_LINE_RE.findall(text):
        for token in _DOCKER_TOKEN_RE.findall(args):
            path = token[len("/app/") :] if token.startswith("/app/") else token.lstrip("/")
            if path in files:
                roots.add(path)
        for module in re.findall(r'"-m"\s*,\s*"([A-Za-z0-9_.]+)"', args):
            for candidate in (module.replace(".", "/") + ".py", module.replace(".", "/") + "/__main__.py"):
                if candidate in files:
                    roots.add(candidate)
    return roots


def derive(repo: Path, test_ref: str, skill_ref: str) -> dict:
    """The tree the skill branch *should* have: trimmed default branch + skill overlay.

    The overlay (OVERLAY_DIRS, OVERLAY_FILES) is carried across untouched. A file only the skill
    branch carries that is NOT overlay is an orphan -- a module the default branch renamed or
    removed (digital-convert's `service/stages.py`, the translator's `amcr-fields.txt`) or an
    export nobody maintains (page-classification's `README.html`) -- and is left out, so `plan`
    lists it for deletion: deleting stays a human decision (§12.2), but it is now one `plan`
    puts in front of that human (2026-11-28). Until then such files were kept silently.
    """
    test_tree = tree(repo, test_ref)
    rules = dockerignore_rules(git(repo, "show", f"{test_ref}:.dockerignore"))
    owned = test_owned_dirs(test_tree)
    derived = {
        path: sha for path, sha in test_tree.items() if not is_trimmed(path, rules) and not is_overlay(path, owned)
    }

    # ALLOWLIST pass (2026-09-16). Everything above is a DENYLIST: it starts from the whole
    # default-branch tree and subtracts TRIM_DIRS/TRIM_FILES, so any file nobody thought to
    # name survives -- which is why `run.py` (46 KB) and `parallel_best.py` (24 KB, imported
    # only by run.py) sat on the page-classification skill branch, and why `plan` reported
    # "0 to delete" for every repo. skill_drift_check.runtime_closure already computed the
    # answer; the two tools sat in the same directory and did not talk.
    #
    # A .py file is kept only if the service, the §6 client, or the branch's own docs
    # reference it, transitively. That last clause is what keeps `run.py`: README.md and
    # service/README.md document `python3 run.py --hf -rev vX.3` in backticks, so it IS
    # reachable and the two tools agree. Delete those doc lines and both agree it should go
    # -- which is the honest order of operations, since dropping a documented file would
    # otherwise turn skill-validate's referenced-path step red.
    # The commands the docs name are read from the SKILL branch's docs (README.md, SKILL.md and
    # service/README.md are overlay): the default branch's developer README names research and
    # parked command lines (page-classification's `decide_pages.py`, #83) that the skill must not
    # carry (2026-11-28). Every stage the Dockerfile starts is a root too, with its guarded imports.
    files = set(test_tree)
    keep = runtime_closure(repo, test_ref, files, universe=files, docs_ref=skill_ref)
    service_roots = {p for p in files if p.startswith("service/") and p.endswith(".py")}
    roots = dockerfile_roots(git(repo, "show", f"{test_ref}:Dockerfile"), files) | service_roots
    keep |= closure_from(repo, test_ref, files, roots)[0]
    # para-drift's canonical files are held for ECOSYSTEM parity, not because this service
    # imports them -- `atrium_vocab.py` is reached only through a try/except ImportError in
    # model_registry.py, so the closure correctly calls it unreachable. Trimming it anyway
    # would set this tool against docs/templates/shared/MANIFEST.json, and
    # skill_drift_check's shared-files block already tolerates a canonical file being absent
    # from a skill branch when the service does not need it. Leave that call to a human.
    canonical = _canonical_dests()
    derived = {
        path: sha
        for path, sha in derived.items()
        if not path.endswith(".py") or path in keep or path in canonical or path.startswith(("service/", "scripts/"))
    }

    for path, sha in tree(repo, skill_ref).items():
        if is_trimmed(path, rules):
            continue
        # Overlay wins outright. A skill-only file outside the overlay is an orphan (see the
        # docstring): it is not carried, so `plan` lists it under "delete".
        if is_overlay(path, owned):
            derived[path] = sha
    return derived


def orphans(repo: Path, test_ref: str, skill_ref: str) -> list:
    """Skill-branch files outside the overlay that the default branch does not carry."""
    test_paths = set(tree(repo, test_ref))
    owned = test_owned_dirs(test_paths)
    return sorted(path for path in tree(repo, skill_ref) if path not in test_paths and not is_overlay(path, owned))


def cmd_plan(repo: Path, test_ref: str, skill_ref: str) -> int:
    derived = derive(repo, test_ref, skill_ref)
    current = tree(repo, skill_ref)
    if not derived or not current:
        print(f"[skill-ify][FAIL] cannot resolve {test_ref} / {skill_ref} in {repo}", file=sys.stderr)
        return 2

    added = sorted(set(derived) - set(current))
    removed = sorted(set(current) - set(derived))
    updated = sorted(p for p in set(derived) & set(current) if derived[p] != current[p])

    print(f"[skill-ify] {repo.name}: {skill_ref} vs trimmed({test_ref}) + overlay")
    orphaned = set(orphans(repo, test_ref, skill_ref))
    for label, paths in (("add", added), ("update", updated), ("delete", removed)):
        for path in paths:
            why = "  (skill-only, not on the default branch)" if label == "delete" and path in orphaned else ""
            print(f"  {label:6} {path}{why}")
    if not (added or updated or removed):
        print("  (no delta — the skill branch already matches the derived tree)")
    print(
        f"\n[skill-ify] {len(added)} to add, {len(updated)} to update, {len(removed)} to delete."
        "\n[skill-ify] Advisory only — review and land by hand (§12.2)."
    )
    return 0


def cmd_apply(repo: Path, test_ref: str, skill_ref: str, into: Path) -> int:
    derived = derive(repo, test_ref, skill_ref)
    if not derived:
        print(f"[skill-ify][FAIL] cannot resolve {test_ref} in {repo}", file=sys.stderr)
        return 2
    if into.exists() and any(into.iterdir()):
        print(f"[skill-ify][FAIL] {into} exists and is not empty", file=sys.stderr)
        return 2

    # Read each file by the blob id `derive` chose, not by path from one ref: a file only the skill
    # branch carries (not in `test_ref`) is kept by `derive`, and reading it as
    # `<test_ref>:<path>` failed, so `apply` used to drop it with a warning.
    # The mode is the path's own on the branch `derive` took it from (the overlay's from the skill branch):
    # a script executable there stays executable. It was looked up by blob, so a file inherited the mode
    # of any file with the same content: digital-convert's empty `data/.gitkeep` came out executable
    # because `test` has an executable empty `tests/__init__.py` (2026-12-03).
    test_modes, skill_modes = (modes(repo, ref) for ref in (test_ref, skill_ref))
    owned = test_owned_dirs(test_modes)
    for path, sha in sorted(derived.items()):
        blob = subprocess.run(["git", "-C", str(repo), "cat-file", "blob", sha], capture_output=True)
        if blob.returncode != 0:
            print(f"[skill-ify][WARN] could not read {path} ({sha})", file=sys.stderr)
            continue
        target = into / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(blob.stdout)
        if (skill_modes if is_overlay(path, owned) else test_modes).get(path) == "100755":
            target.chmod(0o755)

    print(f"[skill-ify] wrote {len(derived)} files to {into}")
    print(f"[skill-ify] diff against the branch with:\n  diff -r {into} <a checkout of {skill_ref}>")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Derive the trimmed agent-skill tree from a default-branch ref (§5/§12.2).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("command", choices=("plan", "apply"))
    parser.add_argument("--repo", type=Path, required=True, help="path to the tool repo clone")
    parser.add_argument("--test-ref", default="origin/test", help="default-branch ref (default: origin/test)")
    parser.add_argument("--skill-ref", default="origin/agent-skill", help="skill ref (default: origin/agent-skill)")
    parser.add_argument("--into", type=Path, help="output directory (apply only)")
    args = parser.parse_args()

    repo = args.repo.resolve()
    if not (repo / ".git").exists():
        print(f"[skill-ify][FAIL] {repo} is not a git clone", file=sys.stderr)
        return 2

    if args.command == "plan":
        return cmd_plan(repo, args.test_ref, args.skill_ref)
    if not args.into:
        print("[skill-ify][FAIL] apply requires --into DIR", file=sys.stderr)
        return 2
    return cmd_apply(repo, args.test_ref, args.skill_ref, args.into.resolve())


if __name__ == "__main__":
    sys.exit(main())
