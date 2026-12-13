# ATRIUM GitHub Actions Strategy & Integration Report

> **Status:** current-state reference for the ATRIUM GitHub Actions automation: what is deployed, what
> conventions hold, and what the version floor is. Cited from all six tool repositories.
> **Scope:** `atrium-page-classification`, `atrium-ocr-postprocess`, `atrium-digital-convert`, `atrium-nlp-enrich`,
> `atrium-keyword-extract`, `atrium-translator`, and `atrium-project` (reusables and templates). Where a
> section describes a workflow in a predecessor repository (`atrium-alto-postprocess`, `atrium-llm-enrich`,
> archived since 2026-10-19), it names it as it was then.
>
> **The rules** — when CI runs (pull requests and releases), what a green or skipped result must mean,
> release semantics, and the checklist for a new check — are in [`ci_policy.md`](ci_policy.md), with a map
> of what each check proves. The forward plan of July–September 2026, now closed, is
> [`docker_gha_roadmap.md`](docker_gha_roadmap.md); its finding codes (E7, H6, …) are cited below.

## 1. Current Deployment Status: Developed Workflows

The baseline CI/CD infrastructure has been distributed and localized across the six tool
repositories. Standardized configuration files (`ruff.toml`, `.coveragerc`, `dependabot.yml`,
`.pre-commit-config.yaml`) are present in every repository, ensuring localized control over quality
thresholds.

### Standardized Baselines (Active in All Repositories)

