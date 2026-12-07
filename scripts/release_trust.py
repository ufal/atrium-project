#!/usr/bin/env python3
"""release_trust.py — immutable releases, protected refs and repository settings in the seven ATRIUM repositories.

atrium-project#40 (A′, E) and #72 E.1: AMČR builds its production images from release tags it
has reviewed, so *"production release tags cannot be silently retargeted"*; and the working agreement
of 2026-11-11 asks for one reviewed, squash-merged pull request per issue and no direct push to the
main branches. Both are repository settings, not code. This script applies them through the GitHub
CLI (`gh`, authenticated as a repository admin) so that they are the same in every repository and
can be read back as evidence:

    status        read-only: immutable releases, merge settings and rulesets (rules, bypass), per repository
    checks        read-only: the check-run names of a merged pull request, to choose required checks
    rules         read-only: the rules GitHub enforces on one branch, and the rulesets they come from
    immutable     turn immutable releases on (the six tool repositories)
    tag-rules     two tag rulesets: release tags can never be moved or deleted, by anyone (tool
                  repos `v*`; hub `doc-schema-v*`); and only maintainers create, move or delete
                  them (tool repos `v*`; hub `v1` and `doc-schema-v*`)
    branch-rules  five branch rulesets: nobody deletes or force-pushes the default branch or `test`;
                  the required checks pass on the default branch, for everyone but the admins, and
                  on `test`, for everyone but the maintainers; a change to `test` is a reviewed,
                  squash-merged pull request or a maintainer's direct push; a change to the default
                  branch is the release pull request (`scripts/release_pr.py`), squash-merged too,
                  or an admin's direct push
    settings      the merge buttons that match the rulesets: squash on, merge commits and rebase off,
                  the pull request's title and description as the commit message, merged branches deleted
    about         the repository's description, homepage and topics (the "About" box)

Every changing command takes `--dry-run` (print each API call and its body, change nothing) and
`--repo NAME` (repeatable; default: all seven — the hub and the six tool repositories — or the six
tool repositories for `immutable`).
Re-running is safe: a ruleset is found by its name and updated in place.

"Maintainers" are the repository roles Maintain and Admin. A ruleset's bypass list can name roles,
teams, apps or deploy keys, but no single user, and the maintainer who pushes and tags the releases
holds Maintain, not Admin, in four of the seven repositories. On `test` they bypass `always` (decided
2026-12-07): a maintainer pushes to it directly, or merges a pull request without the approval or the
checks, and GitHub logs each as a bypass. On the default branch the two roles part (decided 2026-12-07,
after stranak's reply on #40): an admin bypasses `always`, so a quick fix such as a web edit of the README
is a direct push, logged as a bypass; a maintainer with Maintain bypasses the release pull request's
approval in `pull_request` mode only (decided 2026-11-30) and its required checks not at all, so never
pushes to it directly nor merges into it on red checks. A fix pushed to the default branch alone would be
undone by the next release pull request, whose tree is the tag's: `release_pr.py` and `tag_release.py`
refuse until the fix is on `test` too. The history ruleset has no bypass: an admin who has to break a
rule without a bypass disables its ruleset first, which the organisation's audit log records. Tag
rulesets cannot use the `pull_request` mode, so the maintainers' tag bypass stays `always`. The hub's
`v1` moves with every hub change, so it is in the maintainers-only ruleset, not the fixed one; the tool
repositories call the reusables by commit (`pin_hub_reusables.py`), so a move does not reach them. An
immutable release cannot be changed by anyone; softprops/action-gh-release v3 in the six `release.yml`
already attaches the assets while the release is a draft, which is what an immutable release requires
(`tools/ci/workflow_lint.py` keeps it that way).

The order, what to verify, and how to roll back are in docs/release_trust.md.

Examples::

    python3 scripts/release_trust.py status
    python3 scripts/release_trust.py tag-rules --repo atrium-project --dry-run
    python3 scripts/release_trust.py checks --repo atrium-translator            # the last merged PR into test
    python3 scripts/release_trust.py branch-rules --repo atrium-nlp-enrich --dry-run
    python3 scripts/release_trust.py rules --repo atrium-nlp-enrich --branch test
    python3 scripts/release_trust.py about --dry-run
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from typing import Any, Callable, Dict, List, Optional, Sequence

OWNER = "ufal"
HUB = "atrium-project"
TOOLS = (
    "atrium-page-classification",
    "atrium-ocr-postprocess",
    "atrium-translator",
    "atrium-nlp-enrich",
    "atrium-keyword-extract",
    "atrium-digital-convert",
)
ALL = (HUB, *TOOLS)

#: The built-in repository roles Maintain and Admin as ruleset bypass actors. GitHub's web UI names
#: the role behind each id; check it, and `current_user_can_bypass`, with `status` after the first run.
MAINTAIN_ROLE_ID = 2
ADMIN_ROLE_ID = 5


def role(role_id: int, mode: str) -> Dict[str, Any]:
    """One repository role as a bypass actor in `mode` (`always` or `pull_request`)."""
    return {"actor_id": role_id, "actor_type": "RepositoryRole", "bypass_mode": mode}


def maintainers(mode: str) -> List[Dict[str, Any]]:
    """The Maintain and Admin roles as bypass actors in `mode` (`always` or `pull_request`)."""
    return [role(MAINTAIN_ROLE_ID, mode), role(ADMIN_ROLE_ID, mode)]


#: Tags: a maintainer may create, move or delete them (tag rulesets have no `pull_request` mode).
#: `test`: a maintainer may push directly, or merge a pull request without the approval or the
#: checks, each logged as a bypass (decided 2026-12-07, atrium-project#40).
MAINTAINER_BYPASS = maintainers("always")
#: The default branch's pull-request rule: a maintainer with Maintain may merge the release pull request
#: without the approval but cannot push directly (decided 2026-11-30); an admin may also push directly, a
#: quick fix such as a web edit of the README (decided 2026-12-07). GitHub logs each as a bypass.
RELEASE_PR_BYPASS = [role(MAINTAIN_ROLE_ID, "pull_request"), role(ADMIN_ROLE_ID, "always")]
#: The default branch's required checks: only an admin's direct push skips them (decided 2026-12-07); a
#: pull request into the default branch, the release one included, merges on green checks only.
ADMIN_BYPASS = [role(ADMIN_ROLE_ID, "always")]
#: The bypass list of a rule nobody may break, as in the tag rulesets created by hand in 2026-10.
NO_BYPASS: List[Dict[str, Any]] = []

#: The GitHub App id of GitHub Actions: a required check must be reported by it, so another app or a
#: commit status with the same name cannot satisfy it.
GITHUB_ACTIONS_APP_ID = 15368

#: Rules for a ref nobody may delete or rewrite.
FIXED_REF_RULES = [{"type": "update"}, {"type": "deletion"}, {"type": "non_fast_forward"}]
#: Rules for a ref only the bypass actors may create, move or delete.
MAINTAINER_REF_RULES = [{"type": "creation"}, {"type": "update"}, {"type": "deletion"}, {"type": "non_fast_forward"}]
#: Approvals a pull request needs from someone other than its author before it merges.
REQUIRED_APPROVALS = 1

TAG_RULESET = "ATRIUM release tags (atrium-project#72)"
# Tag rulesets created by hand before this script was run (page-classification and nlp-enrich on
# 2026-10-19, the other four on 2026-10-29). `tag-rules` updates such a ruleset in place, under its
# own name, rather than adding a second one beside it.
TAG_RULESET_ALIASES = ("Protect v* Tags",)
TAGGER_RULESET = "ATRIUM tags only maintainers push (atrium-project#40)"
HISTORY_RULESET = "ATRIUM branch history (atrium-project#40)"
RELEASE_CHECKS_RULESET = "ATRIUM required checks on the default branch (atrium-project#40)"
# The one checks ruleset of both branches before 2026-12-07 (never applied): updated in place, as the
# default branch's, should a repository carry it.
RELEASE_CHECKS_RULESET_ALIASES = ("ATRIUM required checks (atrium-project#40)",)
ISSUE_CHECKS_RULESET = "ATRIUM required checks on test (atrium-project#40)"
TEST_PR_RULESET = "ATRIUM changes to test by pull request (atrium-project#40)"
# The single pull-request ruleset of the 2026-11-06 proposal (never applied): updated in place, as the
# ruleset of `test`, should a repository carry it.
TEST_PR_RULESET_ALIASES = ("ATRIUM changes by pull request (atrium-project#40)",)
RELEASE_PR_RULESET = "ATRIUM release pull request into the default branch (atrium-project#40)"

DEFAULT_BRANCH = "~DEFAULT_BRANCH"
TEST_BRANCH = "refs/heads/test"
BRANCHES = [DEFAULT_BRANCH, TEST_BRANCH]

#: How a pull request may be merged, per branch: squash only, on both (decided 2026-12-03, replacing the
#: merge commit of 2026-11-30 for the release pull request). The two branches then share no history, so
#: the release pull request does not come from `test`: `scripts/release_pr.py` cuts `release/<tag>` from
#: the default branch and gives it the tag's tree in one commit. Its diff is exactly what the release
#: changes, and the squash never conflicts with an earlier release.
TEST_MERGE_METHODS = ["squash"]
RELEASE_MERGE_METHODS = ["squash"]

#: The checks every pull request must pass, by repository. Read from the check runs of each
#: repository's last merged pull request (2026-11-30; `checks` shows them). Only checks that run on
#: every pull request into `test` and the default branch, need no secret, and have no path filter: a
#: required check that does not run blocks the pull request forever. So not the hub's E2E lanes,
#: nlp-enrich's `shellcheck` and `teitok-schema`, keyword-extract's `controlled-live` and
#: `vocab-drift`, the translator's live LINDAT job, nor CodeQL (its bundle download fails when GitHub's
#: release downloads are down). A skipped job counts as passed.
_TOOL_CHECKS = (
    "pre-commit / Lint",
    "workflow-lint / Verify Workflow and Caller Policy",
    "check-drift / Verify Canonical Paradata Integration",
    "build / test",
    "build / docker-build-smoke (api)",
    "api-contract / Verify API meta-contract (strategy §4)",
    "api-contract / Compare the committed OpenAPI spec with the latest release (#32)",
)
REQUIRED_CHECKS: Dict[str, Sequence[str]] = {
    HUB: (
        "pre-commit / Lint",
        "workflow-lint / Verify Workflow and Caller Policy",
        "Test canonical shared modules",
        "Build the aggregate site",
        "Validate the RO-Crates (RO-Crate 1.2, Process Run Crate 0.5)",
    ),
    "atrium-digital-convert": _TOOL_CHECKS,
    "atrium-ocr-postprocess": _TOOL_CHECKS,
    "atrium-page-classification": _TOOL_CHECKS,
    "atrium-nlp-enrich": _TOOL_CHECKS,
    "atrium-keyword-extract": _TOOL_CHECKS,
    # The translator's caller job is named `build-and-push`, and its stub backend job runs on every PR.
    "atrium-translator": tuple(name.replace("build / ", "build-and-push / ") for name in _TOOL_CHECKS)
    + ("/translate against a local stub",),
}

#: The merge settings that match the branch rulesets (`settings`).
MERGE_SETTINGS: Dict[str, Any] = {
    "allow_squash_merge": True,
    "allow_merge_commit": False,
    "allow_rebase_merge": False,
    "delete_branch_on_merge": True,
    "squash_merge_commit_title": "PR_TITLE",
    "squash_merge_commit_message": "PR_BODY",
    "merge_commit_title": "PR_TITLE",
    "merge_commit_message": "PR_BODY",
}

_COMMON_TOPICS = ["atrium", "glam", "archives", "digital-humanities", "czech"]

#: The "About" box of each repository (`about`): what a visitor reads first, so plain words; the
#: details are in each README. GitHub allows 350 characters and 20 topics.
ABOUT: Dict[str, Dict[str, Any]] = {
    HUB: {
        "description": (
            "Shared contracts, schemas, CI workflows and documentation of the ATRIUM tools for archival "
            "documents (ÚFAL, Charles University). The tools themselves live in their own repositories."
        ),
        "homepage": "https://ufal.github.io/atrium-project/",
        "topics": [*_COMMON_TOPICS, "document-processing", "json-schema", "ro-crate", "github-actions"],
    },
    "atrium-digital-convert": {
        "description": (
            "Reads born-digital documents (PDF, DOCX, ODT, RTF, spreadsheets, TXT, CSV, JSON) into a page, "
            "block and line layout (docproc JSON) with a verdict on each page's text. No OCR, no models, "
            "no network."
        ),
        "homepage": "https://ufal.github.io/atrium-digital-convert/",
        "topics": [*_COMMON_TOPICS, "converter", "digital-born", "pdf-processing", "docx", "document-layout"],
    },
    "atrium-ocr-postprocess": {
        "description": (
            "Builds the ATRIUM document record from a layout JSON (docproc) or OCR output and rates every "
            "text line: its language, a quality score and one of five quality categories."
        ),
        "homepage": "https://ufal.github.io/atrium-ocr-postprocess/",
        "topics": [
            *_COMMON_TOPICS,
            "ocr",
            "ocr-postprocessing",
            "text-quality",
            "quality-control",
            "scanned-documents",
        ],
    },
    "atrium-page-classification": {
        "description": (
            "Sorts scanned archival pages (images or PDF pages) into eleven page types, such as printed or "
            "handwritten text, tables and forms, drawings and photographs, with fine-tuned ViT and CNN models."
        ),
        "homepage": "https://ufal.github.io/atrium-page-classification/",
        "topics": [
            *_COMMON_TOPICS,
            "image-classification",
            "historical-documents",
            "vision-transformer",
            "classification-model",
            "evaluation",
            "pdf-document-processor",
            "prediction",
            "training",
            "transformer-models",
        ],
    },
    "atrium-nlp-enrich": {
        "description": (
            "Adds lemmas, part-of-speech tags and named entities to the text lines of archival documents "
            "(an ATRIUM record or a line table), using LINDAT's UDPipe and NameTag, with TEITOK output."
        ),
        "homepage": "https://ufal.github.io/atrium-nlp-enrich/",
        "topics": [
            *_COMMON_TOPICS,
            "nlp",
            "lemmatization",
            "named-entity-recognition",
            "part-of-speech-tagging",
            "udpipe",
            "nametag",
            "teitok",
        ],
    },
    "atrium-keyword-extract": {
        "description": (
            "Suggests keywords for archival documents and their pages: statistical keywords (KeyBERT, YAKE) "
            "and terms of a controlled vocabulary (AMČR, TEATER) chosen by a language model."
        ),
        "homepage": "https://ufal.github.io/atrium-keyword-extract/",
        "topics": [
            *_COMMON_TOPICS,
            "keyword-extraction",
            "vocabulary",
            "controlled-vocabulary",
            "keybert",
            "yake",
            "llm",
        ],
    },
    "atrium-translator": {
        "description": (
            "Translates the free-text fields of XML metadata records (such as AMČR's) into English in place, "
            "keeping the document's structure. The fields to translate come with each request."
        ),
        "homepage": "https://ufal.github.io/atrium-translator/",
        "topics": [*_COMMON_TOPICS, "translation", "machine-translation", "xml", "metadata", "oai-pmh"],
    },
}

Gh = Callable[[List[str], Optional[str]], subprocess.CompletedProcess]


def run_gh(args: List[str], body: Optional[str] = None) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], input=body, capture_output=True, text=True)


def tag_patterns(repo: str) -> List[str]:
    """The tags that must never move: `v*` in a tool repo; the schema freezes in the hub.

    The hub's `v1` is deliberately not here (motyc, #72, 2026-10-20): it is the moving pointer the
    tool repositories' callers follow, not a source release. `doc-schema-v1` is published and cited,
    and has had no protection but convention until this ruleset (atrium-project#84, D12).
    """
    if repo == HUB:
        return ["refs/tags/doc-schema-v*"]
    return ["refs/tags/v*"]


def tagger_patterns(repo: str) -> List[str]:
    """The tags only maintainers push: a tool's release tags; the hub's `v1` and schema freezes.

    A pushed `v*` tag starts a release, and an immutable release cannot be withdrawn.
    """
    if repo == HUB:
        return ["refs/tags/v1", "refs/tags/doc-schema-v*"]
    return ["refs/tags/v*"]


def ruleset(
    name: str, target: str, include: List[str], rules: List[Dict[str, Any]], bypass: List[Dict[str, Any]]
) -> Dict[str, Any]:
    return {
        "name": name,
        "target": target,
        "enforcement": "active",
        "bypass_actors": bypass,
        "conditions": {"ref_name": {"include": include, "exclude": []}},
        "rules": rules,
    }


def tag_ruleset(repo: str) -> Dict[str, Any]:
    """A release tag (or a hub schema freeze) is never moved or deleted, by anyone."""
    return ruleset(TAG_RULESET, "tag", tag_patterns(repo), FIXED_REF_RULES, NO_BYPASS)


def tagger_ruleset(repo: str) -> Dict[str, Any]:
    """Only the maintainers create, move or delete these tags; rules in other rulesets still apply."""
    return ruleset(TAGGER_RULESET, "tag", tagger_patterns(repo), MAINTAINER_REF_RULES, MAINTAINER_BYPASS)


def history_ruleset() -> Dict[str, Any]:
    """Nobody deletes or force-pushes the default branch or `test`: pinned commits stay reachable."""
    return ruleset(HISTORY_RULESET, "branch", BRANCHES, [{"type": "deletion"}, {"type": "non_fast_forward"}], NO_BYPASS)


def required_checks_rule(checks: Sequence[str]) -> Dict[str, Any]:
    """The rule that `checks` pass, each reported by GitHub Actions."""
    return {
        "type": "required_status_checks",
        "parameters": {
            "strict_required_status_checks_policy": False,
            "do_not_enforce_on_create": False,
            "required_status_checks": [
                {"context": context, "integration_id": GITHUB_ACTIONS_APP_ID} for context in checks
            ],
        },
    }


def release_checks_ruleset(checks: Sequence[str]) -> Dict[str, Any]:
    """The required checks pass before anything reaches the default branch, for everyone but the admins.

    An admin's direct push has no checks to wait for (no workflow runs on a branch push), so the admins
    bypass them (decided 2026-12-07). Kept apart from the release pull-request ruleset, whose
    `pull_request` bypass would otherwise let a maintainer with Maintain merge on red checks too.
    """
    return ruleset(RELEASE_CHECKS_RULESET, "branch", [DEFAULT_BRANCH], [required_checks_rule(checks)], ADMIN_BYPASS)


def issue_checks_ruleset(checks: Sequence[str]) -> Dict[str, Any]:
    """The same checks before anything reaches `test`; the maintainers may bypass them.

    The workflows run on pull requests (atrium-project#40, CI triggers), so a maintainer's direct
    push to `test` has no check to wait for and would be refused without the bypass (decided
    2026-12-07). Everyone else's pull request into `test` still needs them green.
    """
    return ruleset(ISSUE_CHECKS_RULESET, "branch", [TEST_BRANCH], [required_checks_rule(checks)], MAINTAINER_BYPASS)


def pull_request_rule(merge_methods: List[str]) -> Dict[str, Any]:
    """A pull request with one approval from someone other than its author, re-approved after a push."""
    return {
        "type": "pull_request",
        "parameters": {
            "required_approving_review_count": REQUIRED_APPROVALS,
            "dismiss_stale_reviews_on_push": True,
            "require_code_owner_review": False,
            "require_last_push_approval": True,
            "required_review_thread_resolution": True,
            "allowed_merge_methods": list(merge_methods),
        },
    }


def issue_pr_ruleset() -> Dict[str, Any]:
    """`test` changes by an issue's pull request, squash-merged, or by a maintainer's direct push."""
    return ruleset(TEST_PR_RULESET, "branch", [TEST_BRANCH], [pull_request_rule(TEST_MERGE_METHODS)], MAINTAINER_BYPASS)


def release_pr_ruleset() -> Dict[str, Any]:
    """The default branch changes by the release pull request (`scripts/release_pr.py`), squash-merged,
    or by an admin's direct push."""
    return ruleset(
        RELEASE_PR_RULESET, "branch", [DEFAULT_BRANCH], [pull_request_rule(RELEASE_MERGE_METHODS)], RELEASE_PR_BYPASS
    )


class Client:
    """`gh api` calls, or their printout with `dry_run`."""

    def __init__(self, gh: Gh = run_gh, dry_run: bool = False, out=sys.stdout) -> None:
        self.gh, self.dry_run, self.out = gh, dry_run, out

    def get(self, path: str) -> Optional[Any]:
        """The decoded JSON of a GET, or None for a 404 (a setting that is off)."""
        result = self.gh(["api", path], None)
        if result.returncode != 0:
            if "404" in (result.stderr or "") or "Not Found" in (result.stderr or ""):
                return None
            raise RuntimeError(f"GET {path}: {(result.stderr or '').strip()}")
        return json.loads(result.stdout) if result.stdout.strip() else {}

    def send(self, method: str, path: str, body: Optional[Dict[str, Any]] = None) -> None:
        payload = json.dumps(body, indent=2, ensure_ascii=False) if body is not None else None
        if self.dry_run:
            print(f"[dry-run] {method} {path}" + (f"\n{payload}" if payload else ""), file=self.out)
            return
        args = ["api", "--method", method, path]
        if payload is not None:
            args += ["--input", "-"]
        result = self.gh(args, payload)
        if result.returncode != 0:
            raise RuntimeError(f"{method} {path}: {(result.stderr or '').strip()}")
        print(f"{method} {path}: ok", file=self.out)


def upsert_ruleset(client: Client, repo: str, body: Dict[str, Any], aliases: tuple = ()) -> None:
    """Create the ruleset, or update the one with its name (or an alias, keeping that name)."""
    rulesets = client.get(f"repos/{OWNER}/{repo}/rulesets") or []
    names = (body["name"], *aliases)
    existing = next((r for r in rulesets if r.get("name") in names), None)
    if existing is None:
        client.send("POST", f"repos/{OWNER}/{repo}/rulesets", body)
    else:
        client.send("PUT", f"repos/{OWNER}/{repo}/rulesets/{existing['id']}", dict(body, name=existing["name"]))


def describe_bypass(detail: Dict[str, Any]) -> str:
    """The bypass list as GitHub returns it, and whether the caller may bypass.

    GitHub returns `bypass_actors` only to someone who may edit the ruleset (an admin), so a
    maintainer reads "not shown" but still learns from `current_user_can_bypass` whether the
    bypass reaches them: `always` on `test`'s two rulesets and on the maintainers' tag ruleset;
    on the default branch, `pull_request` on the release pull-request ruleset and `never` on its
    checks for Maintain, `always` on both for Admin.
    """
    actors = detail.get("bypass_actors")
    if actors is None:
        listed = "not shown"
    elif not actors:
        listed = "nobody"
    else:
        listed = ", ".join(
            f"{actor.get('actor_type')} {actor.get('actor_id')} ({actor.get('bypass_mode')})" for actor in actors
        )
    return f"{listed}; you: {detail.get('current_user_can_bypass', '-')}"


def describe_rule(rule: Dict[str, Any]) -> str:
    """One rule, with the parameters that matter for #40."""
    kind = rule.get("type", "?")
    params = rule.get("parameters") or {}
    if kind == "pull_request":
        methods = "/".join(params.get("allowed_merge_methods") or []) or "any"
        return f"pull_request({params.get('required_approving_review_count', '?')} approval, {methods})"
    if kind == "required_status_checks":
        return f"required_status_checks({len(params.get('required_status_checks') or [])})"
    return str(kind)


def describe_merge_settings(repo_data: Dict[str, Any]) -> str:
    """The repository's merge buttons, or "not shown" where GitHub hides them from the caller."""
    labels = {
        "allow_squash_merge": "squash",
        "allow_merge_commit": "merge commit",
        "allow_rebase_merge": "rebase",
        "delete_branch_on_merge": "delete merged branch",
    }
    shown = {label: repo_data.get(key) for key, label in labels.items()}
    if all(value is None for value in shown.values()):
        return "merge settings not shown (admin only)"
    return ", ".join(f"{label}={value}" for label, value in shown.items())


def status(client: Client, repos: List[str]) -> None:
    for repo in repos:
        try:
            immutable = client.get(f"repos/{OWNER}/{repo}/immutable-releases")
            state = "on" if immutable and immutable.get("enabled") else "off"
        except RuntimeError as exc:  # a token that may not read the setting (403) still gets the rest
            state = f"not readable ({str(exc).rsplit(': ', 1)[-1]})"
        repo_data = client.get(f"repos/{OWNER}/{repo}") or {}
        print(f"{OWNER}/{repo}: immutable releases {state}; {describe_merge_settings(repo_data)}", file=client.out)
        for listed in client.get(f"repos/{OWNER}/{repo}/rulesets") or []:
            detail = client.get(f"repos/{OWNER}/{repo}/rulesets/{listed['id']}") or listed
            refs = ((detail.get("conditions") or {}).get("ref_name") or {}).get("include") or []
            rules = ", ".join(describe_rule(rule) for rule in detail.get("rules") or [])
            print(
                f"  ruleset {detail.get('name')!r} #{listed['id']} [{detail.get('target')}, {detail.get('enforcement')}] "
                f"on {', '.join(refs) or '-'}: {rules or '-'}; bypass: {describe_bypass(detail)}",
                file=client.out,
            )
            for rule in detail.get("rules") or []:
                if rule.get("type") == "required_status_checks":
                    for check in (rule.get("parameters") or {}).get("required_status_checks") or []:
                        print(
                            f"    check {check.get('context')!r} (app {check.get('integration_id', 'any')})",
                            file=client.out,
                        )


def merged_pull_head(client: Client, repo: str, pr: Optional[int], base: str) -> tuple:
    """(number, head sha) of pull request `pr`, or of the most recently merged one into `base`.

    The tools' workflows run on pull requests only (atrium-project#40, CI triggers), so the check
    runs sit on a pull request's head commit, not on the branch head.
    """
    if pr is not None:
        data = client.get(f"repos/{OWNER}/{repo}/pulls/{pr}") or {}
        return pr, ((data.get("head") or {}).get("sha"))
    listing = client.get(f"repos/{OWNER}/{repo}/pulls?state=closed&base={base}&per_page=20&sort=updated&direction=desc")
    for item in listing or []:
        if item.get("merged_at"):
            return item.get("number"), (item.get("head") or {}).get("sha")
    raise RuntimeError(f"{repo}: no merged pull request into {base} found; pass --pr")


def checks(client: Client, repo: str, pr: Optional[int], base: str) -> None:
    number, sha = merged_pull_head(client, repo, pr, base)
    if not sha:
        raise RuntimeError(f"{repo}: pull request #{number} has no head commit")
    runs = client.get(f"repos/{OWNER}/{repo}/commits/{sha}/check-runs?per_page=100") or {}
    required = set(REQUIRED_CHECKS.get(repo, ()))
    print(f"# {OWNER}/{repo} pull request #{number} ({sha[:7]}); * = required by default", file=client.out)
    seen = {}
    for run in runs.get("check_runs") or []:
        seen.setdefault(
            run["name"], (run.get("conclusion") or run.get("status") or "?", (run.get("app") or {}).get("slug", "?"))
        )
    for name in sorted(seen):
        conclusion, app = seen[name]
        print(f"{'*' if name in required else ' '} {name} [{app}] {conclusion}", file=client.out)
    for name in sorted(required - set(seen)):
        print(f"! {name}: required by default, but it did not run on this pull request", file=client.out)


def rules(client: Client, repo: str, branch: str) -> None:
    """What GitHub enforces on `branch` now: each rule with the ruleset it comes from."""
    active = client.get(f"repos/{OWNER}/{repo}/rules/branches/{branch}") or []
    names: Dict[Any, str] = {}
    print(f"# {OWNER}/{repo} branch {branch}: {len(active)} rule(s)", file=client.out)
    for rule in active:
        ruleset_id = rule.get("ruleset_id")
        if ruleset_id not in names:
            detail = client.get(f"repos/{OWNER}/{repo}/rulesets/{ruleset_id}") or {}
            names[ruleset_id] = str(detail.get("name") or ruleset_id)
        print(f"  {describe_rule(rule)} from {names[ruleset_id]!r}", file=client.out)


def about(client: Client, repo: str) -> None:
    entry = ABOUT[repo]
    client.send("PATCH", f"repos/{OWNER}/{repo}", {"description": entry["description"], "homepage": entry["homepage"]})
    client.send("PUT", f"repos/{OWNER}/{repo}/topics", {"names": list(entry["topics"])})


def main(argv: Optional[List[str]] = None, gh: Gh = run_gh, out=sys.stdout) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "command", choices=["status", "checks", "rules", "immutable", "tag-rules", "branch-rules", "settings", "about"]
    )
    parser.add_argument("--repo", action="append", choices=ALL, help="only this repository (repeatable)")
    parser.add_argument("--dry-run", action="store_true", help="print the API calls, change nothing")
    parser.add_argument("--branch", default="test", help="`rules`: the branch to read (default: test)")
    parser.add_argument("--pr", type=int, help="`checks`: this pull request (default: the last one merged into --base)")
    parser.add_argument("--base", default="test", help="`checks`: the base branch of the merged pull request")
    parser.add_argument(
        "--checks",
        default=None,
        help="`branch-rules`: comma-separated check names to require, for every repository named "
        "(default: each repository's REQUIRED_CHECKS; read them with `checks` first)",
    )
    args = parser.parse_args(argv)
    client = Client(gh, args.dry_run, out)
    try:
        if args.command == "status":
            status(client, args.repo or list(ALL))
        elif args.command == "checks":
            for repo in args.repo or list(ALL):
                checks(client, repo, args.pr, args.base)
        elif args.command == "rules":
            for repo in args.repo or list(ALL):
                rules(client, repo, args.branch)
        elif args.command == "immutable":
            for repo in args.repo or list(TOOLS):
                client.send("PUT", f"repos/{OWNER}/{repo}/immutable-releases")
        elif args.command == "tag-rules":
            for repo in args.repo or list(ALL):
                upsert_ruleset(client, repo, tag_ruleset(repo), TAG_RULESET_ALIASES)
                upsert_ruleset(client, repo, tagger_ruleset(repo))
        elif args.command == "branch-rules":
            override = None
            if args.checks is not None:
                override = [name.strip() for name in args.checks.split(",") if name.strip()]
            for repo in args.repo or list(ALL):
                required = override if override is not None else list(REQUIRED_CHECKS[repo])
                upsert_ruleset(client, repo, history_ruleset())
                if required:
                    upsert_ruleset(client, repo, release_checks_ruleset(required), RELEASE_CHECKS_RULESET_ALIASES)
                    upsert_ruleset(client, repo, issue_checks_ruleset(required))
                upsert_ruleset(client, repo, issue_pr_ruleset(), TEST_PR_RULESET_ALIASES)
                upsert_ruleset(client, repo, release_pr_ruleset())
        elif args.command == "settings":
            for repo in args.repo or list(ALL):
                client.send("PATCH", f"repos/{OWNER}/{repo}", dict(MERGE_SETTINGS))
        elif args.command == "about":
            for repo in args.repo or list(ALL):
                about(client, repo)
    except (RuntimeError, FileNotFoundError) as exc:
        print(f"release_trust: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
