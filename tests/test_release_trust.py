"""Tests for scripts/release_trust.py — the repository settings behind #72's release trust and #40's rules.

The script only calls the GitHub CLI; here `gh` is a recorder, so what is tested is exactly what
would be sent: the API paths, the ruleset bodies, idempotence by ruleset name, and that
`--dry-run` sends nothing that changes a repository.
"""

from __future__ import annotations

import io
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

_HUB_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_HUB_ROOT / "scripts"))

import release_trust as rt  # noqa: E402


class FakeGh:
    """Answers GETs from `responses` (path -> JSON, or None for a 404) and records every call."""

    def __init__(self, responses=None):
        self.responses = responses or {}
        self.calls = []

    def __call__(self, args, body=None):
        self.calls.append((args, json.loads(body) if body else None))
        if args[:2] == ["api", "--method"]:
            return subprocess.CompletedProcess(args, 0, "{}", "")
        answer = self.responses.get(args[1], [])
        if answer is None:
            return subprocess.CompletedProcess(args, 1, "", "gh: Not Found (HTTP 404)")
        return subprocess.CompletedProcess(args, 0, json.dumps(answer), "")

    def writes(self):
        return [(args[2], args[3], body) for args, body in self.calls if args[:2] == ["api", "--method"]]


def run(argv, gh):
    out = io.StringIO()
    return rt.main(argv, gh=gh, out=out), out.getvalue()


def by_name(writes):
    return {body["name"]: (method, path, body) for method, path, body in writes}


def test_immutable_releases_go_on_in_the_six_tool_repositories_only():
    gh = FakeGh()
    assert run(["immutable"], gh)[0] == 0
    assert [(m, p) for m, p, _ in gh.writes()] == [
        ("PUT", f"repos/ufal/{repo}/immutable-releases") for repo in rt.TOOLS
    ]


MAINTAINERS = [
    {"actor_id": rt.MAINTAIN_ROLE_ID, "actor_type": "RepositoryRole", "bypass_mode": "always"},
    {"actor_id": rt.ADMIN_ROLE_ID, "actor_type": "RepositoryRole", "bypass_mode": "always"},
]
MAINTAIN_BY_PR_ADMIN_ALWAYS = [
    {"actor_id": rt.MAINTAIN_ROLE_ID, "actor_type": "RepositoryRole", "bypass_mode": "pull_request"},
    {"actor_id": rt.ADMIN_ROLE_ID, "actor_type": "RepositoryRole", "bypass_mode": "always"},
]
ADMINS = [{"actor_id": rt.ADMIN_ROLE_ID, "actor_type": "RepositoryRole", "bypass_mode": "always"}]


def test_release_tags_are_fixed_for_everyone_and_pushed_only_by_maintainers():
    gh = FakeGh()
    run(["tag-rules", "--repo", "atrium-translator", "--repo", "atrium-project"], gh)
    writes = gh.writes()
    assert [(m, p) for m, p, _ in writes] == [
        ("POST", "repos/ufal/atrium-translator/rulesets"),
        ("POST", "repos/ufal/atrium-translator/rulesets"),
        ("POST", "repos/ufal/atrium-project/rulesets"),
        ("POST", "repos/ufal/atrium-project/rulesets"),
    ]
    (_, _, fixed), (_, _, taggers), (_, _, hub_fixed), (_, _, hub_taggers) = writes
    # Nobody, an admin included, moves or deletes a release tag (as the hand-made rulesets of 2026-10).
    assert fixed["target"] == "tag" and fixed["conditions"]["ref_name"]["include"] == ["refs/tags/v*"]
    assert {rule["type"] for rule in fixed["rules"]} == {"update", "deletion", "non_fast_forward"}
    assert fixed["bypass_actors"] == []
    # Only the maintainers push one: a pushed `v*` tag starts a release that cannot be withdrawn.
    assert taggers["conditions"]["ref_name"]["include"] == ["refs/tags/v*"]
    assert "creation" in {rule["type"] for rule in taggers["rules"]}
    assert taggers["bypass_actors"] == MAINTAINERS
    # The hub's `doc-schema-v*` freezes never move (D12); `v1` moves with every hub change (#72,
    # 10-20): maintainers only, never fixed.
    assert hub_fixed["conditions"]["ref_name"]["include"] == ["refs/tags/doc-schema-v*"]
    assert hub_fixed["bypass_actors"] == []
    assert hub_taggers["conditions"]["ref_name"]["include"] == ["refs/tags/v1", "refs/tags/doc-schema-v*"]