* **When CI runs:** on pull requests and releases only ([`ci_policy.md`](ci_policy.md), "The rule"). No
workflow runs on a branch push, and the only schedules are the weekly CodeQL and image scans.
* **Automated Testing:** Fast suites run via `pytest -m "not slow"` with coverage reporting on every pull request.
* **Code Linting:** pre-commit runs in CI in every repo and is **blocking** — settled 2026-07-30. The
advisory `ruff check .` that `docker-tool.reusable.yml` used to run beside it is gone (roadmap **E7**).
* **Dependency Management:** Dependabot opens **security updates only**: every `dependabot.yml` sets
`open-pull-requests-limit: 0`, which stops routine version updates and leaves security updates alone (the
repository setting "Dependabot security updates" must be on). The `docker` and `pre-commit` ecosystems are
not configured in the tool repos (roadmap **H6**, retired for now in roadmap §10). The Dockerfiles'
`apt-get upgrade` layer is what keeps a floating `python:3.11-slim` patchable (§3).
* **Docker Operations:** Docker build smoke tests (and the opt-in container probe, §3.4) run on pull
requests and version tags. Builds and pushes to the GitHub Container Registry (GHCR) run on version tags
(`v*`, through `release.yml`) and **when a pull request is merged into `test`** (its `closed` event): the
reusable checks out the merge commit and publishes the moving `:test` channel (§3.2), so CI can exercise an
image built from the integration branch before a release. An unmerged close runs nothing.
* **Health & lifecycle (issue #55):** every `-api` image declares `HEALTHCHECK`/`STOPSIGNAL` and every
service handles `SIGTERM` with a bounded, in-flight-aware drain. `probe-targets` opts a Dockerfile stage
into a real `docker run` + healthcheck-wait + `/health`/`/ready` + `SIGTERM` smoke on every pull request. See §3.4.
* **Version Syncing:** `CITATION.cff` files are synced with internal `para_config` versions across the board.
* **Paradata Drift Guard:** Every repo calls `para-drift.reusable.yml` (pinned by commit) to diff its local canonical shared
files against the hub copies. Parity currently holds byte-identically in all six repos. Note this enforces
that the copies are *identical*, not that they are *correct* — the largest canonicals have no tests
(roadmap **E9**).

### Reusable Templates (`atrium-project`)

Eight reusable workflows are live (`docker-tool`, `security`, `para-drift`, `api-contract`, `codeql`,
`pre-commit`, `workflow-lint`, `skill-validate`); the tool repositories call them by commit, and the hub
calls its own by path:

* **Docker Tool** (`docker-tool.reusable.yml`) — environment setup, linting, testing with coverage,
multi-target Docker builds, GHCR publish, and the post-publish container scan. Every `probe-targets` image
is also checked for forbidden packages before it is published (#72): `forbidden-distributions` (default
`["pymupdf"]`, AGPL) and `forbidden-modules` (default `[]`). Publishing waits for the container probe; with `release-gate: true` a
failed probe publishes nothing, and on a tag the `images` job hands the caller the promoted digests as
`images-json` (#81; [`ci_policy.md`](ci_policy.md), Releases).
* **Security** (`security.reusable.yml`) — version consistency check plus the weekly Trivy re-scan of the
published image (one of the two allowed schedules).
* **Paradata Drift** (`para-drift.reusable.yml`) — canonical shared-file parity diff. Reads the canonical
files via a `hub-ref` input (default `v1`) rather than a hardcoded branch. Its `vendored-parity` job (#72)
does the same for a layer one tool owns and another vendors: with `vendored-from: <owner repos>` it checks
each owner out beside the caller at the commit the caller's `tests/test_vendored_*_parity.py` adopted
(`ADOPTED["commit"]`, read by `tools/ci/vendored_pins.py`) and runs those tests, failing on any skip; the
files the owner has changed since, at `vendored-ref` (default `test`), go to the job summary as advice (#82).
digital-convert runs it against nlp-enrich's TEITOK reader and ocr-postprocess's document reader.
* **API Meta-Contract** (`api-contract.reusable.yml`) — the §4.1 service contract test.
* **CodeQL** (`codeql.reusable.yml`) — Python, `build-mode: none`, on pull requests and weekly. The caller
supplies the schedule (`on:` can only be declared by the caller) and **must** grant `security-events: write`.
A caller may pass `config-file`, a CodeQL configuration in its own repository, to exclude a query that flags
what the tool does by design; the file states the reason (the translator excludes `py/xpath-injection`: the
caller's XPath list is its API).
* **pre-commit** (`pre-commit.reusable.yml`) — blocking, with the hook-environment cache. The repo's own
`.pre-commit-config.yaml` and `ruff.toml` still decide what runs.
* **Workflow Policy Lint** (`workflow-lint.reusable.yml`) — runs the hub's `tools/ci/workflow_lint.py`
against the caller's tree: parse, write-scoped SHA pins, caller/callee permissions and inputs, hub refs
(`@v1`, or since #72 a commit of it with a matching `hub-ref`), `timeout-minutes`, `concurrency`, a
`permissions:` block on every job of a workflow with none at the top, the action-version floor (§2), the
compose rule (§3.5, round 5, #69), release assets attached before publishing (#72) and, with
`--event-driven`, the triggers (no branch push, no schedule outside the security scans). A second
step, `tools/ci/image_closure.py`, checks the production image's first-party files against the repo's
`.github/production-image.json` ([`k8s_deployment.md`](k8s_deployment.md#which-image-to-deploy--one-production-image-per-stage-72)).
It has no published caller example, so its own caller shape is not policy-linted (roadmap **E4**).
* **Skill Branch Validation** (`skill-validate.reusable.yml`) — for `agent-skill` branches; no
default-branch callers.
* **Dependabot / GPU Inference / Fresh-environment Smoke / Release:** caller examples in
`docs/templates/workflows/`, localized per repo. These are **not** reusables — see §5.

> The CodeQL and pre-commit reusables replaced ten near-identical local workflows (431 lines) on
> 2026-07-30 (#18, T3). Their only real differences were an arbitrary weekly cron and whether the
> pre-commit cache was present. They were deferred until the pins were on `@v1`, because collapsing them
> while callers still pointed at a mutable branch would have raised coupling from 20 refs to 30.

> **Ref-pin convention: two channels** (history; superseded by the commit pins below).
>
> | Channel     | Who uses it                                                  | Mutability                                       |
> |-------------|--------------------------------------------------------------|--------------------------------------------------|
> | **`@v1`**   | every caller in every tool repo until the 10-25 commit pins  | moving **major tag**; only a maintainer moves it |
> | **`@test`** | pre-release validation of a hub change, before `v1` is moved | branch — moves on every merge                    |
>
> Callers previously pinned `@test` directly, so **every merge to the hub's integration branch changed
> what all five repos executed, immediately**. Once `test` became the default branch that meant landing
> straight on production. The Wave B permission change is the concrete demonstration: one hub-side edit
> put `docker.yml` into `startup_failure` in all five repos at once.
>
> `@v1` keeps the "one edit updates all" property the architecture exists for — you still ship a hub fix
> centrally, by moving the tag — while removing the per-merge mutability. Exact tags (`v0.1.0`, …) stay
> as the audit record of what `v1` pointed at over time.
>
> **Moving `v1`:** land the hub change on `main`, validate it via a caller temporarily pinned `@test`,
> then `git tag -f v1 <sha> && git push -f origin v1`. Callers need no edit.
>
> **The trade-off, stated plainly** (superseded by the commit pins below since the sweep of 2026-10-25;
> the `v1.x.y` record it asks for was never kept, and the pins make it unnecessary):
> `v1` is a **force-pushable tag**, and `workflow_lint.py`'s
> `WRITE_SCOPED` allowlist deliberately exempts reusable-workflow refs from the SHA-pin rule. So the
> ecosystem's single largest dependency is also its least-pinned one. This is accepted — pinning callers to
> SHAs would destroy the property the architecture exists for — but it carries two obligations: **`v1` moves
> only to a commit that passed `Hub Self-Check`**, and **every move is also recorded as an immutable
> `v1.x.y` tag** so there is an audit trail.
>
> **Commit pins (#72, #40).** AMČR's production gate needs a hub change to reach a tool repository only
> through a reviewed change, so the trade-off above is closed: since 2026-10-25 all six are pinned, and
> `--require-sha-pins` fails any caller left at `@v1`. The linter accepts `@<40-char sha>  # v1`, and fails
> a pinned caller whose `hub-ref` differs from its pin; `scripts/pin_hub_reusables.py --sha <v1 commit>`
> moves every caller of the six repos in one sweep, so a hub fix still ships centrally — as one scripted
> pin move instead of a tag move. Order and settings: [`release_trust.md`](release_trust.md).
>
> `para-drift.reusable.yml` also reads the canonical `docs/templates/shared/*` files via its
> **`hub-ref`** input (default `v1`). Keep it in step with the ref the workflow is called at — a caller
> on `@test` should pass `hub-ref: test`, or it compares against the wrong generation of templates.

#### Re-vendoring the canonical files: the copies and their pin move in one commit

`para-drift` reads the canonical files at the caller's `hub-ref`. Since 2026-10-25 every tool caller is
pinned to a hub commit and passes that commit as `hub-ref`
([`release_trust.md`](release_trust.md)), so a tool's copies are compared with the hub **at its pin**: not
at `v1`, and not at the hub checkout they were copied from. Copies newer than their pin fail, in every
repo and on every branch. On 2026-10-28 `atrium_rocrate.py` and its test were re-vendored from
`5a996d3` (= `v1`) into all six while every caller still read `18f0668`, and `para-drift` went red in all
six (atrium-project#72).

**The procedure (issue #10 G4, revised for the pins on 2026-10-28):**

1. Edit the canonical file(s) under `docs/templates/shared/` on the hub, in a pull request, and merge it
   into `test` and `main`.
2. Move `v1` to that commit. In the pinned repos this changes nothing yet.
3. Refresh the hub checkout's tags first: `git fetch origin --tags --force`. A clone that fetched the old `v1` keeps
   it without `--force`, and the pins would name the old commit. Then, in each tool repo, make **one commit** with
   the copies and the pins: `scripts/revendor_shared.sh` writes the copies, and
   `python3 scripts/pin_hub_reusables.py --sha "$(git rev-parse 'v1^{commit}')"` moves the pins.
   `revendor_shared.sh` checks the pins as well (`pin_hub_reusables.py --print-pins`): it exits 1 while
   a tool's pin carries other canonical files than the hub checkout, and prints the sweep command.
4. Open the six pull requests. Each is green on its own, so there is no window to keep closed.

**Before the pins** (until 2026-10-25), callers read `hub-ref: v1`, so moving `v1` changed what all six
repos had to contain at the instant the tag moved. On 2026-08-03/04 the *same commit SHA* failed
`para-drift`'s `atrium_document.py` parity step on `test` and passed on the default branch minutes later,
in two repos independently: alto-postprocess `ea6f0b3` (fail 13:23:36Z, pass 13:29:22Z) and translator
`5ea50da` (fail 13:23:06Z, pass 13:30:11Z), because `v1` was repointed to `ba7a264` at 13:24:58Z,
between each pair. A caller still at `@v1` (the hub's own) keeps that older order: re-vendor, land the
copies, and only then move `v1`.

To validate a hub change against real callers before it is on `v1`, pin **one** caller to that commit
(with the same `hub-ref`), rather than moving `v1`.

### Localized Repository Workflows

Every tool repository has `api-contract.yml`, `codeql.yml`, `docker.yml`, `para-drift.yml`, `pre-commit.yml`,
`release.yml`, `scheduled-smoke.yml` (the fresh-environment suite, by dispatch), `security.yml` and
`workflow-lint.yml`. What differs:

| Repository          | Image targets (probed)       | Also                                                                                                                                                              | Notes                                                                                                                                                 |
|---------------------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| page-classification | `base`, `api` (`api`)        | `gpu-inference.yml` (dispatch, no runner yet)                                                                                                                     | `para-config-path: setup/para_config.txt`; `vit`/`clip` branches in the triggers; an AST bundle-closure check in `release.yml`                        |
| ocr-postprocess     | `base`, `api` (`api`)        | —                                                                                                                                                                 | `para-config-path: setup/para_config.txt`; a bundle-closure check in `release.yml`; `tests/test_gpu_concurrency.py` simulates the GPU worker on a CPU |
| digital-convert     | `digital`, `api` (`api`)     | —                                                                                                                                                                 | `base` is not published; `vendored-parity` against nlp-enrich's TEITOK reader and ocr-postprocess's document reader                                   |
| nlp-enrich          | `base`, `api` (`api`)        | `lindat-daily.yml` (the LINDAT check, dispatch), `teitok-schema.yml`, `shellcheck.yml` (pull requests)                                                            | the only shellcheck workflow in the ecosystem                                                                                                         |
| keyword-extract     | `base`, `api` (`api`); `llm` | `controlled-live.yml` (pull requests touching its files, dispatch), `vocab-drift.yml` (pull requests), `vocab-refresh.yml` (dispatch), `llm-image.yml` (dispatch) | `vendored-parity` against nlp-enrich                                                                                                                  |
| translator          | `base`, `api` (`api`); `ct2` | `integration.yml` (pull requests; live LINDAT by dispatch), `lindat-daily.yml` (the LINDAT check, dispatch)                                                       | CPU-only, no GPU lane by design; `tests/test_release_bundle.py` checks its bundle                                                                     |

A target after the semicolon is built locally and never published: keyword-extract's `llm` (the controlled kind on
local weights, `llm_run.py`; compose `kw-llm`, checked by `llm-image.yml` on dispatch) and the translator's `ct2` (the
service with the CTranslate2 backend; compose `translator-ct2`). Both came back from the `research` branches before the
2.1.0-beta tags ([#77](https://github.com/ufal/atrium-project/issues/77)).

### The OpenAPI release asset (atrium-project#32 round 2)

Every tool release attaches the service's OpenAPI document — `openapi.json` (the committed
`service/openapi.json`, `info.version` stamped with the release version) and
`openapi.json.sha256` — and compares it with the previous release before publishing
(`agent_skill_strategy.md` §4.8). The steps sit in each repo's own `release.yml`, after the
bundle is built and before `softprops/action-gh-release`, and run the vendored
`atrium_openapi.py` (stdlib only; no cross-repo `uses:` in a release gate, roadmap §3.3):

1. `pip install -r requirements-test.txt` and `atrium_openapi.py check --app <module>:app`
   (page-classification adds `--prepare tests.openapi_contract_data:prepare`, which stubs the
   torch-bound model manager) — the committed spec is what the tag's code generates;
2. `GOTOOLCHAIN=auto go install github.com/oasdiff/oasdiff@v1.32.1`;
3. `stamp` → `baseline` (the highest release below the tag carrying the asset; none is the
   bootstrap; an API error fails) → `compare --require-oasdiff` — a breaking change fails unless
   the major version went up (0.x → 1.0), and a removed reason code always fails;
4. the two assets go into the same `files:` list as the bundle (an immutable release refuses
   later uploads, #40; `workflow_lint.py` fails a later upload, #72).

`workflow_dispatch` is each release's dry run: the version guard compares CITATION.cff with
`para_config.txt` only, every OpenAPI step runs against the latest release, and the publishing
step is skipped (`if: github.ref_type == 'tag'`). The bundles of ocr-postprocess,
page-classification and the translator also ship `atrium_openapi.py`, which
`service/atrium_service.py` imports to finish and digest the spec. `docker-build-smoke` checks
that the image serves the committed spec and reports its digest as `/info` `openapi_sha256`.

---

## 2. Version floor and action pinning

Action versions match the Node-24 baseline (`FORCE_JAVASCRIPT_ACTIONS_TO_NODE24`). The current floor:

`checkout@v7`, `setup-python@v7`, `cache@v6`, `upload-artifact@v7`, `github-script@v9`,
`codecov-action@v7`, `codeql-action@v4` (v3 deprecates Dec 2026), `gh-release@v3`, docker actions at
`login@v4` / `metadata@v6` / `buildx@v4` / `build-push@v7`, `trivy-action@v0.36.0`.

**Write-scoped actions are SHA-pinned** with a `# vX` comment that the linter verifies resolves to the
pinned SHA — including correct handling of annotated tags, where `refs/tags/v3` names the tag object rather
than the commit. The gate set is `softprops/action-gh-release`, `peter-evans/create-pull-request`,
`docker/build-push-action`, `aquasecurity/trivy-action`.

**The floor is enforced** (round 5, #69): `workflow_lint.py`'s `ACTION_FLOOR` table mirrors the list above
(the non-write-scoped majors; the four write-scoped actions are held by the SHA-pin check), and
`check_action_floor` fails a `uses: …@vN` below it. It walks parsed `uses:` values, so a comment quoting an
old pin is not a finding. Every hub workflow and caller template is at the floor — the last two below it,
the `gpu-inference` and `scheduled-smoke` caller examples, were raised in the same round. **Raise the table
and this paragraph together.**

---

## 3. Container and image conventions

> **Reference Dockerfile: [`docs/templates/Dockerfile`](templates/Dockerfile).** The shape every tool
> repo's `Dockerfile` follows — provenance ARGs, the build-time security-patch layer, the non-root
> `atrium` user at uid 10001, and the `api` stage's `EXPOSE`/`STOPSIGNAL`/`ENV PORT`/`ENTRYPOINT`/
> `HEALTHCHECK` block. It is a template, **not** a para-drift canonical file: the five real Dockerfiles
> differ in stage count, apt packages and torch index, so holding them byte-identical would be a lie.
>
> Since round 5 (#69) it also carries the **arbitrary-UID user block** the five real Dockerfiles use: the
> paths the image writes are owned `atrium:0` and group-writable (`chmod -R g=u`), and `HOME=/home/atrium`
> is set explicitly, so a container started as any uid with group 0 (compose's
> `user: "${ATRIUM_UID:-10001}:0"`, §3.5) can use them. The default runtime, uid 10001 as the owner, is
> unchanged.
>
> It is still a *tested* template, which is the point. `docs/templates/shared/test_dockerfile_security_layer.py`
> (canonical file #17) is vendored into all six repos' `tests/` and also runs against this template from
> `hub-self-check.yml`'s "Run canonical shared-module tests" step — where its `REPO_ROOT` resolves to
> `docs/templates/`. So the same five assertions guard the template and the five real files, and a change
> here that a tool repo could not copy fails in the hub first.

### 3.1 Image names

`docker-tool.reusable.yml` publishes with a **repo-name suffix** per build target:

```
ghcr.io/ufal/atrium-<tool>                  # the `base` target
ghcr.io/ufal/atrium-<tool>-<target>         # every other target, e.g. -api, -llm, -remote
```

Every compose file in the five repos uses exactly these names, tagged `${ATRIUM_VERSION:-dev}` (roadmap
**B2**, fixed in round 5 — until then four repos asked for a *tag* suffix, `…:<ver>-api`, that no build
publishes). An image built only locally takes a bare local name and `pull_policy: build` (alto's GPU overlay,
llm's `digital-docling`). The linter holds all of this (§3.5).

### 3.2 Tag channels

| Channel       | Published on                                      | Meaning                                                          |
|---------------|---------------------------------------------------|------------------------------------------------------------------|
| `<semver>`    | `v*` tag, after the release gate                  | the immutable release — **without** the tag's `v` (`1.7.3-beta`) |
| `latest`      | `v*` tag, after the release gate                  | most recent release                                              |
| `test`        | a pull request merged into `test`, after the scan | the integration branch's HEAD; moves on every merge; not gated   |
| `sha-<short>` | every `build-and-push` run                        | exact commit; the only tag a gated-out release gets              |

`ATRIUM_RUNNER_IMAGE`, the image paradata records (and #67 R2's `CreateAction.instrument`), is taken from
the same metadata step: the semver on a tag, `test` on a merge into `test`, `sha-<short>` otherwise (roadmap
**B3**, fixed in round 5; it used to be `github.ref_name`, `v1.7.3-beta`, a tag GHCR never carried). The
compose side is `ATRIUM_VERSION`: set it to the release **without** the `v`. `ATRIUM_RUNNER_REF` stays the
git ref, `v` included.

Both hub e2e lanes take an `image-tag` input (`latest` for a dispatch by default; `test` on a hub pull
request, for what is about to be released). The `:edge` channel roadmap **W3** proposed is retired: `:test`
is the HEAD channel.

### 3.3 Container scanning

Two Trivy paths, with **different policies** — worth stating precisely, because "Trivy is report-only" is
not true:

| Path                    | Where                                           | Severity                      | `exit-code` | Effect                      |
|-------------------------|-------------------------------------------------|-------------------------------|-------------|-----------------------------|
| Post-publish SARIF scan | inside `build-and-push`, by immutable digest    | `CRITICAL,HIGH`               | `"0"`       | reports to the Security tab |
| **Release gate**        | inside `build-and-push`, tags only, by digest   | `CRITICAL` + `ignore-unfixed` | **`"1"`**   | **fails the release**       |
| Weekly re-scan          | `security.reusable.yml`, schedule/dispatch only | `CRITICAL,HIGH`               | `"0"`       | reports only                |

The release gate is deliberately narrowed three ways — tags only, CRITICAL only, fixable only — so an
unpatchable CVE cannot wedge a release, and it runs *after* the SARIF upload so findings are recorded even
when it blocks. **HIGH and unfixable-CRITICAL have no policy yet** (roadmap **H7**).

`security.reusable.yml` gates its scan job on `schedule || workflow_dispatch`. `atrium-translator` and
`atrium-page-classification` do not declare `workflow_dispatch`, so **their weekly schedule is the only way to
run a scan at all** (roadmap **E10**).

### 3.4 Runtime health and shutdown conventions (issue #55)

Landed 2026-09: every `-api` image now declares `HEALTHCHECK` + `STOPSIGNAL`, and every service composes a
graceful-shutdown lifecycle around its existing FastAPI `lifespan`. This closes roadmap **H10** and W6's
acceptance for it.

**The probe contract, identical across all five services** (`docs/templates/shared/atrium_service.py`):

| Route                   | Answers                                                                                 | Docker `HEALTHCHECK` target                  | Kubernetes probe                                                     |
|-------------------------|-----------------------------------------------------------------------------------------|----------------------------------------------|----------------------------------------------------------------------|
| `GET /health`           | liveness — 200 always, **including while draining**                                     | yes (`docs/templates/shared/healthcheck.py`) | `livenessProbe`                                                      |
| `GET /health?deep=true` | deep liveness — runs the service's own dependency check; 503 while draining or degraded | —                                            | — (deliberately not wired to any K8s probe; see `k8s_deployment.md`) |
| `GET /ready`            | readiness — 503 until warm, 200 while serving, 503 the instant `SIGTERM` arrives        | —                                            | `readinessProbe`, `startupProbe`                                     |

**`HEALTHCHECK` is a Docker/Compose/Podman mechanism only — Kubernetes never reads it.** The kubelet
reads `livenessProbe`/`readinessProbe`/`startupProbe` from the pod spec. Issue #55 was opened on the
premise that `HEALTHCHECK` makes `/health` visible to a K8s liveness probe; it does not. The Kubernetes
half of this convention is a **reference manifest**, not a Dockerfile directive — see
[`k8s_deployment.md`](k8s_deployment.md) and [`templates/k8s/atrium-service.deployment.yaml`](templates/k8s/atrium-service.deployment.yaml).

**Graceful shutdown** (`serve_lifecycle`, same file): installs a `SIGTERM`/`SIGINT` handler that flips
`/ready` to 503 and then **chains to** whatever handler was previously registered — verified empirically
against a real uvicorn 0.52 subprocess that the "previous" handler this captures is always uvicorn's own
`Server.handle_exit`, so its own graceful HTTP drain keeps working. On shutdown, additionally waits (bounded)
for in-flight requests and any task registered via `ServiceState.track()` to finish — the mechanism that
stops a rolling restart from killing nlp-enrich's background job queue mid-run, which a request-count alone
cannot do (a job-submission request returns immediately; the job keeps running after).

**Verified in CI, not just claimed**: `docker-tool.reusable.yml`'s `docker-build-smoke` job, opt-in per
Dockerfile stage via the new `probe-targets` input, `docker run`s the built image, waits for Docker's own
`HEALTHCHECK` to report `healthy`, curls `/health` and `/ready` over the published port, then `docker stop`s
it (sending `SIGTERM`) and asserts a clean exit inside the grace period. Before this, no Dockerfile
`ENTRYPOINT` in any of the five repos was ever exercised anywhere in CI (roadmap **B9**).

A **second** start follows it (atrium-project#58), deliberately shorter: the same image with
`-e PORT=9000 -p 18080:9000`, waited to `healthy` and curled once. Reaching `healthy` is the whole
assertion, because Docker runs the image's `HEALTHCHECK` *inside* the container with the container's
environment and the probe body (`service/healthcheck.py`) builds its URL from `$PORT` — so one status
transition proves the listener moved **and** that the in-container probe found it there. Until #58 the
four non-alto services ignored `$PORT` while `healthcheck.py` honoured it, so this exact start reported
unhealthy forever. The default-port probe above is left untouched on purpose: it is what proves the
reference manifest and every probe in it still work unchanged. Note a regression surfaces here as a
~5.5-minute **timeout**, not an immediate error — the listener is simply not where the probe looks.

It runs on pull requests (a merged one included, on its merge commit, before `:test` is published) and
on `v*` tags. A probe on the integration branch matters: in 2026-09 alto-postprocess added its `api` stage
by a direct push, so the probe never started that image until a fork PR weeks later found the `ENTRYPOINT`
dying at import. With changes arriving by pull request only, every image the integration branch publishes
has been probed first.

**Its two budgets are derived from the `HEALTHCHECK` convention below, not chosen.** The healthy wait is
330s because Docker only declares a container *unhealthy* after `retries` consecutive failures past the
start period — `--start-period=180s` + 3 × `--interval=30s` = 270s, plus one interval of slack. A shorter
budget (240s was the original) clears the healthy path at 210s but expires before the unhealthy verdict, so
a genuinely broken container is reported as an ambiguous timeout. The `docker stop` budget is 30s because
it must exceed the shutdown budget the service is *entitled* to: `GRACEFUL_SHUTDOWN_S=20` plus a drain
defaulting to 25s. `--time 15` sent `SIGKILL` before uvicorn's own deadline, so a service that actually
used its drain window would exit 137 and fail the probe for behaving correctly — it passed only because the
probe sends no requests, which is the case it is not testing. **Change the Dockerfile convention and these
two numbers move with it.**

**A container's own exit code after a handled `SIGTERM` is 143 (128+15), not 0.** uvicorn's
`capture_signals()` deliberately re-raises the captured signal after a graceful shutdown completes, so a
supervisor sees the same status a process that never caught the signal would show. Do not read exit 143 as
a crash — for these images it is the expected signature of a clean, handled stop.

### 3.5 Compose conventions (round 5, #69)

What every tool repo's compose files do, held by `workflow_lint.py`'s `check_compose` in all five repos
(it resolves `extends:` and merges an overlay onto its base file, as compose does):

- **Names.** A `ghcr.io/…` `image:` is one `docker.yml` publishes (`image-name` + `build-targets`, §3.1),
  tagged exactly `${ATRIUM_VERSION:-dev}`. A local-only image has a bare name and `pull_policy: build`.
- **Provenance.** Where a service sets `ATRIUM_RUNNER_IMAGE` (build arg or environment), it equals the
  service's own `image:`, so paradata names the image that ran.
- **`./data`.** Each bind source under `data/` is committed (`data/.gitkeep`; pc also `data/output/.gitkeep`)
  and git-ignored otherwise, so a clone owns it. A service that mounts it runs as
  `user: "${ATRIUM_UID:-10001}:0"`: on Linux the operator puts their uid in `.env` once
  (`echo "ATRIUM_UID=$(id -u)" >> .env`; compose does not run `$(...)` itself), and the container writes
  `./data` as the host user; Docker Desktop needs nothing. The group-0 half is what lets
  that uid use the image's own paths (§3). A named volume created by an older image is writable by uid 10001
  only: recreate it once (`docker compose down -v`) after setting `ATRIUM_UID`.

---

## 4. Allowed schedules

Since the CI agreement of 11 November 2026 ([`ci_policy.md`](ci_policy.md), "The rule"), the only scheduled
runs are the weekly security scans. Every other lane that used to run on a timer runs by
`workflow_dispatch`, and `workflow_lint.py --event-driven` refuses a new schedule elsewhere.

| Slot (UTC)   | Jobs                                                                             |
|--------------|----------------------------------------------------------------------------------|
| `0 0 * * 1`  | translator security                                                              |
| `0 3 * * 1`  | page-classification security                                                     |
| `0 5 * * 1`  | ocr-postprocess CodeQL, nlp-enrich, keyword-extract and digital-convert security |
| `15 5 * * 1` | digital-convert CodeQL, hub CodeQL                                               |
| `30 5 * * 1` | nlp-enrich and keyword-extract CodeQL                                            |
| `45 5 * * 1` | page-classification CodeQL                                                       |
| `0 6 * * 1`  | translator CodeQL, ocr-postprocess security                                      |

Most land on Monday morning; a collision costs queue time, not a result. The cron table of 29 September 2026,
with the smoke, e2e, vocabulary and site schedules that were removed, is in roadmap §2.4 and
[`decisions/e2e-lanes.md`](decisions/e2e-lanes.md).

---

## 5. What is *not* yet centralized

Four workflow families remain per-repo, with **no hub reusable** — and that is now a decision, not a
backlog: roadmap **W4** was retired in round 5 (roadmap §10), each with what would reopen it.

| Family                | Lines (2026-09-29) | Repos | Why it stays per repo                                                                                                                                                                   |
|-----------------------|--------------------|-------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `release.yml`         | 970                | 5     | A release gate must not depend on a cross-repo `uses:` resolving at tag-push time (roadmap §3.3); since #32 round 2 each also carries its OpenAPI gate. Every bundle is closure-checked |
| `scheduled-smoke.yml` | 489                | 6     | The per-repo semantics are accepted (whole suite, or `-m slow`, per repo); run by dispatch only; reopen at the next divergence nobody chose                                             |
| `gpu-inference.yml`   | 204                | 2     | Waits with the GPU runner (#40); no test needs a GPU today. page-classification has one (keyword-extract's, to 2.0.2-beta)                                                              |
| `shellcheck.yml`      | 33                 | 1     | nlp-enrich only, double coverage with its pre-commit hook, harmless. page-classification's hook now covers all eight of its scripts                                                     |

The hub also ships **no Dockerfile and no compose file** for the chain: per the 2026-06-12 decision, no
umbrella wrapper is needed. (The July review's planned `compose/docker-compose.pipeline.yml` was never made.)

---

## 6. The Workflow Menu (Reference)

All ready-to-commit templates live in `docs/templates/workflows/`.

| Workflow                    | What it does                                                                                                                                        | Deployment state                                                                                              | Lives as        |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|-----------------|
| **Docker Tool**             | Test + coverage + multi-target GHCR publish + scan + opt-in container health/`SIGTERM` smoke (issue #55) + forbidden-package probe (#72).           | All 6 repos (→ `docker-tool.reusable.yml@sha`); `:test` on a merge into `test`.                               | Reusable Bundle |
| **Security**                | Version check + weekly Trivy re-scan.                                                                                                               | All 6 repos (→ `security.reusable.yml@sha`). No dispatch in TR/PC.                                            | Reusable Bundle |
| **Paradata Drift**          | Canonical shared-file parity diff vs hub; `vendored-parity` vs the owning tool repo (#72).                                                          | All 6 repos; digital-convert also against nlp-enrich and ocr-postprocess, keyword-extract against nlp-enrich. | Reusable Bundle |
| **CodeQL**                  | Static security/quality analysis for Python; on pull requests and weekly.                                                                           | All 6 repos (→ `codeql.reusable.yml@sha`).                                                                    | Reusable Bundle |
| **pre-commit**              | Ruff + ShellCheck + whitespace, **blocking**.                                                                                                       | All 6 repos (→ `pre-commit.reusable.yml@sha`).                                                                | Reusable Bundle |
| **API Meta-Contract**       | §4.1 service contract test; the committed spec (#32 r2).                                                                                            | All 6 repos (→ `api-contract.reusable.yml@sha`); `openapi-compat` job vs the latest release.                  | Reusable Bundle |
| **Workflow Policy Lint**    | Pins, `secrets:`, permissions, caller shape, action floor, triggers, compose names/`./data` (§3.5), release assets, production-image closure (#72). | All 6 repos + hub. No caller example published.                                                               | Reusable Bundle |
| **Skill Validation**        | `agent-skill` branch contract checks.                                                                                                               | On the six `agent-skill` branches only.                                                                       | Reusable Bundle |
| **E2E Pipeline Smoke**      | Threads one record through the stages from an ATR stand-in docproc, seeded as AMČR does.                                                            | Hub pull requests touching the lane, dispatch. `image-tag` (`latest` / `test`) and `e2e-doc` (five fixtures). | Hub workflow    |
| **Repo Suites Smoke**       | Runs each repo's `-m "not slow"` suite in parallel ("Cross-Repo Fast-Lane Matrix").                                                                 | Hub, all six repos, by dispatch.                                                                              | Hub workflow    |
| **Fresh-environment Smoke** | `-m slow`, or the whole suite with the optional stacks, per repo, in a fresh environment.                                                           | All 6 repos, by dispatch; `slow` marks exist in all six.                                                      | Standalone      |
| **GPU Inference**           | Real CUDA paths on a GPU runner.                                                                                                                    | page-classification, inert pending a runner (#40); keyword-extract's stayed on `research`.                    | Standalone      |
| **Release**                 | Version guard + release bundle/notes + `openapi.json` asset and breaking-change gate (#32 r2); starts on a `v*` tag push.                           | All 6 repos; every bundle that ships is closure-checked.                                                      | Standalone      |
| **Shellcheck**              | Lints `*.sh`.                                                                                                                                       | nlp-enrich's workflow; every repo's pre-commit hook covers its scripts.                                       | Standalone      |
| **Secret Scanning**         | Push protection + history sweep.                                                                                                                    | Dropped 2026-07-30 — unadopted; GitHub-native scanning covers it.                                             | —               |

`@sha`: the tool repositories call each reusable at the commit `v1` points to (`@<sha>  # v1`, with
`require-sha-pins`; since the sweep of 2026-10-25, [`release_trust.md`](release_trust.md) step 7).

### Secret scanning — why it was dropped

The gitleaks caller template was never adopted by any repo after being added on 2026-06-21, so it was
removed rather than left as indefinitely "paused" scaffolding. GitHub-native secret scanning with push
protection covers HuggingFace tokens and internal credentials without needing the ARUB/ARUP policy sign-off
or the org-owned `GITLEAKS_LICENSE` that `gitleaks-action` requires for organisation repositories.

> **If reopening:** the original blocker was policy, not tooling — the scope of secret rotation and a
> historical-history sweep still need security/infrastructure sign-off before adopting a scanner that acts
> on findings. Verify `gitleaks-action` versioning first; v2 reaches EOL in Sep 2026.
>
> **Who reviews the policy:** ÚFAL and ARÚB's infrastructure leads, through David Novák for ARÚP and ARÚB staff.

> Related: `docs/templates/workflows/update_issues.sh` used to export an **elided placeholder** token
> unconditionally, which killed its own `-z` guard and overrode a correctly-set environment variable
> (roadmap **R1**, fixed in round 5). Confirming that GitHub-native secret scanning is enabled on all six
> repositories is a repository setting, for the repository admin.

---

## 7. Known-open items

Tracked in detail in [`docker_gha_roadmap.md`](docker_gha_roadmap.md) — since round 5 its §10 gives every wave
an *executed* or *retired* line; summarised here so this reference is not read as "all green".

1. **Branch protection, immutable releases, commit-pinned reusables** — [#40](https://github.com/ufal/atrium-project/issues/40)
   (roadmap §3.5). The tooling exists since #72 — `scripts/release_trust.py` for the settings,
   `scripts/pin_hub_reusables.py` for the sweep; what remains is running them, in the order of
   [`release_trust.md`](release_trust.md).
2. **GPU runner** — deferred with #40; the GPU workflows, the `gpu` marker and `runner-labels` wait with it.
   No test needs a GPU today.
3. ~~**alto-postprocess's weight pin needs two values**~~ — filled on 2026-09-30 (alto `6804032`:
   `FASTTEXT_REVISION` `3af127d…`, `FASTTEXT_SHA256` `8ded574…`); the build still fails closed if either is
   overridden to empty (roadmap **H3**, round 5).
4. **Supply chain after the pilot** — no lockfiles or hash pinning (**H1**), unpinned tooling installs
   (**H2**'s tooling half), no `docker`/`pre-commit` dependabot in the tool repos (**H6**), no `pip-audit`
   gate (**H7**): each retired from #69, for its own issue if wanted.
5. **Secret scanning** on the six repositories — a repository setting, for the repository admin.
6. **Dependabot security updates** must be enabled in each repository's settings: the files now ask for
   security updates only, and a file cannot switch them on.
7. **Comment-only doc rot** — roadmap **R5**, **R6**, **R8** and the other *Found, not fixed* items in
   roadmap §10.
