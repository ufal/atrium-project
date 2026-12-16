# Release trust — immutable releases, protected refs, pinned workflows

> **Status:** Active document (added 2026-09-30, issues [#72](https://github.com/ufal/atrium-project/issues/72)
> and [#40](https://github.com/ufal/atrium-project/issues/40); branch rules refined 2026-11-30; research branches
> added 2026-12-06; maintainers' direct pushes to `test` 2026-12-07; admins' direct pushes to a default branch
> 2026-12-07, after stranak's reply on #40; research syncs by pull request, with checks, 2026-12-16; the hand merge
> reads its three versions from files and the sync that `LAST` comes from is shown, 2026-12-16).
> **Scope:** the hub and the six tool repositories.

AMČR builds its production images from ÚFAL release tags, after its own checks: contract tests,
security and licence scans, and a diff review against the last trusted tag (report item 7,
aiscr-docs-pipeline#8). That only works if a tag means one thing, permanently. #72 states it as
an acceptance criterion: *"production release tags cannot be silently retargeted."* The working
agreement of 2026-11-11 adds one reviewed, squash-merged pull request per issue and no direct push
to the main branches; since 2026-12-07 an admin's quick fix on a default branch is the one exception, logged as a
bypass. The mechanisms below give both, each with a tool in this repository.

| Mechanism                                                | What it guarantees                                                                                                                                                                  | Tool                                                        |
|----------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| **Immutable releases** (six tool repos)                  | a published release, its tag and its assets never change                                                                                                                            | `scripts/release_trust.py immutable`                        |
| **Release-tag ruleset** (six tool repos; hub)            | a release tag `v*`, or a hub `doc-schema-v*` freeze, cannot be moved or deleted by anyone; the bypass list is empty                                                                 | `scripts/release_trust.py tag-rules`                        |
| **Tagger ruleset** (all seven)                           | only maintainers create, move or delete a tool's `v*` tag or the hub's `v1` and `doc-schema-v*`                                                                                     | `scripts/release_trust.py tag-rules`                        |
| **Branch-history ruleset** (all seven)                   | the default branch and `test` cannot be deleted or force-pushed, by anyone                                                                                                          | `scripts/release_trust.py branch-rules`                     |
| **Required-checks rulesets** (all seven)                 | nothing reaches the default branch without the repository's required checks but an admin's direct push; nothing reaches `test` without them but a maintainer's change               | `scripts/release_trust.py branch-rules`                     |
| **Pull-request rulesets** (all seven)                    | `test` changes by a reviewed, squash-merged pull request or a maintainer's direct push; the default branch by the release pull request (`scripts/release_pr.py`) or an admin's push | `scripts/release_trust.py branch-rules`                     |
| **Default-only change check** (six tool repos; hub)      | a change pushed to the default branch alone is not undone by the next release: the tag and the release pull request are refused until `test` holds it                               | `scripts/tag_release.py`, `scripts/release_pr.py`           |
| **Merge settings** (all seven)                           | the merge buttons match the rulesets; the commit message is the pull request's title and description; merged branches are deleted                                                   | `scripts/release_trust.py settings`                         |
| **Reusable workflows pinned by commit** (six tool repos) | a moving `v1` cannot change what a repository's CI runs                                                                                                                             | `scripts/pin_hub_reusables.py`, `tools/ci/workflow_lint.py` |

"Maintainers" are the repository roles Maintain and Admin: a bypass list can name roles, teams, apps and deploy
keys, but no single user. Admin alone would not do: the maintainer who pushes and tags the releases holds Maintain
in the hub, nlp-enrich, page-classification and translator (read on 2026-11-06). On `test` the maintainers bypass
**always** (`bypass_mode: always`, decided 2026-12-07): a maintainer pushes to it directly, or merges a pull request
without the approval or the checks, and GitHub logs each as a bypass. On the default branch the two roles part
(decided 2026-12-07, after stranak's reply on #40). **Admin** bypasses **always**: an admin's quick fix, such as a
web edit of the README, is a direct push, logged as a bypass. **Maintain** bypasses **only through a pull request**
(`bypass_mode: pull_request`, decided 2026-11-30): a maintainer may merge the release pull request without a second
approval, but never pushes to a default branch directly. The default branch's required checks sit in a ruleset of
their own that only Admin bypasses, so no pull request merges into it on red checks. What that means per person:

| Who                                | Change `test`                                                                                    | Change the default branch                                                                     | Push a `v*` tag, move the hub's `v1` | Delete or force-push those branches, move a release tag |
|------------------------------------|--------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|--------------------------------------|---------------------------------------------------------|
| An admin (Admin)                   | a direct push, or a squash-merged pull request merged without the approval; each a logged bypass | a direct push or web edit, a logged bypass, made on `test` too; or the release pull request   | yes                                  | no                                                      |
| A maintainer (Maintain)            | a direct push, or a squash-merged pull request merged without the approval; each a logged bypass | the release pull request (`release_pr.py`), squash-merged, green checks, without the approval | yes                                  | no                                                      |
| A collaborator with Write          | a pull request, after one approval and green checks                                              | no (the release pull request is a maintainer's)                                               | no                                   | no                                                      |
| Dependabot (`target-branch: test`) | its pull request, merged by a maintainer after the checks                                        | —                                                                                             | —                                    | no                                                      |

A rule with an empty bypass list holds for admins too: one who has to break it disables the ruleset first, which
the organisation's audit log records.

## Tag identity

| Name                  | Form                                                                          | Fixed?                                                                                   |
|-----------------------|-------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| Source release (tool) | Git tag `vX.Y.Z[-suffix]`, e.g. `v2.0.1-beta`                                 | yes: tag ruleset and immutable release                                                   |
| Image tag             | the same version without the `v`: `ghcr.io/ufal/atrium-<tool>-api:2.0.1-beta` | no: a registry tag can be pushed again                                                   |
| Image identity        | the image digest, `…-api@sha256:<64 hex>`                                     | yes                                                                                      |
| Development channels  | images `test` (moved by a pull request merged into `test`) and `latest`       | no, by design                                                                            |
| Hub workflow pointer  | `v1`                                                                          | no: it moves with every hub change; only maintainers move it (step 4)                    |
| Hub schema freezes    | `doc-schema-v*`                                                               | yes, once step 4 runs on the hub; until then `doc-schema-v1` is fixed by convention only |

Protecting a Git tag does not make an image tag immutable. A release is identified by its source
tag and commit and by the digest of each image built from it, so release evidence records all three,
and the AMČR pilot names each image by digest (`k8s_acceptance_runbook.md` §"Image identity").
`test` and `latest` are never a reproducible baseline.

**The hub is the exception.** Its `v1` is a compatibility pointer for the tool repositories'
workflow callers, not a source release, so it is in no fixed-tag rule, only in the rule that leaves moving it to
maintainers (step 4). The tool repositories stop following it when they call the hub's reusables by commit
(step 7). The hub's genuinely fixed references, the `doc-schema-v*` freezes, get their own rule in step 4:
`doc-schema-v1` is published and cited, and must never move (D12).

## The recorded states

What the rulesets, the releases and the pins were on 29 October, 4 November and 6 November 2026, with the tags
that no release certifies, is kept in
[`decisions/release-trust-log.md`](decisions/release-trust-log.md#state-on-2026-11-06). On 2026-11-30, and again on
2026-12-07, the six tool repositories had only `Protect v* Tags`, and the hub had no ruleset at all. Read the
current state with `python3 scripts/release_trust.py status`.

## What the release workflows need — nothing

An immutable release refuses an asset added after it is published. All six `release.yml`
attach `openapi.json`, `openapi.json.sha256` and, where they have one, their bundle in the one
`softprops/action-gh-release` step that creates the release, and that action (v3.0.3, pinned)
creates a non-prerelease release as a **draft**, uploads the assets, then publishes it. So they
work unchanged once immutability is on. `tools/ci/workflow_lint.py` keeps it that way: it fails
a `prerelease: true` release that is not also a draft (the action publishes those first) and
any `gh release upload` or upload-release-asset step after the release exists.

**The image a release certifies (#81, decided 10-22).** A repository that has moved its image job into
`release.yml` (digital-convert first; [`ci_policy.md`](ci_policy.md), Releases) attaches `images.json` in
that same step: the reusable's `images` job reads the digest each promoted tag resolves to, and the
release job writes it out before the release exists. digital-convert released this way first
(`v1.2.2-beta`); the other five followed with their releases of 26–28 October (nlp-enrich `v1.2.0-beta`
first), and all six pilot releases of 29 October certify their images. The image job is a cross-repo
`uses:`, the one exception to "a release gate must not depend on a cross-repo `uses:` resolving at tag-push time"
(`docker_gha_roadmap.md` §3.3): only the hub's reusable builds, probes and scans the image a release must
now certify. It is adopted at `v1`, then by commit with the other callers (step 7 below). The version
guard and the OpenAPI checks stay vendored.

What changes for people: a published release cannot be edited. A mistake in a release is fixed
by the next version, never by moving its tag or replacing an asset.

## Tagging a release

A tag that misses is a version lost: the tag rule keeps it, and the fix is the next version. Three ways a tag
missed in November 2026:

| What happened                                | Example                                                                                                     | What stops it                                 |
|----------------------------------------------|-------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| The tag on a commit without the version bump | translator `v1.7.6-beta`: tagged before the bump was committed, pushed with it                              | the version gate, which then fails the run    |
| The tag on a commit whose CI is red          | translator `v1.7.7-beta`: tagged three minutes after Docker Build & Push failed on that commit              | the release's test job, which then fails      |
| A tag push that starts no run                | translator `v1.7.4-beta`, digital-convert `v1.4.3-beta`, keyword-extract `v1.6.3.-beta`; cause not recorded | nothing: the release silently does not happen |

GitHub creates no push event for tags when more than three are pushed at once, which `git push --tags` from a
checkout with stale local tags does without a word; the filters (`tags: ['v*']` in all six) and the pinned hub
commits were not the cause.

**The release pull request comes first.** A direct push to `test` runs no check, and the tagged commit must be one
whose checks passed, so the version bump (`CITATION.cff`, `para_config.txt`, `service/openapi.json`), the
`date-released` of the tag day and the release notes' source are one pull request into `test`, squash-merged once
its checks pass.

**Tag with [`scripts/tag_release.py`](../scripts/tag_release.py)**, from the tool checkout, once that pull request is
merged into `test` and its checks have passed:

```bash
python3 ../atrium-project/scripts/tag_release.py v1.7.8-beta            # --dry-run to only check
```

It refuses a malformed tag (`v1.6.3.-beta`), uncommitted changes, a HEAD that is not `origin/test`, a tag the
version gate would fail (the repository's own `check_version.py --require-tag`), a tag that exists on the remote,
and, with `gh`, a commit whose checks failed or are still going: the runs of the pull request merged as that
commit, and the commit's own runs (`v1.7.7-beta`; `--no-ci-check` skips that). It also refuses a HEAD that lacks a
change made on the default branch only, such as an admin's web edit: the release pull request would undo it
(§"Working under the branch rules"); make the change on `test` too, or pass `--allow-revert` to tag without it. A
tag that exists only locally was never pushed, so its version is unused: delete it with `git tag -d` and run again.
It then creates an annotated tag on HEAD and pushes that one ref. With `gh` it waits for the Release Bundle run of
the tag and prints its URL. When none appears within `--wait` seconds (90 by default), it dispatches the release
on the tag itself and waits again; `--no-dispatch` only prints the command.

**Then the release pull request into the default branch.** Once the Release Bundle run of the tag is green, run
[`scripts/release_pr.py`](../scripts/release_pr.py) from the tool checkout:

```bash
python3 ../atrium-project/scripts/release_pr.py v1.7.8-beta             # --dry-run to only check
python3 ../atrium-project/scripts/release_pr.py v1.7.8-beta --verify    # after the squash-merge
```

Every pull request is squash-merged, into the default branch too (decided 2026-12-03), so the default branch
(`main` in the hub and digital-convert, `vit` in page-classification, `master` in the other four) and `test` share no
history after the first release; a pull request from `test` would conflict on every line two releases touched. The
script does not open one from `test`. It cuts `release/<tag>` from the default branch with one commit whose tree is
the tag's (the working tree is not touched), pushes that branch alone and, with `gh`, opens the pull request: its diff
is exactly what the release changes, and its squash cannot conflict. `--verify` then checks that the default branch
holds the tag's tree. The hub has no version tags: `release_pr.py origin/test --branch release/<date>`. GitHub reads
`schedule:` triggers and `dependabot.yml` from the default branch, so they change with this pull request.

Because the tag's tree replaces the default branch's, the script refuses a release that would undo a change the
default branch holds and the tag does not: a file whose version there was never in the tag's history, made on the
default branch only or on `test` after the tag. It lists the files. Release a tag that holds them, or pass
`--allow-revert` to release without them; the pull request then lists what it undoes. It needs the full history:
a shallow clone is refused.

**Then the curated notes.** The Release Bundle run creates the release with the images it certifies and GitHub's
generated notes, the titles of the merged pull requests. The curated notes are the version's row in the tool's
`CONTRIBUTING.md`. An immutable release keeps its tag and assets fixed, but its title and notes stay editable, so add
them once the release is published, below the image list:

```bash
gh release view v1.7.8-beta --json body -q .body > notes.md     # the image list and the generated notes
$EDITOR notes.md                                                 # add the CONTRIBUTING row's text
gh release edit v1.7.8-beta --notes-file notes.md
```

**When a tag started no run**, dispatch the release on the tag: *Actions → Release Bundle → Run workflow*, with the
tag chosen under "Use workflow from", or `gh workflow run release.yml --ref <tag>`. On a tag ref that run **is** the
release, not a dry run: `release.yml`'s steps test `github.ref_type == 'tag'` and the reusable's probe and publish
jobs test `startsWith(github.ref, 'refs/tags/v')`. A dry run is a dispatch on a branch.

## Release-docs checklist

No check reads the versions written in the documentation, so the release pull request walks this list. The
release gate reads only the first item.

- **Gated:** `CITATION.cff` (`version`, `date-released`), the `para_config.txt` version and a re-exported
  `service/openapi.json`; keyword-extract's vocabulary sidecars too (`python3 vocab_build.py --from-flat --skos`).
- **The tool:** its `CONTRIBUTING.md` row, which becomes the curated notes; a README quick start's
  "`<version>` or later" only when the quick start needs the new release; sample outputs whose paradata name the
  version they were made with, made again or said to be older in their folder's README.
- **The hub, after the tags:** `_generators/repos.py` (`RELEASE`), the release tables of `docs_site/status.md` and
  `docs_site/pilot.md`, the `VERSION` of `docs/k8s_acceptance_runbook.md` and its examples, `docs_site/agent-skills.md`
  at the next skill-branch sync, and the workflow pages' provenance lines, read again at the tag.

## Working under the branch rules

- **One issue, one pull request.** The issue's dev-log updates (digest, plan, `DEVLOG.md`) ride in its pull request.
- **A maintainer's direct push to `test`** (a dev-log entry after a merge, a fix that cannot wait) is logged as a
  bypass. No workflow runs on a push and no `:test` image is built from it: the next pull request's checks and the
  next merge are the first to test and build it.
- **An admin's quick fix on the default branch** (a README typo, edited on the web: "Bypass rules and commit
  changes") is logged as a bypass and runs no check. Make the same change on `test` too, on the web there as well:
  the next release gives the default branch the tag's tree, and `tag_release.py` and `release_pr.py` refuse a
  release that would undo the fix.
- **Shared modules.** A change to the canonical files is a hub pull request; after it merges and `v1` moves, each
  tool's pull request carries the copies **and** the pin (step 7), because `para-drift` compares them at the pin.
- **A maintainer's own pull request** into `test` merges without an approval through the bypass: GitHub shows "Merge
  without waiting for requirements to be met (bypass rules)", which on `test` would skip red checks too, so wait for
  them. Into the default branch Maintain's bypass covers the release pull request's approval only; red checks
  block. Admin's covers both.
- **Dependabot** (security updates only, `target-branch: test`) opens pull requests a maintainer approves and merges.
- **Branches left over** (2026-11-30), for an admin to delete once their content is confirmed elsewhere: the
  translator's `main` (only the initial commit of 02-18), page-classification's `master` and `clip` (still listed in
  its workflows' `branches:`), digital-convert's `rollback-82` and `v2-beta-post`. `delete_branch_on_merge` (step 5)
  removes pull-request branches from then on.

## Research branches

Each tool repository has a `research` branch beside `test` and the default branch (motyc on atrium-keyword-extract#2,
4 December). `test` carries the production tool; `research` is `test` plus the experimental tools, data and
documentation that left it in the 2.1.0-beta research split. The tool's CONTRIBUTING says what its `research` holds.
The hub has no `research` branch: the Galaxy parts its split removed (the translator wrapper's ALTO mode and
`ATRIUM_classify_ocr_translate`) are kept at commit
[`0ba471d`](https://github.com/ufal/atrium-project/tree/0ba471dfb305c6fc035687923c138d2b57433bd5/galaxy).

- **No ruleset, no tags, no published images, no releases.** `scripts/release_trust.py` covers the default branch
  and `test` only (`BRANCHES`). A pull request into `research` runs the checks of `test`: the standard workflows list
  `research` in their `pull_request` branches, and the image is built, never published, since only a tag, a release
  or a merge into `test` publishes ([CI policy](ci_policy.md)).
- **Never merged into `test` or the default branch.** A result that becomes a durable decision is ported by its own
  pull request, from a branch cut from `test`.
- **`research` never tracks `test`.** Never merge or rebase `test` into it: either one replays the commit that split
  the tool, and that commit deletes the experimental files (found on 2026-12-06). Its upstream is `origin/research`,
  never `origin/test`. It takes the files `test` updated by name, once per tag release, from the tag, or from
  `test`'s tip when only issue logs followed the tag.

Every command below runs in a checkout with no uncommitted changes. Each block is chained with `&&`, so a step that
fails stops the rest.

**Creating `research`** before a split pull request merges, when the repository has none:

```bash
git fetch origin && git push origin origin/test:refs/heads/research
```

After the split merged, its first sync took by name only the files the split changed that `research` shares (the hub
pin, the re-vendored shared files, `CONTRIBUTING.md` and `agent_dev_logs`), as the split's pull request listed them.
All six tools had theirs in December 2026; each commit is named `research: sync from test <sha>`.

**At each tag release**, once the tag's Release Bundle run is green, `research` takes every file `test` added or
changed between the last sync and the tag whose `research` copy still equals the one at the last sync. The script
lists the other files, to merge by hand, and the files `test` removed, which `research` keeps. The sync is a pull
request from `research-sync`, cut from `origin/research`. Set `NEW` to the tag (or to `test`'s tip, as above):

```bash
git fetch origin --tags && git switch -C research-sync origin/research
```

`LAST` is the last word of the last sync's subject; a squash merge's ` (#N)` is dropped first. The commit it is read
from is printed: it must be the latest sync on `research`. A sync squash-merged under another subject is not found
(six of the seven on 2026-12-16), and `LAST` then comes out older without an error; set it by hand to the commit or tag
that sync took, as its pull request's title names it:

```bash
git log -1 --format='LAST read from %h %cs %s' --grep='^research: sync from '
LAST=$(git log -1 --format=%s --grep='^research: sync from ' | sed 's/ (#[0-9]*)$//' | awk '{print $NF}')
NEW=vX.Y.Z
git diff --no-renames --name-only -z --diff-filter=AM "$LAST" "$NEW" | while IFS= read -r -d '' f; do
  if git diff --quiet "$LAST" HEAD -- "$f"; then git checkout "$NEW" -- "$f"; else echo "merge by hand: $f"; fi
done
git diff --no-renames --name-only --diff-filter=D "$LAST" "$NEW" | sed 's/^/removed on test, kept here: /'
```

Merge the listed files by hand. A three-way merge against the last sync does most of it, and leaves conflict markers
where both sides changed the same lines. `git merge-file` takes its three versions as files: handed process
substitution (`<(git show …)`), it reads nothing, exits 0 and leaves the file as it was (found on 2026-12-16), so the
loop writes the last sync's and `test`'s copies to temporary files first. It merges every listed file and names the
ones to look at: conflicts, and a file the merge left as `research` had it, which is right only when `research`
already carries `test`'s change:

```bash
git diff --no-renames --name-only -z --diff-filter=AM "$LAST" "$NEW" | while IFS= read -r -d '' f; do
  git diff --quiet "$LAST" HEAD -- "$f" && continue
  base=$(mktemp) && other=$(mktemp) && git show "$NEW:$f" >"$other" || exit
  git show "$LAST:$f" >"$base" 2>/dev/null || : >"$base"  # added on both sides since the last sync
  git merge-file --diff3 -L research -L "$LAST" -L "$NEW" "$f" "$base" "$other"; rc=$?
  rm -f "$base" "$other"
  if [ "$rc" -gt 127 ]; then echo "merge failed: $f"
  elif [ "$rc" -gt 0 ]; then echo "conflicts ($rc): $f"
  elif git diff --quiet HEAD -- "$f"; then echo "unchanged by the merge, check it already has test's change: $f"
  fi
done
```

Keep `research`'s experimental content and take `test`'s changes. A block both sides added at different places comes
out twice: check the merged files for repeated sections and definitions (ruff's `F811`). Then commit; with a commit of
`test` as `NEW`, the subject names it `test <sha>`, as the first syncs did:

```bash
git commit -am "research: sync from $NEW"
```

This must print nothing, because no file of `research` may be deleted:

```bash
git diff --name-only --diff-filter=D origin/research research-sync
```

```bash
git push -u origin research-sync
```

Open the pull request from `research-sync` into `research`, list the files merged by hand and the files kept, and
squash-merge it once every check is green, with the sync commit's subject as the title.

## Order

1. **Land the hub**, then move `v1` to it (as for every hub change). Then land the tool
   repositories.
2. **Read the current state** — this is also the "before" evidence:

   ```bash
   python3 scripts/release_trust.py status
   ```

3. **Immutable releases, before the next tool release**, so that every release AMČR reviews from
   then on is immutable (report item 7 asks for this date). Done in all six on 2026-10-29; re-running is harmless:

   ```bash
   python3 scripts/release_trust.py immutable --dry-run   # read what will be sent
   python3 scripts/release_trust.py immutable
   ```

4. **Tag rules, the hub first** (it has none, so `doc-schema-v1` is unprotected). Two rulesets per repository: the
   release tags fixed for everyone (`v*` in the tool repositories, where the hand-made `Protect v* Tags` is updated in
   place and keeps its name; `doc-schema-v*` in the hub), and the tags only maintainers push (`v*`; in the hub `v1` and
   `doc-schema-v*`):

   ```bash
   python3 scripts/release_trust.py tag-rules --repo atrium-project --dry-run   # read what will be sent
   python3 scripts/release_trust.py tag-rules --repo atrium-project
   python3 scripts/release_trust.py tag-rules                                   # then all seven
   ```

   The hub's `v1` keeps moving with each hub change (§"Tag identity"), but only a maintainer moves it.

5. **Branch rules and merge settings.** First compare the required checks with what really runs on a pull request
   (`checks` marks each default with `*` and flags a default that did not run with `!`):

   ```bash
   python3 scripts/release_trust.py checks --repo atrium-nlp-enrich           # the last PR merged into test
   python3 scripts/release_trust.py branch-rules --repo atrium-nlp-enrich --repo atrium-digital-convert --dry-run
   python3 scripts/release_trust.py branch-rules --repo atrium-nlp-enrich --repo atrium-digital-convert
   python3 scripts/release_trust.py settings --repo atrium-nlp-enrich --repo atrium-digital-convert
   ```

   This writes five rulesets: no deletion and no force push, for anyone; the required checks on the default branch,
   which only the admins may bypass; the same checks on `test`, which the maintainers may bypass; `test` by a
   squash-merged pull request with one approval, or a maintainer's direct push; the default branch by the release
   pull request, squash-merged too, or an admin's direct push. Each repository's default checks are
   `REQUIRED_CHECKS` in the script: only checks that run on every pull request, need no secret and have no path
   filter (`--checks "a,b"` overrides them; `--checks ""` leaves them out).

   **Check two repositories first**: the maintainer who releases holds Maintain only in nlp-enrich and Admin in
   digital-convert, so one login reads both paths:

   ```bash
   python3 scripts/release_trust.py rules --repo atrium-nlp-enrich --branch test
   python3 scripts/release_trust.py status --repo atrium-nlp-enrich --repo atrium-digital-convert
   ```

   `rules` must list `deletion`, `non_fast_forward`, `required_status_checks(7)` and
   `pull_request(1 approval, squash)`; with `--branch master`, the same. `status`, read with that
   maintainer's `gh` login, must show `you: always` on `test`'s pull-request and checks rulesets, `you: pull_request`
   on the release pull-request ruleset, and `you: never` on the history ruleset and the default branch's checks in
   nlp-enrich; in digital-convert, `you: always` on the release pull-request ruleset and the default branch's checks
   too. The web UI (Settings → Rules) must name the roles Maintain and Repository admin. An admin who reads
   `you: never` on the default branch's rulesets holds admin rights some other way than the Repository admin role
   (an organisation owner, say): ask before adding the `OrganizationAdmin` actor.
   Then the other five:

   ```bash
   python3 scripts/release_trust.py branch-rules
   python3 scripts/release_trust.py settings
   ```

6. **Tag the releases.** The first immutable ones.
7. **Pin the reusable workflows** to the commit `v1` points to, in one sweep, and commit the
   callers in each tool repository:

   ```bash
   python3 scripts/pin_hub_reusables.py --sha "$(git rev-parse 'v1^{commit}')" --check   # what would change
   python3 scripts/pin_hub_reusables.py --sha "$(git rev-parse 'v1^{commit}')"
   ```

   `^{commit}` matters if `v1` is ever an annotated tag: its own SHA names the tag object, which
   `uses:` cannot run (the script refuses one).

   Every `uses: ufal/atrium-project/.github/workflows/<name>.reusable.yml@v1` becomes
   `@<sha>  # v1`, and the two reusables that read hub files (`para-drift`, `workflow-lint`) get
   `hub-ref: <sha>` too. Every step that runs a hub composite action
   (`ufal/atrium-project/.github/actions/<name>@v1`) gets the same `@<sha>  # v1`, so no step keeps
   following the moving tag; `--require-sha-pins` refuses an action left at `@v1` as well. The linter already accepts both forms and fails a caller whose pin and
   `hub-ref` differ, so a Dependabot bump that moves only one of them turns red.
8. **The pin is mandatory from the sweep on.** The sweep also writes `require-sha-pins: true`
   into each tool repository's workflow-lint caller, so that repository's lint refuses a hub
   reusable left at `@v1`. The input defaults to false and must stay so: the hub's own callers
   (`hub-self-check.yml`) call the reusables by path, with `hub-ref: ${{ github.sha }}`, and making
   the flag the reusable's default would fail them. From then on a hub change reaches a tool repository only through a reviewed pin move
   (the same script with a new `--sha`, or a Dependabot PR). A change to the canonical shared
   files moves the copies and the pin in the same tool commit: `para-drift` reads the canonical
   files at the pin ([`docker_gha.md`](docker_gha.md), "The procedure"; red in all six on
   2026-10-28 when only the copies moved).
9. **Post the evidence**: the `status` output, and `rules` for `test` and the default branch of one tool, on #40.

**Rolling back.** A ruleset that blocks work by mistake is switched off, not deleted, so its settings stay for the
fix: in the web UI (Settings → Rules → the ruleset → Enforcement status: Disabled), or

```bash
gh api --method PUT repos/ufal/<repo>/rulesets/<id> -f enforcement=disabled   # `status` prints each ruleset's #id
```

Re-running `branch-rules` or `tag-rules` sets it active again.

## Repository descriptions

The "About" box (description, homepage, topics) is what a visitor reads first, before the README. `about` writes
the texts kept in the script's `ABOUT` table: plain words for archive and library staff, the route of the contract
of 12 November (no ALTO in nlp-enrich or the translator), and topics such as `glam`, `archives` and
`digital-humanities`. It needs Maintain or Admin:

```bash
python3 scripts/release_trust.py about --dry-run
python3 scripts/release_trust.py about
```

## Reading the result

`status` prints, per repository, whether immutable releases are on, the merge settings (GitHub shows them to admins
only) and every ruleset with its target, enforcement, refs, rules and bypass, e.g. (read by a maintainer with
Maintain; GitHub shows the bypass list itself only to admins):

```text
ufal/atrium-translator: immutable releases on; merge settings not shown (admin only)
  ruleset 'Protect v* Tags' #<id> [tag, active] on refs/tags/v*: deletion, non_fast_forward, update; bypass: not shown; you: never
  ruleset 'ATRIUM tags only maintainers push (atrium-project#40)' #<id> [tag, active] on refs/tags/v*: creation, update, deletion, non_fast_forward; bypass: not shown; you: always
  ruleset 'ATRIUM branch history (atrium-project#40)' #<id> [branch, active] on ~DEFAULT_BRANCH, refs/heads/test: deletion, non_fast_forward; bypass: not shown; you: never
  ruleset 'ATRIUM required checks on the default branch (atrium-project#40)' #<id> [branch, active] on ~DEFAULT_BRANCH: required_status_checks(8); bypass: not shown; you: never
    check 'pre-commit / Lint' (app 15368)
    …
  ruleset 'ATRIUM required checks on test (atrium-project#40)' #<id> [branch, active] on refs/heads/test: required_status_checks(8); bypass: not shown; you: always
    …
  ruleset 'ATRIUM changes to test by pull request (atrium-project#40)' #<id> [branch, active] on refs/heads/test: pull_request(1 approval, squash); bypass: not shown; you: always
  ruleset 'ATRIUM release pull request into the default branch (atrium-project#40)' #<id> [branch, active] on ~DEFAULT_BRANCH: pull_request(1 approval, squash); bypass: not shown; you: pull_request
```

An admin reads the bypass lists, and `you: always` on the default branch's checks and release pull-request rulesets.
A token that may not read a setting (a GitHub App token, say) gets "not readable" for it and the rest still prints.
The script is idempotent: a ruleset is found by its name and updated in place, so re-running a
command after a change of mind replaces the ruleset rather than adding a second one.

## What the trust gate can read from a release

* **`openapi.json`** and its `.sha256`: the contract the activities are generated from (#32).
* **`.github/production-image.json`** at the tag: the first-party files the production image
  can run — its stage's code, the hub-canonical shared modules and any pinned copy of another
  repository's layer — checked by `tools/ci/image_closure.py` in every tool repository's CI.
  A diff review that covers *"only the files that go into the image we use"* (report item 7)
  can start from that list (plus the shared modules of `docs/templates/shared/MANIFEST.json`).
* **The image** itself: `docker-tool.reusable.yml` fails a probed image that has a forbidden
  distribution installed (PyMuPDF by default) before it is published.