def test_the_maintainers_are_the_maintain_and_admin_roles():
    # The releases are pushed by someone with Maintain in four of the seven repositories, and a
    # bypass list cannot name a single user, so an Admin-only bypass would block them there.
    assert {actor["actor_id"] for actor in rt.MAINTAINER_BYPASS} == {rt.MAINTAIN_ROLE_ID, rt.ADMIN_ROLE_ID}
    assert {actor["actor_id"] for actor in rt.RELEASE_PR_BYPASS} == {rt.MAINTAIN_ROLE_ID, rt.ADMIN_ROLE_ID}
    assert rt.MAINTAIN_ROLE_ID != rt.ADMIN_ROLE_ID


def test_a_ruleset_is_updated_in_place_when_its_name_exists():
    gh = FakeGh({"repos/ufal/atrium-translator/rulesets": [{"id": 42, "name": rt.TAG_RULESET}]})
    run(["tag-rules", "--repo", "atrium-translator"], gh)
    assert [(m, p) for m, p, _ in gh.writes()] == [
        ("PUT", "repos/ufal/atrium-translator/rulesets/42"),
        ("POST", "repos/ufal/atrium-translator/rulesets"),
    ]


def test_a_hand_made_tag_ruleset_is_updated_in_place_under_its_own_name_and_not_weakened():
    gh = FakeGh({"repos/ufal/atrium-nlp-enrich/rulesets": [{"id": 9, "name": "Protect v* Tags"}]})
    run(["tag-rules", "--repo", "atrium-nlp-enrich"], gh)
    (method, path, body), (_, _, taggers) = gh.writes()
    assert (method, path) == ("PUT", "repos/ufal/atrium-nlp-enrich/rulesets/9")
    assert body["name"] == "Protect v* Tags"
    # The live rulesets refuse update, deletion and non-fast-forward with no bypass; so does the PUT.
    assert {rule["type"] for rule in body["rules"]} == {"update", "deletion", "non_fast_forward"}
    assert body["bypass_actors"] == []
    assert taggers["name"] == rt.TAGGER_RULESET


def test_branch_rules_write_five_rulesets_in_order():
    gh = FakeGh()
    assert run(["branch-rules", "--repo", "atrium-translator"], gh)[0] == 0
    assert [body["name"] for _, _, body in gh.writes()] == [
        rt.HISTORY_RULESET,
        rt.RELEASE_CHECKS_RULESET,
        rt.ISSUE_CHECKS_RULESET,
        rt.TEST_PR_RULESET,
        rt.RELEASE_PR_RULESET,
    ]


def test_branch_history_is_fixed_for_everyone():
    gh = FakeGh()
    run(["branch-rules", "--repo", "atrium-translator"], gh)
    _, _, history = by_name(gh.writes())[rt.HISTORY_RULESET]
    assert history["conditions"]["ref_name"]["include"] == ["~DEFAULT_BRANCH", "refs/heads/test"]
    assert {rule["type"] for rule in history["rules"]} == {"deletion", "non_fast_forward"}
    assert history["bypass_actors"] == []


def test_the_default_branch_s_checks_hold_for_everyone_but_admins_and_come_from_github_actions():
    gh = FakeGh()
    run(["branch-rules", "--repo", "atrium-translator"], gh)
    _, _, body = by_name(gh.writes())[rt.RELEASE_CHECKS_RULESET]
    assert body["conditions"]["ref_name"]["include"] == ["~DEFAULT_BRANCH"]
    # Kept apart from the release pull request's ruleset: Maintain's `pull_request` bypass must not skip
    # red checks. Only an admin's direct push, which has no checks to wait for, skips them (2026-12-07).
    assert body["bypass_actors"] == ADMINS
    (rule,) = body["rules"]
    assert rule["type"] == "required_status_checks"
    checks = rule["parameters"]["required_status_checks"]
    assert [c["context"] for c in checks] == list(rt.REQUIRED_CHECKS["atrium-translator"])
    assert {c["integration_id"] for c in checks} == {rt.GITHUB_ACTIONS_APP_ID} == {15368}
    assert rule["parameters"]["strict_required_status_checks_policy"] is False


def test_test_s_checks_are_the_same_and_maintainers_may_bypass_them():
    gh = FakeGh()
    run(["branch-rules", "--repo", "atrium-translator"], gh)
    writes = by_name(gh.writes())
    _, _, body = writes[rt.ISSUE_CHECKS_RULESET]
    assert body["conditions"]["ref_name"]["include"] == ["refs/heads/test"]
    assert body["rules"] == writes[rt.RELEASE_CHECKS_RULESET][2]["rules"]
    # The workflows run on pull requests, so a maintainer's direct push has no checks to wait for
    # (decided 2026-12-07).
    assert body["bypass_actors"] == MAINTAINERS


def test_the_default_checks_name_each_repository_s_own_jobs():
    assert set(rt.REQUIRED_CHECKS) == set(rt.ALL)
    assert "build-and-push / test" in rt.REQUIRED_CHECKS["atrium-translator"]
    assert "/translate against a local stub" in rt.REQUIRED_CHECKS["atrium-translator"]
    assert "build / test" in rt.REQUIRED_CHECKS["atrium-nlp-enrich"]
    assert "Test canonical shared modules" in rt.REQUIRED_CHECKS["atrium-project"]
    assert "build / test" not in rt.REQUIRED_CHECKS["atrium-project"]


@pytest.mark.parametrize(
    "path_filtered",
    [
        "E2E Pipeline Smoke",
        "Validate TEITOK output contract",
        "/translate against the real LINDAT endpoints",
        "analyze / Analyze (python)",
        "CodeQL",
    ],
)
def test_no_path_filtered_or_flaky_check_is_required(path_filtered):
    # A required check that does not run on a pull request blocks it forever.
    assert all(path_filtered not in checks for checks in rt.REQUIRED_CHECKS.values())


def test_test_takes_a_reviewed_squash_merged_pull_request_or_a_maintainer_s_direct_push():
    gh = FakeGh()
    run(["branch-rules", "--repo", "atrium-translator"], gh)
    _, _, body = by_name(gh.writes())[rt.TEST_PR_RULESET]
    assert body["conditions"]["ref_name"]["include"] == ["refs/heads/test"]
    (rule,) = body["rules"]
    params = rule["parameters"]
    assert rule["type"] == "pull_request"
    assert params["required_approving_review_count"] == 1
    assert params["allowed_merge_methods"] == ["squash"]
    assert params["require_last_push_approval"] is True
    assert params["required_review_thread_resolution"] is True
    # Maintainers push to `test` directly, or merge without the approval; GitHub logs each as a bypass
    # (decided 2026-12-07). Everyone else needs the approval.
    assert body["bypass_actors"] == MAINTAINERS


def test_the_default_branch_takes_the_release_pull_request_squashed():
    gh = FakeGh()
    run(["branch-rules", "--repo", "atrium-translator"], gh)
    _, _, body = by_name(gh.writes())[rt.RELEASE_PR_RULESET]
    assert body["conditions"]["ref_name"]["include"] == ["~DEFAULT_BRANCH"]
    (rule,) = body["rules"]
    # Squash only, as into `test` (decided 2026-12-03). The release pull request comes from
    # `release/<tag>` (scripts/release_pr.py), which holds the tag's tree on top of the default branch,
    # so the squash never conflicts with an earlier release.
    assert rule["parameters"]["allowed_merge_methods"] == ["squash"]
    # Maintain merges it without the approval; an admin may also push directly (decided 2026-12-07).
    assert body["bypass_actors"] == MAINTAIN_BY_PR_ADMIN_ALWAYS


def test_the_merge_buttons_offer_squash_only():
    assert rt.MERGE_SETTINGS["allow_squash_merge"] is True
    assert rt.MERGE_SETTINGS["allow_merge_commit"] is False
    assert rt.MERGE_SETTINGS["allow_rebase_merge"] is False


def test_the_two_pull_request_rulesets_never_cover_the_same_branch():
    # GitHub intersects the merge methods of rulesets on one branch: squash ∩ merge would allow none.
    issue = rt.issue_pr_ruleset()["conditions"]["ref_name"]["include"]
    release = rt.release_pr_ruleset()["conditions"]["ref_name"]["include"]
    assert not set(issue) & set(release)


def branch_rulesets(*names):
    """The bodies `branch-rules` writes for the translator, on the branches named."""
    gh = FakeGh()
    run(["branch-rules", "--repo", "atrium-translator"], gh)
    bodies = [body for _, _, body in gh.writes()]
    return [body for body in bodies if set(names) & set(body["conditions"]["ref_name"]["include"])]


def test_only_admins_push_to_a_default_branch_directly():
    # An admin's quick fix (a web edit of the README) is a direct push, logged as a bypass; a maintainer
    # with Maintain changes the default branch only by a pull request on green checks (decided 2026-12-07).
    on_default = branch_rulesets("~DEFAULT_BRANCH")
    assert {rule["type"] for body in on_default for rule in body["rules"]} >= {
        "pull_request",
        "required_status_checks",
    }
    actors = [actor for body in on_default for actor in body["bypass_actors"]]
    always = {actor["actor_id"] for actor in actors if actor["bypass_mode"] == "always"}
    assert always == {rt.ADMIN_ROLE_ID}
    for body in on_default:
        maintain = [actor for actor in body["bypass_actors"] if actor["actor_id"] == rt.MAINTAIN_ROLE_ID]
        if any(rule["type"] == "required_status_checks" for rule in body["rules"]):
            assert maintain == [], body["name"]
        else:
            assert all(actor["bypass_mode"] == "pull_request" for actor in maintain), body["name"]


def test_maintainers_push_to_test_directly_but_nobody_rewrites_or_deletes_it():
    for body in branch_rulesets("refs/heads/test"):
        types = {rule["type"] for rule in body["rules"]}
        if types & {"pull_request", "required_status_checks"}:
            assert body["bypass_actors"] == MAINTAINERS, body["name"]
        else:
            # The history rules hold for everyone; a fast-forward push passes them.
            assert types == {"deletion", "non_fast_forward"} and body["bypass_actors"] == [], body["name"]


def test_checks_can_be_overridden_or_left_out():
    gh = FakeGh()
    run(["branch-rules", "--repo", "atrium-translator", "--checks", "a / b, c"], gh)
    writes = by_name(gh.writes())
    for name in (rt.RELEASE_CHECKS_RULESET, rt.ISSUE_CHECKS_RULESET):
        contexts = writes[name][2]["rules"][0]["parameters"]["required_status_checks"]
        assert contexts == [{"context": "a / b", "integration_id": 15368}, {"context": "c", "integration_id": 15368}]

    gh = FakeGh()
    run(["branch-rules", "--repo", "atrium-translator", "--checks", ""], gh)
    assert not {rt.RELEASE_CHECKS_RULESET, rt.ISSUE_CHECKS_RULESET} & set(by_name(gh.writes()))


def test_the_proposal_of_11_06_is_updated_in_place_as_the_ruleset_of_test():
    old = {"id": 77, "name": "ATRIUM changes by pull request (atrium-project#40)"}
    gh = FakeGh({"repos/ufal/atrium-translator/rulesets": [old]})
    run(["branch-rules", "--repo", "atrium-translator"], gh)
    puts = [(path, body) for method, path, body in gh.writes() if method == "PUT"]
    assert puts == [("repos/ufal/atrium-translator/rulesets/77", dict(rt.issue_pr_ruleset(), name=old["name"]))]


def test_the_checks_ruleset_of_both_branches_is_updated_in_place_as_the_default_branch_s():
    # The single checks ruleset of 11-30, never applied: kept under its name, narrowed to the default branch.
    old = {"id": 78, "name": "ATRIUM required checks (atrium-project#40)"}
    gh = FakeGh({"repos/ufal/atrium-translator/rulesets": [old]})
    run(["branch-rules", "--repo", "atrium-translator"], gh)
    required = list(rt.REQUIRED_CHECKS["atrium-translator"])
    puts = [(path, body) for method, path, body in gh.writes() if method == "PUT"]
    assert puts == [
        ("repos/ufal/atrium-translator/rulesets/78", dict(rt.release_checks_ruleset(required), name=old["name"]))
    ]
    assert rt.ISSUE_CHECKS_RULESET in by_name(gh.writes())


def test_settings_match_the_rulesets():
    gh = FakeGh()
    run(["settings", "--repo", "atrium-translator"], gh)
    ((method, path, body),) = gh.writes()
    assert (method, path) == ("PATCH", "repos/ufal/atrium-translator")
    assert body["allow_squash_merge"] is True and body["allow_merge_commit"] is False
    assert body["allow_rebase_merge"] is False and body["delete_branch_on_merge"] is True
    assert body["squash_merge_commit_title"] == "PR_TITLE" and body["squash_merge_commit_message"] == "PR_BODY"


def test_about_sets_description_homepage_and_topics():
    gh = FakeGh()
    run(["about", "--repo", "atrium-nlp-enrich"], gh)
    (patch, put) = gh.writes()
    assert patch[:2] == ("PATCH", "repos/ufal/atrium-nlp-enrich")
    assert "ALTO" not in patch[2]["description"]
    assert patch[2]["homepage"] == "https://ufal.github.io/atrium-nlp-enrich/"
    assert put[:2] == ("PUT", "repos/ufal/atrium-nlp-enrich/topics")
    assert "glam" in put[2]["names"]


@pytest.mark.parametrize("repo", rt.ALL)
def test_each_about_entry_fits_github_s_limits(repo):
    entry = rt.ABOUT[repo]
    assert 0 < len(entry["description"]) <= 350
    assert entry["homepage"].startswith("https://ufal.github.io/")
    topics = entry["topics"]
    assert len(topics) <= 20 and len(set(topics)) == len(topics)
    assert all(re.fullmatch(r"[a-z0-9][a-z0-9-]{0,49}", topic) for topic in topics)


def test_the_translator_is_not_described_as_an_alto_translator():
    # ALTO translation is research use, not a pipeline step (atrium-project#84, governance rule).
    assert "ALTO" not in rt.ABOUT["atrium-translator"]["description"]


def test_checks_reads_the_last_merged_pull_request_and_marks_the_defaults():
    listing = "repos/ufal/atrium-translator/pulls?state=closed&base=test&per_page=20&sort=updated&direction=desc"
    gh = FakeGh(
        {
            listing: [
                {"number": 70, "merged_at": None, "head": {"sha": "f" * 40}},
                {"number": 68, "merged_at": "2026-11-29T10:00:00Z", "head": {"sha": "a" * 40}},
            ],
            f"repos/ufal/atrium-translator/commits/{'a' * 40}/check-runs?per_page=100": {
                "check_runs": [
                    {"name": "pre-commit / Lint", "conclusion": "success", "app": {"slug": "github-actions"}},
                    {"name": "CodeQL", "conclusion": "success", "app": {"slug": "github-advanced-security"}},
                ]
            },
        }
    )
    code, out = run(["checks", "--repo", "atrium-translator"], gh)
    assert code == 0 and gh.writes() == []
    assert "pull request #68 (aaaaaaa)" in out
    assert "* pre-commit / Lint [github-actions] success" in out
    assert "  CodeQL [github-advanced-security] success" in out
    # A default that did not run on that pull request is flagged.
    assert "! /translate against a local stub: required by default, but it did not run" in out


def test_checks_reads_a_named_pull_request():
    gh = FakeGh(
        {
            "repos/ufal/atrium-project/pulls/96": {"head": {"sha": "b" * 40}},
            f"repos/ufal/atrium-project/commits/{'b' * 40}/check-runs?per_page=100": {"check_runs": []},
        }
    )
    code, out = run(["checks", "--repo", "atrium-project", "--pr", "96"], gh)
    assert code == 0 and "pull request #96 (bbbbbbb)" in out


def test_rules_reads_what_github_enforces_on_a_branch():
    gh = FakeGh(
        {
            "repos/ufal/atrium-nlp-enrich/rules/branches/test": [
                {
                    "type": "pull_request",
                    "ruleset_id": 5,
                    "parameters": {"required_approving_review_count": 1, "allowed_merge_methods": ["squash"]},
                },
                {"type": "deletion", "ruleset_id": 4},
            ],
            "repos/ufal/atrium-nlp-enrich/rulesets/5": {"name": rt.TEST_PR_RULESET},
            "repos/ufal/atrium-nlp-enrich/rulesets/4": {"name": rt.HISTORY_RULESET},
        }
    )
    code, out = run(["rules", "--repo", "atrium-nlp-enrich", "--branch", "test"], gh)
    assert code == 0 and gh.writes() == []
    assert f"pull_request(1 approval, squash) from {rt.TEST_PR_RULESET!r}" in out
    assert f"deletion from {rt.HISTORY_RULESET!r}" in out


def test_dry_run_prints_and_writes_nothing():
    gh = FakeGh()
    code, out = run(["immutable", "--dry-run", "--repo", "atrium-translator"], gh)
    assert code == 0 and gh.writes() == []
    assert "[dry-run] PUT repos/ufal/atrium-translator/immutable-releases" in out

    gh = FakeGh()
    code, out = run(["branch-rules", "--dry-run", "--repo", "atrium-nlp-enrich"], gh)
    assert code == 0 and gh.writes() == []
    assert out.count("[dry-run] POST repos/ufal/atrium-nlp-enrich/rulesets") == 5
    assert '"bypass_mode": "pull_request"' in out and '"bypass_mode": "always"' in out


def test_status_reads_immutability_settings_and_rulesets():
    gh = FakeGh(
        {
            "repos/ufal/atrium-translator/immutable-releases": {"enabled": True, "enforced_by_owner": False},
            "repos/ufal/atrium-translator": {
                "allow_squash_merge": True,
                "allow_merge_commit": True,
                "allow_rebase_merge": False,
                "delete_branch_on_merge": True,
            },
            "repos/ufal/atrium-translator/rulesets": [{"id": 7, "name": rt.TAG_RULESET}, {"id": 8, "name": "c"}],
            "repos/ufal/atrium-translator/rulesets/7": rt.tag_ruleset("atrium-translator"),
            "repos/ufal/atrium-translator/rulesets/8": rt.release_checks_ruleset(["pre-commit / Lint"]),
            "repos/ufal/atrium-project/immutable-releases": None,
            "repos/ufal/atrium-project": {},
        }
    )
    code, out = run(["status", "--repo", "atrium-translator", "--repo", "atrium-project"], gh)
    assert code == 0 and gh.writes() == []
    assert (
        "ufal/atrium-translator: immutable releases on; squash=True, merge commit=True, rebase=False, delete merged branch=True"
        in out
    )
    assert "[tag, active] on refs/tags/v*: update, deletion, non_fast_forward; bypass: nobody; you: -" in out
    assert "required_status_checks(1)" in out and "check 'pre-commit / Lint' (app 15368)" in out
    assert "ufal/atrium-project: immutable releases off; merge settings not shown (admin only)" in out


def test_status_goes_on_when_a_setting_is_not_readable():
    class Forbidden(FakeGh):
        def __call__(self, args, body=None):
            if args[1].endswith("/immutable-releases"):
                self.calls.append((args, None))
                return subprocess.CompletedProcess(args, 1, "", "gh: Resource not accessible by integration (HTTP 403)")
            return super().__call__(args, body)

    code, out = run(["status", "--repo", "atrium-project"], Forbidden({"repos/ufal/atrium-project": {}}))
    assert code == 0
    assert (
        "ufal/atrium-project: immutable releases not readable (Resource not accessible by integration (HTTP 403))"
        in out
    )


def test_status_names_a_hidden_bypass_list_and_the_callers_own_bypass():
    hidden = dict(rt.release_pr_ruleset(), bypass_actors=None, current_user_can_bypass="pull_request")
    assert rt.describe_bypass(hidden) == "not shown; you: pull_request"
    hidden_test = dict(rt.issue_pr_ruleset(), bypass_actors=None, current_user_can_bypass="always")
    assert rt.describe_bypass(hidden_test) == "not shown; you: always"
    listed = rt.describe_bypass(rt.tagger_ruleset("atrium-translator"))
    assert listed.startswith(f"RepositoryRole {rt.MAINTAIN_ROLE_ID} (always), RepositoryRole {rt.ADMIN_ROLE_ID}")


def test_a_failing_call_is_exit_1():
    def broken(args, body=None):
        return subprocess.CompletedProcess(args, 1, "", "HTTP 403: Must have admin rights")

    assert run(["tag-rules", "--repo", "atrium-translator"], broken)[0] == 1


@pytest.mark.parametrize("repo", ["atrium-someone-else"])
def test_only_the_seven_repositories_are_accepted(repo):
    with pytest.raises(SystemExit):
        rt.main(["status", "--repo", repo], gh=FakeGh(), out=io.StringIO())
