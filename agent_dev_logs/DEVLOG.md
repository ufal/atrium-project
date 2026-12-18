# 📓 atrium-project — agent_dev_logs/DEVLOG.md (timeline index)
> _Hub/planning repo. 18 open issues (#4, #6, #10, #13, #15, #16, #17, #22, #24, #40, #56, #66, #67, #77, #78, #79, #83, #84); #72 and #81 closed 11-16. The starting set of the pilot phase (11-04, #77): page-classification v1.12.3, ocr-postprocess v1.15.3, nlp-enrich v1.3.3, digital-convert v1.4.4, keyword-extract v1.6.4, translator v1.7.5-beta. Released since, the starting set unchanged: ocr-postprocess v1.15.4, nlp-enrich v1.3.4, digital-convert v1.4.5 and v1.4.7, keyword-extract v1.6.5, page-classification v1.13.0 and v1.14.2, translator v1.7.8-beta; and on 11-28 all six as **v2.0.0-beta** (record 2.0; digital-convert `27f94a5`, ocr-postprocess `6008e0c`, page-classification `9d5f4b8`, nlp-enrich `328da74`, translator `a2559aa`, keyword-extract `e93cc67`), each on its `test` head, which its default branch equals; then **v2.0.1-beta** (12-02) and **v2.0.2-beta** (12-04). On 12-06 the research split merged in all seven (each tool's experiments on its `research` branch, which takes files from `test` at each tag release; 2.1.0-beta not yet tagged). Hub workflows pinned to `4b1c8f8` (`v1`, 12-16, #121), which all six tools call by commit; `main` = `test` = `9fafeb1` (#122, 12-17); 2.1.0-beta tagged 12-15. The `v*` tag ruleset is on all six (10-29); freeze tag `doc-schema-v1` = `544298b` (#54), not covered by any hub ruleset. Latest entry: 2026-12-18, evening (#84: v2.1.1-beta prepared; Q30; the designs after aiscr-atr#7–#9), at the end of the file (this file is not in date order)._
> _Per-issue detail: `digests/{id}.digest.md` · `plans/{id}.plan.md` (#84: `84.*` since 11-16; the CAA manuscript checked: `digests/13.findings.md`) · `issues/` exports (source of truth). Pairs of closed issues removed 2026-11-19: #51, #72, #81, #82; kept: #18, #31, #32, #53, #55, #57 (cited elsewhere). Cross-repo snapshot: (prior: `project_state_1712.md`, `project_state_0612.md`, `project_state_2811.md`, `project_state_1911.md`, `project_state_1111.md`, `project_state_0411.md`, `project_state_3009.md`, `project_state_2609.md`, `project_state_0709.md`, `project_state_3007.md`, `project_state_0208.md`, `project_state_2207.md`, `project_state_1307.md`, `project_state_2706.md`)._

## 2026-03-13
- **#4 SSH Open Marketplace records** — Opened by stranak: create SSHOMP records for every tool in our workflows (UDPipe ✅,
NameTag ✅, rest TBD).
- **#6 Review & summarise licenses** — Opened by stranak (review tool+model licenses, check where CC-BY-NC-SA is required).
K4TEL posted the first license inventory: FastText/AMCR-vocab CC BY-NC, layoutreader CC BY-NC-SA,
distilgpt2/alto-tools/GLM/Qwen2.5 Apache-2.0, ViT/EffNet/RegNet/CLIP MIT, NameTag3/CUBBITT CC BY-NC-SA, UDP2 MPL-2.0,
AISCR Teater GPL-3.0.
- **#9 Paradata of outputs** — Opened by K4TEL: unified run-logging (incl. output license) across all four tool repos.

## 2026-03-15
- **#4** — Page classifier added to SSHOMP as a Suggested Tool under the `ATRIUM catalogue` keyword.
- **#9** — Translator, textline & page classifiers tested with paradata output; basic `.json` paradata in all
repos via a shared `atrium_paradata.py`.
- **#10 LLM validation of source code** — Opened by K4TEL (validate every repo's source with an LLM).

## 2026-03-22
- **#10** — All projects checked with Sonnet 4.6 Extended, then re-checked with Gemini 3.

## 2026-03-25
- **#13 CAA Proceedings paper to PCJ** — Opened by K4TEL: submit a paper to the CAA2026 proceedings / PCI Archaeology;
text draft posted (5000-word limit, no figures yet).

## 2026-03-26
- **#13** — Added the full project diagram, an updated report PDF with the diagram inserted, and a Zenodo submission draft.

## 2026-04-04
- **#13** — Overleaf editor invites sent to David and Dana; CAA-proceedings project + Springer extended-version
project to be reformatted into CAA styles.

## 2026-04-11
- **#4** — The remaining three repositories suggested as SSHOMP tools.

## 2026-04-16
- **#4** — ALTO post-processor, NLP enrichment, translator and page classifier all uploaded as tool-or-service under
the **ATRIUM catalogue** tag.

## 2026-05-13
- **#13** — motyc: proceedings deadline is **31 October 2026**.

## 2026-05-27
- **#15 Submission to IJDL** — Opened by motyc (review ASAP, link in the minutes).
- **#16 List ARUP/B data storage locations** — Opened by motyc (so ARUP/B can later remove all copies). K4TEL listed
the `data_samples` dirs across repos, the LINDAT annotated dataset, thesis/presentation page samples, and the UFAL filesystem.
- **#17 Review SSHOMP workflow descriptions** — Opened by motyc.
- **#18 Docker compose + GH action wrapper for CU forks** — Opened by motyc (links the four ARUP-CAS forks).

## 2026-05-28
- **#9** — Mass→single-file paradata records merged per repo; open questions on license source, missing tool-version
tag, dynamic runner reference, and a Docker-image placeholder.
- **#10** — Slated for re-examination by Opus 4.7 and Sonnet 4.6 across all four repos.
- **#17** — K4TEL posted the four marketplace tool links; motyc thanked; noted relation to #4.

## 2026-05-29
- **#9** — Detailed per-repo license breakdown: the tool-vs-model split (NameTag3/UDPipe engines MPL-2.0 but their
models CC BY-NC-SA), Teater app GPL vs data CC BY-NC, and the internal-academic-use vs external-commercial-use distinction.
- **#10** — motyc: "Opus 4.8 is just out :)".
- **#16** — Posted per-repo licensed-asset tables (alto 39, nlp 34, translator 14, page-classification 84 documents)
mapped to licenses from the global metadata collection.

## 2026-06-02
- **#9** — The two easy repos (translator, page-classification) updated with paradata licenses; the two multi-step
repos (alto, nlp) remain (sequential-log aggregation); alto full-pipeline commit landed.

## 2026-06-03
- **#9** — nlp-enrich commit adds licensed paradata for API scripts + keyword extraction (LLM samples to follow).

## 2026-06-08
- **#16** — Full current-state inventory of every `data_samples/` dir; alto & nlp **resolved to contain only
synthetic data**; translator still holds 16 real ARUP/B source documents; page-classification has ~245 PNGs across 11 category folders.

## 2026-06-10
- **#6** — License summary (from #9) implemented for all four repos; TODO to attach the list to the SSHOMP workflows.
- **#9** — Only nlp-enrich remains (LLM samples); all-stage merging done.
- **#18** — Opus strategy: repos are already pre-wired — `atrium_paradata.py` reads `ATRIUM_RUNNER_IMAGE/REPO/REF`,
so GHCR-published self-identifying containers are the plan.

## 2026-06-12
- **#9** — Merged paradata for nlp stages 1–4 + one keyword method; all seven checklist items marked done.
- **#10** — Plan to review each repo with Fable by 22 June.
- **#18** — Per-repo Docker drafts summarised (shared template, per-repo knobs); motyc: discuss orchestration with
rharasim, no overall wrapper needed (containers reachable via API).
- **#21 LINDAT annotated dataset release** — Opened by K4TEL: two ways to fix the licensing problem (modify old handle
vs publish new + redirect); per-file metadata fields; sample JSON/CSV; motyc OK with option 1, notes some files can't be openly published (metadata-only).

## 2026-06-14
- **#21** — Posted the 82 GB ready-to-publish `licensed_archives/` listing: `CITATION.cff`, CC BY-NC `LICENSE`,
per-document licensed CSV/JSON, cross-val folds, category ZIPs, and a `not_included` CSV for disallowed-license files.

## 2026-06-15
- **#10** — Released alto v0.17.0, page-classification v1.4.0-beta, translator v0.6.0, nlp v0.12.0 with LLM-review
edits applied (Fable was unavailable 😮‍💨).
- **#18** — translator & page-classification passed GH Actions; posted the "Align & Expand Docker + GHA" strategy
(one reusable workflow template + thin per-repo callers).

## 2026-06-16
- **#9** — Old paradata files to be replaced and `para_config` versions bumped across all four repos.
- **#10** — Defined the next review round's aspects: Docker+GHA, merged pipeline & API, per-function test coverage,
architecture, file tree, CONTRIBUTING release history, + a per-repo review plan.
- **#18** — Commit `676a1fe` lands the centralized DRY CI/CD (`ci-cd-strategy.md`, `docker-tool.reusable.yml`, caller
example, shared `.coveragerc`/`ruff.toml`, dependabot appendix); all four repos pass GHA; docs updated for rharasim to test.

## 2026-06-17
- **#10** — Combined per-repo review plan committed (`aba539e`); posted the post-review validation matrix
(Tier-1 compileall/ruff + Tier-2 pytest/coverage, run pc→alto→nlp→translator).
- **#22 Document Understanding eval** — Opened by K4TEL (benchmark for document understanding — OmniDocBench?).
Gemini "Deep Research" report posted; Opus 4.8 follow-up corrected its fabrications/mis-attributions, separated
parsing-fidelity from semantic understanding, flagged **CHURRO/CHURRO-DS** as the real historical-doc match, and
recommended an OOTB-VLM-vs-legacy-pipeline comparison first.

## 2026-06-19
- **#4** — SSHOMP tool records updated with license tables.
- **#6** — TODO to attach license lists to the marketplace workflows; new versions to be set by admins on the default tool views.
- **#21** — Major licensing discussion: 318 unpublishable files (<0.01%) removed; CC BY-NC vs BY-NC-SA debated
(stranak/motyc lean to dropping SA → plain NC, citing EOSC/Open-Access policy); tombstone + "incomplete dataset"
metadata text drafted; link replacements queued for arXiv/README/Zenodo. stranak already published the record; license to be swapped.
- **#22** — stranak: when running a big VLM (e.g. MiniMax-M3), contact Viktor about vLLM on the reserved Grace Hopper machine.
- **#24 LLM applications to data** — Opened by K4TEL (various local/remote LLM tasks).

## 2026-06-20
- **#21** — motyc proposed Description-field text (318 files, accessible under conditions at digiarchiv,
GitHub repo for full pipeline).
- **#26 Run models larger than GPU memory via CPU** — Opened by K4TEL (explore unified-memory mechanism).
- **#27 H100 multi-GPU runs** — Opened by K4TEL (MiniMax-M3 FP8 ~440 GB on a single multi-GPU node).

## 2026-06-21
- **#6** — Admins to update default tool versions; license tables added to each SSHOMP description.
- **#10** — Opus 4.8 review round: new findings — `/info` version drift, `para_licenses.py` diverged + zero tests,
nlp ruff blocking, secret-scanning unverified; posted a phased strategy.
- **#18** — Further GHA-integration strategy (Codecov gate bug, `@main` vs `@test` pin drift, action version floor,
per-repo P0/P1/P2); all four repos released as vX.Y.Z+1 passing ruff/pre-commit.
- **#26** — Opus recommendation: vLLM `cpu_offload_gb` (UVA zero-copy) over Ollama layer-split or raw CUDA UVM —
memory-only offload keeps CPU cores free for the existing queue.
- **#27** — Opus recommendation: 8×80 GB H100 SXM5, vLLM/SGLang tensor-parallel-size 8 + expert-parallel + fp8 KV
cache, capped `max-model-len`; support is brand-new (use nightly/Docker).

## 2026-06-22
- **#21** — kosarko, stranak and motyc debate whether the corrected dataset record even needs the 318-files warning
(agreed it belongs on the *models*/tombstone, while keeping it discoverable via the `not_included` CSV).

## 2026-06-23
- **#10** — `docs/plan_repo_review.md` declared the canonical plan to execute across the whole ecosystem.
- **#13** — Handle/DOI to be replaced in the Overleaf bibliography (marked DONE).
- **#15** — Dataset reference to be replaced in the post-review IJDL edit; arXiv preprint to be updated.
- **#16** — #21 designated the canonical "where licensed samples are shared" reference; motyc: keep open until end of project.
- **#21** — Links updated in both arXiv papers, the README, and the Zenodo DOI (one un-editable spot remains: the
official CU MFF thesis record).

## 2026-06-24
- **#21** — kosarko refined the Description wording (bolded "318 files" claim to fact-check); K4TEL confirmed the
318 count via `wc -l` on the CSVs; stranak proposed keeping the original dataset (restricted, incl. the 318 files)
**plus** a CC-only derived subset, linked together.

## 2026-06-25
- **#15** — arXiv `2606.07558` updated with the new dataset link (references only).
- **#16** — Both arXiv versions (`2507.21114`, `2606.07558`) updated with the new dataset licensing link.
- **#29 Add `agent_dev_logs` directory per repo** — Opened by K4TEL (this initiative): per-repo markdown dev logs on
`test`, seeded from issue history, replacing agent work-documentation in issue comments.

## 2026-06-26
- **#10** — Opus 4.8 follow-ups consolidated: nlp shellcheck RED, `/info` version drift in pc + translator APIs,
`para_licenses.py` dedup landed only in alto (divergent elsewhere, zero tests everywhere), nlp ruff blocking against
the advisory-first policy, secret scanning unverified; `docs/plan_repo_review.md` re-confirmed as the single source
of truth for the 5-phase remediation.
- **#18** — Opening task list checked off — ✅ docker builds on new tags/releases, ✅ test-set coverage for new commits +
report generation, ✅ pip dependency updates. **Proposal**: an end-to-end integration smoke test (single-page ALTO →
postprocess → translate → enrich → TEITOK) run in CI — no issue tracks pipeline-wide regression yet.

## 2026-06-27
- Cross-repo state digest **`digests/project_state_2706.md`** committed: distributed architecture, per-phase repo
state, bottlenecks/risks, priority action map, and the test-branch HEAD table; all five repos' `test` branches updated the same day.

## 2026-06-28
- **#18** — Caller workflows renamed to the `.caller.example.yml` suffix (`4340a21`); `security.caller.example.yml` dropped.

## 2026-06-29
- **#24** — Proposed spinning the LLM subtasks into a separate repository.

## 2026-07-01
- **#24** — `atrium-llm-enrich` built out end to end under `K4TEL/` per `plans/24.plan.md`: engine byte-identical
from nlp-enrich, OpenRouter/Ollama/local (transformers/vLLM/BnB) backends behind `llm_client_shared.py`, rewritten
multi-stage Dockerfile, 8 GHA workflows + dependabot, compose files, tests.

## 2026-07-02
- **#24** — Draft repo announced in the issue thread ("created a draft repo").

## 2026-07-03
- **#24** — Review pass over the 4 new modules; client tests (`29ae7d8`); repo **transferred `K4TEL` → `ufal`**;
suite at 47 tests at review time.

## 2026-07-06
- **#22** — [`opendatalab/MinerU`](https://github.com/opendatalab/mineru) flagged as an open-source parser candidate producing Markdown (relevant
to the Markdown-bridge route).

## 2026-07-12
- **#18** — Cross-cutting template bugs all **fixed on HEAD**: the Codecov secrets-context gate, the action-version
floor (versions bumped in the yml files), and the caller renames; `paradata-drift` renamed **`para-drift.reusable.yml`**
with **license-parity steps by default** (`para_licenses.py` / `tests/test_para_licenses.py` diffed against
`docs/templates/shared/`); `docs/docker_gha.md` refreshed. Remaining: translator pilot caller verification, rharasim
end-to-end run, and the pipeline-wide smoke test.
- **#22** — Benchmark-harness primitives landed in `ufal/atrium-llm-enrich` (`f2ec956`): `eval_metrics.py` (CER/WER,
normalized edit distance, entity F1 aligned to CNEC/TEATER, optional TEDS) + `sample_stratify.py` (quality-stratified
page sampling from alto per-page stats, 80/10/10 manifest). Tier thresholds remain uncalibrated placeholders pending real-corpus calibration.
- **#24** — llm-enrich suite at **83 tests** (license test `83d7480` + client tests since the 07-03 review); the real
per-`MODEL_KEY` licensing pass with DanaKriv still pending (hub #9 precedent); repo-side follow-ups now tracked in
[`ufal/atrium-llm-enrich#8`](https://github.com/ufal/atrium-llm-enrich/issues/8) (opened today).
- **#4** — Digest rewritten (the previous file was a stray copy of the *translator* #4 digest): all four SSHOMP tool
records live with license tables; the workflow-records item stays parked on the marketplace 500 error.
- **agent_dev_logs** — Full cross-repo digest/plan refinement pass: 27 files refreshed against live issue exports +
repo HEADs across all six repos (residual-staleness audit clean); per-repo DEVLOG timeline indexes refreshed (this
file included). Known gap: `atrium-nlp-enrich` **#11** has no issue-log export yet.

## 2026-07-17
- **#31** — Opened (AGENT SKILL — API service as installable skill per repo); strategy session: all six repos surveyed,
exemplar `agent-skill` branch dissected (4 defects catalogued), normative standard authored as `docs/agentskillstrategy.md`;
`plans/31.plan.md` + `digests/31.digest.md` committed.

## 2026-07-18
- **#31** — **Full rollout executed across all five service repos** (working branches `claude/issue-31-strategy-execution-bkq69f`,
pending review/push): page-classification exemplar hardened (§10.1 — 4 defects fixed, `/health` added, `/info` meta-contract,
415 alignment); nlp-enrich first full skill run (§10.2 — SKILL.md, `atrium_enrich.py` with sync/jobs/stdin/zip modes,
`server.sh`, samples, branch README, 2 frontend API footers, `/info` endpoints); alto-postprocess (§10.3 — **missing
`process_alto`/`process_text_file` implemented** (the `/process` endpoint was calling nonexistent methods — hermetic
tests masked it via `create=True`), `/health`, CORS `*`, `MAX_UPLOAD_MB`, skill layer); translator (§10.4 — first
`service/README.md`, first `service/frontend/`, `/health`, 400→422, `MAX_UPLOAD_MB` with deprecated-fallback, skill
layer); llm-enrich (§10.5 — new torch-free `service/api.py` (`/extract_keywords[_text]`, `/info`, `/health`), Docker
`api` stage/profile, 8 passing contract tests, skill layer; `backend=local` stays CLI-only → 501). Hub: Appendices
A–D promoted to `docs/templates/skill/` with 6 corrections from the run; `skill-validate.reusable.yml` + caller
example added (§12.3 checks 1–3). Deferred: branch trims (`tests/`, CI configs, `data_samples/` — blocked in-session,
exact `git rm` lists in the session report), sub-issue creation (§13), smoke runs against live servers.
- **#31** — Maintainer (k4tel) landed the missing-file backfill and the trim/refinement pass directly on all five
`agent-skill` branches (11:52–13:5x UTC), then (17:35 UTC) pushed `skill-validate.reusable.yml` to hub `test`/`main`
and a `.github/workflows/skill-validate.yml` caller to each `agent-skill` branch — landed byte-identical to what
was authored/delivered. Hub also received `docs/agent_skill_strategy.md`, `docs/skills_catalog.md`,
`docs/skill_acceptance_runbook.md` (renamed with underscores from the delivered hyphenated originals) and the
refined `31.digest.md`/`31.plan.md`, with all 35 §10 checkboxes marked `[x]`.

## 2026-07-20
- **#31 (verification pass)** — Checked live state against hub `main`/`test` (`33b79c0`) and all 5 `agent-skill`
HEADs via the GitHub API. Confirmed: CI infra landed correctly, but **every first CI run failed with 0 jobs** —
the 5 caller pushes (~11:5x UTC 07-18) predated the reusable workflow's landing on `test` (17:35 UTC same day), so
`uses: …@test` didn't resolve; no branch has re-pushed since, so CI has never run against working infra. Also
found and fixed: `docs/templates/skill/` was missing 4 of 5 template files (only `atrium_client.skeleton.py` landed);
`docs/templates/workflows/skill-validate.caller.example.yml` and `.gitignore` were absent from the hub; the doc renames
(adding underscores) left `digest.md`/`plan.md` cross-links pointing at 404s. Confirmed still open:
`atrium-page-classification@vit` (default branch) has not received the §10.1 `/health`/`/info` fixes — they exist
only on `agent-skill` (the §12.2 manual merge-forward is outstanding); `atrium-llm-enrich@main` still has no contract
test; no version tags exist. Could not verify or create GitHub sub-issues (§13) — `list_issues`/`create_issue` return
`403 Resource not accessible by integration` for this session's GitHub App on every repo tried. Also could not trigger
CI reruns (`403` on `rerun_workflow_run`).

## 2026-07-22
- **#31 (finalization pass)** — Residual meta-contract drift closed on all five `agent-skill` branches and **pushed**:
page-classification lost its residual test tooling (`setup/requirements-test.txt` + its two Dockerfile refs);
nlp-enrich gained `415` for unsupported uploads, exemplar CORS and API-usage footers on **both** frontends;
alto-postprocess got `415`, client-fault `500`→`422`/`415`, a unified `/static`→`/frontend` mount and a
**frontend response-schema fix** (both variants still rendered the old `{type, cleaned_lines, raw_text}` shape
against the real `/process` response); translator narrowed CORS to `GET/POST`; llm-enrich a SKILL.md typo; hub
fixed two stale doc links. The 07-18 "0 jobs" timing failure is gone — `skill-validate` green from run #2/#3 on every branch.
- **#10** — `digests/project_state_2207.md` committed, then independently re-verified the same day (corrected edition):
**T1** (alto's malformed `v1.0.0.-beta`) and **T2** (llm-enrich stale `date-released`) had already self-resolved via
same-day `v1.1.0-beta` / `v0.3.0` releases the write-up hadn't caught; **T3** (nlp release tagged `v1.16.2` against
source `0.16.2`) confirmed open; new **T5**: the digest cadence cannot keep pace with the release cadence, so any
"latest release" table is a lower bound. nlp re-published the release correctly as **`v0.16.2`** (13:51Z) the same afternoon.
- **#22** — Feedback from Alfie on the whole DU pipeline: Markdown over HTML+CSS as the LLM-facing format (token efficiency,
training exposure), layout-aware PDF extraction over raw text pulls, python-docx/Pandoc for DOCX (watch embedded tables +
tracked changes), a per-document metadata header (YAML frontmatter or JSON sidecar) as the backbone of a "roadmap-then-retrieve"
index, and inline JSON/CSV for merged-cell tables. Confirms the direction of `atrium-llm-enrich` #10/#11.

## 2026-07-23
- **#32 Opened — "API services per repo should be standardized"** (K4TEL): the five `service/` dirs up for review,
**OpenAPI** to be followed. Audit of the `test` HEADs against `agent_skill_strategy.md` §4 found only nlp-enrich
reporting `service`+`limits` with a `/health`; no service listed `endpoints`; translator keyed the id as `name`,
alto as `status`; translator returned 400 (not 422) for non-XML, alto **500** for missing upload metadata; llm-enrich
had **no service at all**.
- **#32** — **Implemented and landed the same day** on all five `test` HEADs + the hub: shared `service/atrium_service.py`
(hub canonical, byte-identical copies, guarded by `para-drift`) providing
`build_info`/`attach_health`/`resolve_max_upload_mb`/`add_cors`; `/info` envelope + `/health` (shallow + `?deep=true`)
everywhere; §4.4 error codes harmonized (translator 400→422, alto 500→4xx + a 413 guard); canonical
`MAX_UPLOAD_MB`/`ALLOWED_ORIGINS`; a **new torch-free llm-enrich `service/`** (`/extract_keywords`, `/extract_keywords_text`)
with a Docker `api` stage and compose profile; hermetic `tests/test_api_contract.py` per repo + hub `api-contract.reusable.yml`;
`plan_repo_review.md` §5.A. A gap-closing pass then traced every "0 jobs" api-contract failure to a **malformed hub reusable**
(duplicated `name:`/`on:`/`jobs:` tail — not the `uses:@test` timing first assumed) and found four more defects: pc's caller
filename `api-contract.ym;`, empty `requirements-test.txt` in pc + alto, the module-skip→`pytest` exit-5 false failure, and
llm-enrich's `service/requirements.txt` committed as `service/atriumllmenrich__service__requirements.txt`.
- **#18** — `HF_TOKEN` and `OPENROUTER_KEY` added as repo secrets in llm-enrich and page-classification.

## 2026-07-24
- **#31** — "The OpenAPI meta-contract integration (#32) is effectively complete across the ecosystem"; the
#32 contract was ported onto all five `agent-skill` branches, each re-validating green.
- Hub — digests + plans refreshed for **#13**, **#31** and **#32**.

## 2026-07-25

* **Release wave — "OpenAPI standards draft + GHA release edit"**: translator `v0.9.0`, page-classification `v1.6.0-beta`
(+ `vX.4` licensed-dataset models), nlp-enrich `v0.17.0`, alto-postprocess `v1.2.0-beta` → `v1.2.1-beta` (Dockerfile
requirements fix), llm-enrich `v0.4.0` (+ PDF/DOCX→Markdown converter drafts).
* Hub — cross-repo document-handling draft added; schema docs renamed (`docs/document_schema.md`, `docs/paradata_schema.md`);
the E2E smoke fixed for alto's refactored `langID` filenames.

## 2026-07-26

* **`atrium_document` JSON input/output integrated as a draft across the whole pipeline**: alto `v1.3.0-beta`,
nlp `v0.18.0`, page-classification `v1.7.0-beta`, translator `v0.10.0`. The hub promotes `atrium_document.py` +
`atrium_document.schema.json` into `docs/templates/shared/` and adds a `para-drift` parity step for them, so the
document schema is now enforced the same way the paradata trio is.

## 2026-07-27

* **#18** — `GH2MD_READ_ACCESS` added to the hub secrets for issue retrieval. GPT-High's per-repo secret-scoping
plan posted: hub = coordination/release + issue-log regeneration only, llm-enrich = `OPENROUTER_KEY`/`HF_TOKEN`
(the only place external models are called), page-classification = `HF_TOKEN` only; the local `update_issues.sh`
to become a repo-owned workflow that
opens a docs-refresh PR instead of carrying a personal token in a shell script. Draft `issue-log-refresh.yml` added.
* E2E data sample refreshed from alto-postprocess.

## 2026-07-28

* **alto-postprocess `v1.4.0-beta**` — per-line categorisation calibration requested by the data providers,
contributed by **david-spacil** (PR #32; first contribution from outside the core team).
* Hub — CSV fixture headers aligned with alto-postprocess.

## 2026-07-29

* **#31 (re-audit)** — `test` had moved on since 07-24 (the #13 document accretion wired into llm-enrich,
translator and alto `service/`, two minor bumps per repo), so the skill branches had **re-drifted**. §12.3
**step 4 implemented** as two passes — **4a** static and zero-dependency (documented `GET /x` vs route
decorators/mounts), **4b** boots the app and asserts the §4.1 `/info` envelope, `/health`, documented
endpoints and spec validity, import-skipping the model-heavy repos with a CI *warning* so a skip cannot
read as a pass. `skill_drift_check.py` + `skill_ify.py` written; strategy doc §3/§5/§12.2/§12.3 updated;
maintainer landed the reusable, the doc and all five callers byte-identical. **nlp-enrich content aligned**
(`1a8ff2c`, drift 22 → 3 files) after the audit found its service runtime is reached by **subprocess, not import**,
and had gone stale: a preflight demanding an `analyze.py` that exists on no branch, `config_api.txt` pinning the
**older NameTag model** (`nametag3-czech-cnec2.0-240830` vs test's `nametag3-multilingual-onto-260521`), and
`yake`/`keybert`/`sentence-transformers` imported but undeclared. All five `skill-validate` runs green (pc #5,
alto #5, nlp #7, translator #4, llm #4).
* First wave of the GHA/Docker overhaul pushed across the five tool repos.

## 2026-07-30

* **#18 — full GHA + Docker audit landed and verified.** Real defects fixed: page-classification's `release.yml`
shipped `run.py` without the **9 first-party modules it imports transitively** (plus a dependency-free closure guard
so a broken bundle fails the release); the hub E2E gated stage 5 on a secret that never existed (`OPENROUTER_API_KEY`
vs the real `OPENROUTER_KEY`) so **the `llm` stage skipped silently every night while the run reported success**; two
committed `.caller.yml` workflows that called nothing; llm-enrich's `api-contract` triggering on a `master` branch it
does not have; and three fatal defects in `issue-log-refresh.yml` (reads `GITHUB_ACCESS_TOKEN` not `GH_TOKEN`, `output_path`
is positional, needs `pull-requests: write`). Coverage gaps closed: PR triggers aligned to push triggers in all five repos,
GPU crons removed (no GPU runner exists, so **no `slow`-marked test had ever run**), smoke-failure notifications ported
to llm-enrich + nlp-enrich, and the container scan moved inside `build-and-push` addressed by **immutable digest** so
it can no longer race the image it scans. Structural: `secrets: inherit` eliminated from all 10 callers, ~200 lines
of duplicated version-guard collapsed into one vendored `docs/templates/shared/check_version.py` held byte-identical
by `para-drift`, `timeout-minutes` on 45 runner jobs (was 0 of 53) and concurrency groups on 33 workflows,
SBOM/provenance via buildkit attestations, every action on a single major, lint blocking in all five repos, and
the three missing caller examples added. Two regressions along the way, both fixed: `docker.yml` `startup_failure`
in all five repos (a reusable's permissions are **capped by the calling job's grant**, so the new `security-events: write`
had to be granted caller-side) and llm-enrich's `build-targets` briefly lost, which would have published an
entrypoint-less `base` image. **Verified**: nightly E2E
run [`30515547822`](https://www.google.com/search?q=https://github.com/ufal/atrium-project/actions/runs/30515547822)
exercised all five stages for real (~4 min), `para-drift` holds byte-identically across all five repos, concurrency
cancellation observed live. **Open**: the release path has never run (five tag-gated guards unexercised — pilot with
translator), the `@v1` reusable pin + branch protection, `codeql`/`pre-commit` reusables deferred behind that pin,
the GPU runner, and the Trivy `exit-code: 0` / gitleaks policy calls.
* **agent_dev_logs** — Timeline index and cross-repo state refreshed against live repo/CI state
(`digests/project_state_3007.md`). New findings that pass surfaced: page-classification's `test` **Docker Build &
Publish is red** (a dependabot `numpy>=2.5.1` bump against the pinned Python 3.11), its `service/requirements.txt`
no longer carries the service runtime (no `uvicorn`), the hub's `skill_drift_check.py`/`skill_ify.py` landed under
`docs/templates/skill/` while every citation points at `tools/`, and `issue-log-refresh.yml` has still never run.

## 2026-07-31

* **#18 Docker compose + GH action wrapper for CU forks** — Added tag `v1` to the `atrium-project` repository
and referenced this tag everywhere in other repositories, including `agent-skill` branches. CI hardening was
essentially completed, and the `test` branch was successfully merged to default in the five tool repositories.
Final releases were cut across the tool repositories (`v1.7.2-beta`, `v1.4.1-beta`, `v0.18.1`, `v0.5.0`, `v0.10.2`).
Remaining work includes branch protection on the hub's `main`/`test` branches and addressing the external GPU runner.

## 2026-08-01

* **#10 LLM validation of source code** — Added a TODO to review the JSON-based pipelines, the adaptation to the
`atrium_document` standard, and the current GHA workflows set in each repository.
* **#18 Docker compose + GH action wrapper for CU forks** — The E2E pipeline smoke test (`e2e-pipeline-smoke.yml`)
was rewritten by Sonnet to thread a document JSON through all five stages for real validation. Fixes were
successfully implemented for Stage 1's wrong input type, container-vs-runner permission mismatches, Stage 2's ALTO
config and missing stats dependency, Stage 3's baseline positional arguments, Stage 4's document-identity accretion
bug, and Stage 5's image and entrypoint issues. Contract bugs in `e2e_assert.py` were fixed, and the fixture was
switched back to the documented `CTX000000003`. A second E2E GHA script was added to run JSON-based (`e2e-pipeline-smoke.yml`)
and default pipelines (`all-repos-smoke.yml`) in parallel.
* **#22 Document Understanding - evaluation of out-of-the-box tools** — Referenced a relevant comment regarding
the document schema data format pipeline from issue #24.
* **#24 LLM applications to data** — Preliminary decisions were made regarding the data formats for the LLM processing
layers. The JSON format will contain all possible document information from prior processing steps. The MD(+HTML-CSS)
format will contain textual content, simplified table layouts, and figure regions without strict visual alignment.
The TEITOK XML format will contain visually correct XML elements that can be rendered on top of page images, including
NLP enrichment by default. A TODO was added to ensure JSON-2-MD and TEITOK-2-MD pipelines work correctly with fully
enriched JSONs and complex XMLs.
* **#31 AGENT SKILL - based on API service for each repo** — A TODO was added to make sure test and `agent-skill`
branches contain APIs accepting JSON inputs according to the `atrium_document` standard.
* **#32 API services per repo should be standartized - OpenAPI** — A duplicate TODO was noted to ensure test and
`agent-skill` branches contain APIs accepting JSON inputs according to the `atrium_document` standard.

## 2026-08-02

* **#40 CI/CD: Enforce Branch Protection (GH) & Enable GPU Runner (GHA)** — Opened by K4TEL: two infrastructure
gaps remain after the GHA/Docker hardening — an external GPU runner for `pytest -m slow`, and branch-protection
rules on the hub's `main`/`test`. @motyc pushes back on the GPU half same day: UFAL-profile GH Actions must not be
wired to any ARUP/B environment — the border is a Docker image built in ARUP/B's own fork and run on their
Kubernetes cluster, not live GPU access from this CI. If GPU testing is needed at all, it has to come from outside
this infrastructure; @stranak points at Metacentrum (`metavo.metacentrum.cz`, application-gated) as the e-INFRA.cz
GPU grid, and @motyc adds CERIT's n8n-agents/Galaxy services as possible helpers. Branch protection stays with
@stranak. **Both tasks remain open as of 09-07.**

## 2026-08-03 – 2026-08-04

* Hub template (`atrium_document.py`/`.schema.json`) iterated four more times (`542ab8f`, `8998ee9`, `6bc32eb`,
`db5a00f`, `72fc55f`, `ba7a264`) as the shared JSON contract kept growing.
* **`docs/docker_gha_roadmap.md` added** (`c159101`) — a full, documentation-only audit of the post-07-30 GHA/Docker
state against issue #18, explicitly deferring any code change to a later round. Three finding classes: **live
breakages** (B1–B9 — two API images with no ASGI server declared anywhere so they cannot start; every suffixed
compose `image:` reference asking for the wrong tag shape; a paradata self-report naming a GHCR tag that was never
published; the E2E's own no-secret fallback path guaranteed to fail its own assertion; llm-enrich's unbuilt `api`
Dockerfile stage referenced by compose anyway; all five composes bind-mounting a `data/` directory that exists in
no repo; a GPU-overlay doc/script mismatch between `.yml` and `.yaml`; alto's production entrypoint using the
filesystem-watching dev reloader; E2E silently patching `alto-tools` at runtime inside the published image);
**enforcement gaps** (E1–E11 — the hub's own self-check doesn't check the hub's own reusable-linter changes;
`workflow_lint.py` has zero tests and crashes on the legal `permissions: read-all` shorthand; the linter has no
rule for `timeout-minutes`/`concurrency`/workflow-level `permissions`/action-version floors; a second, unlinted
`@test`-pinned copy of `skill-validate.caller.example.yml` sits beside the linted `@v1` one; `all-repos-smoke.yml`
runs the full untagged pytest suite — including the model/network lane — on a GPU-less hosted runner and omits
llm-enrich from its own matrix); and **~1,020 lines of still-uncollapsed duplication** across
`release.yml`/`scheduled-smoke.yml`/`gpu-inference.yml`/`shellcheck.yml` (D1–D4), each with real per-repo drift
already present (translator alone runs Python 3.12 in its smoke job against 3.11 everywhere else; alto owns the
ecosystem's only real GPU test and has no GPU workflow, while nlp/llm each have one that can collect zero tests).
Four decisions declared settled for the eventual execution round: retire `test` and protect the default branch
(the two are now byte-identical mirrors in all six repos, doubling CI spend for no protection); make the GPU lane
runner-agnostic; collapse all four duplicated workflow families; and treat `:edge` images plus supply-chain/image
hygiene as in scope alongside that collapse.
* **Spot-checked 2026-09-07: B1 and B2 are now fixed** (in nlp-enrich, via a fix explicitly cited to "atrium-project#10,
G3" rather than to this roadmap directly) — see the 08-06 entry below. The roadmap's four "settled decisions"
(retire `test`, GPU-agnostic lane, collapse the four families, `:edge`/hygiene) have **not** been executed as a
dedicated wave; `test` and default remain parallel, byte-identical, both-CI'd branches in all six repos as of 09-07.

## 2026-08-05 – 2026-08-06

* **Issue #10 — "the 08-06 round."** A fresh LLM-review pass finds and fixes five P0s, each invisible to the repo
that owned it: alto's `/process` endpoint merging a `result["lines"]` no code path actually returns, writing a
hardcoded one-page stub; the same endpoint re-keying records via a lower-cased `Path.stem`; llm-enrich's remote
CLIs doing the identical re-keying on `.teitok.xml`, discarding every upstream block; nlp-enrich's
`teitok-schema.yml` red on its only run; page-classification's Dependabot `numpy` guard added and reverted five
minutes later. Found while fixing: **translator's `service/api.py` omitted `backend` entirely, so every real
`/translate` upload returned HTTP 500** — uncaught because every existing test mocked the pipeline. Two hub-built
mechanisms with ~0% adoption — `canonical_doc_id()` and `validate_document()` (the Layer D gate, documented as
normative, enforced nowhere) — are put on every production write path; `test_document_originators.py`, cited
elsewhere as the thing that pins this, **did not exist in the hub** until this round vendored and enforced it ×5.
* Digest+plan for #10 refreshed twice against the landed fixes (`4013f29`, `c69dd21`, `d5cb5d0`); GHA
self-check/example-workflow fixes (`b3badb9`, `a286615`, `324541b`); ruff formatting (`5b4e189`, `9701dc9`).

## 2026-08-18 – 2026-08-19

* **Issue #10 — "the 08-19 round."** Nine findings, six of them mechanisms that were present, green, and checking
something other than the thing that mattered. Correctness: `set_source()` silently discarded a new sub-key
(`origin`) whenever the baseline's `source` block already existed but was partial — reintroducing, through a
different door, the exact permanent-abstention bug the 08-06 round had just removed from alto; fixed so an absent
key is additive while a written key stays immutable. Gates that could not fire: every workflow's `concurrency`
group was keyed only by `${{ github.ref }}`, so a scheduled run and a push run on the same ref shared a group and
`cancel-in-progress` let the push silently kill the scheduled one with no failure reported — on 08-19 this
cancelled an `all-repos-smoke` run **eleven seconds** before a push run started; fixed as a **new check in
`tools/ci/workflow_lint.py`** (scope by `github.event_name` or disable `cancel-in-progress`) rather than a one-off
hand-edit, and it now runs on every push in all six repos. `sys.modules` poisoning removed from pc's test suite (four
files stubbing `atrium_document`); stale action-major pins restored ecosystem-wide.
* **Two corrections to the round's own work**, recorded with the same discipline the 08-06 edition used on itself:
a review pass that ran the new linter against tool-repo checkouts ~5 hours stale concluded five repos would go red
the moment `v1` moved (11 false findings — the compliance commits had actually landed 09:07–09:15 UTC, `v1` moved
at 09:37); and a second pass inferred nlp-enrich's `:test` GHCR tag was absent from a lightweight tag's *current*
target alone, when job-step evidence and a live anonymous probe both said otherwise. Both traced to the same root:
"a claim about live state was derived rather than measured."
* **`v1` tag moved** to `f54983e` at 09:37 UTC, carrying the widened `build-and-push` gate that admits `push` to
`refs/heads/test` — unblocking the publish sequence the 07-30 round had left waiting. Coverage floors raised
(alto 59→61); `service/*` genuinely dropped from alto's and translator's coverage `omit` lists. Dependabot bump
merged (`f54983e`, actions group ×5); issue #10 digest+plan refreshed after the round (`7673a37`).
* **State at end of round**: all six repos green, shared-code parity 40/40 pairs verified by direct blob hash (not
by trusting `para-drift`'s own badge). Open per the round's own accounting: the publish sequence still needed one
more `test` push to prove `:test` resolves under the new gate; no release wave yet (all five tool-repo versions
unchanged since 08-06, so `:latest` still described pre-round images); `e2e-digital-smoke.yml` at 7 runs / 7
failures, never reaching an assert step; `issue-log-refresh.yml` had quietly failed twice already (08-10, 08-17) on
an exhaustive `permissions:` block that zeroed out `issues:` and 403'd its own failure handler.

## 2026-09-03 – 2026-09-04

* `issue-log-refresh.yml` **finally runs and succeeds** — twice, via PR #52 (`bc55fe4`, "docs: refresh issue logs
via gh2md"), pulling in a full `gh2md` export including **closed** issues for the first time (`agent_dev_logs/issues/*.issue.closed.md`).
The workflow's own first attempt at opening this as a PR (`docs/issue-log-update` branch) had itself failed
(run #129) before the merge succeeded.
* **Reversed the same day**: `dbaa44e` ("removing closed issues and reformat for pre-commit") deletes every
`*.issue.closed.md` file the automation just added and reformats the rest — closed-issue exports are not the
convention this directory follows (per #29, only open issues get a living export here) and pre-commit's formatting
rules didn't match gh2md's raw output.
* **#51 Request DARIAH Vocabs Service Namespace** — Opened by K4TEL: publishing the harmonised AMCR+TEATER
vocabulary as SKOS needs a namespace first; `vocab_sources.py` already captures the AMCR `skos:exactMatch` URIs
but nothing exports them yet. @motyc defers it same day: a commencing SKOSification project for AMCR/TEATER led by
@petrpajdla already exists on an **18-month** timeline; acquiring a namespace is not trivial, and this issue should
not become blocking — current vocabulary IDs will become PID references to the published SKOS version once that
project lands. Using SKOS as an internal alignment framework now remains desirable and unblocked.

## 2026-09-06

* **#53 Follow best practices in all repos - `12 Factor` rules** — Opened by K4TEL: apply the twelve-factor
methodology across all six repos (codebase, dependencies, config, backing services, build/release/run, stateless
processes, port binding, concurrency, disposability, dev/prod parity, logs, admin processes). No response yet as
of 09-07; likely successor framing to the ad-hoc lettered findings issue #10's rounds have been accumulating.
* `issue-log-refresh.yml` **removed entirely** (`3ea60ff`, 281 lines) — after running successfully exactly once
(09-04), the automation is abandoned in favor of the pre-existing manual `gh2md` + `update_issues.sh` flow; the
same day's commits (`211a89d`, `21216f3`) are manual issue-log refreshes.

## 2026-09-07

* **State**: 21 open issues (#4, #6, #10, #13, #15, #16, #17, #18, #21, #22, #24, #26, #27, #31, #32, #40, #51,
#53, #54, #55, #56 — the last three opened 09-07 and missing from this line until the 09-07 #55 round below).
`test` and `main` both at `7f50741`; tag `v1` moves with every push that carries it forward. `@v1` reusable
pin confirmed live across all five tool repos' workflows. `e2e-pipeline-smoke.yml` (the JSON five-stage pipeline)
is robustly green — 112 runs, one failure since 08-19. `e2e-digital-smoke.yml` remains **red on every one of 19
runs since 08-06**, auto-tracked via bot-opened issue #49 (7 "still failing" comments so far); the root cause has
moved from "image never resolves" (pre-08-18) to a genuine content defect: the pipeline now runs cleanly through
digital-convert and the llm-enrich stage, schema-validates, and keeps `doc_id` stable across both stages, then
fails the final assertion with `AssertionError: 'enrichment' block missing from llm-enrich stage` — the CLI/remote
image path the workflow drives does not populate the block that `/enrich`'s API path does. Full detail:
`digests/project_state_0709.md`.

* **#55 Add `HEALTHCHECK` and `SIGTERM` handling to all five tool-repo services** — Opened by K4TEL as a
sub-issue of #53, carving out factor **IX. Disposability** with its own acceptance criterion ("ARÚP/ARÚB confirm
the images run cleanly on their Kubernetes"). Implemented the same day across all six repos, **local and
unpushed**: 53 files. Both stated defects were real (zero `HEALTHCHECK`, zero `SIGTERM` handling anywhere), and
measuring the repos turned up **three more that blocked the acceptance criterion regardless**. First,
**Kubernetes never reads a Docker `HEALTHCHECK`** — the kubelet's probes are pod-spec fields, so the directive
alone could not make `/health` "visible to a Kubernetes liveness probe"; the partner-facing half had to be a
probe contract plus a reference manifest (`docs/k8s_deployment.md`,
`docs/templates/k8s/atrium-service.deployment.yaml`). Second, **four of five services had no runnable API image
at all** — only nlp-enrich published one; alto, translator and pc reached FastAPI solely through a compose
`entrypoint:` override on the *batch* image, and llm-enrich's `api` stage was declared but excluded from
`build-targets` (roadmap **B5**) — so with the handoff boundary fixed at "a Docker image, run at ARUP/B's own
Kubernetes" (#40, motyc), there was nothing for the partner to pull. Third, **three services blocked the event
loop** during inference, and uvicorn's SIGTERM handler is an event-loop callback, so
`--timeout-graceful-shutdown` had nothing to measure until those moved to `asyncio.to_thread`.
* **The fix that matches the issue's own sentence.** "A rolling restart kills in-flight work" was literally
true of nlp-enrich's `POST /jobs`: it returned `queued` and left the job in a bare `asyncio.create_task(...)`
with the result discarded, so uvicorn saw zero in-flight requests and exited mid-job — a defect no
in-flight-request counter and no graceful-shutdown timeout can reach. Jobs now register with
`ServiceState.track()`, which the drain awaits; verified against a **real uvicorn 0.52 subprocess sent a real
SIGTERM**, which ran the tracked job to completion before exiting. The same test settled that the installed
handler must **chain to** uvicorn's own `Server.handle_exit` rather than replace it, and that a clean exit is
**143** (128+SIGTERM), not 0 — uvicorn re-raises the captured signal on purpose.
* **New canonical surface**: `ServiceState` / `attach_inflight_middleware` / `serve_lifecycle` / an extended
`attach_health` in `docs/templates/shared/atrium_service.py`, plus a new `healthcheck.py` (stdlib `urllib` —
no image ships `curl`, and only alto ships `wget`). Additive and backward-compatible; shallow `/health` stays
byte-identical, which is what leaves the five `test_health_shallow_ok` copies and
`skill-validate.reusable.yml`'s live probe untouched. Readiness moved to a **separate `/ready`** deliberately:
a liveness probe that fails while draining gets the pod SIGKILLed before the drain finishes. Also the first
tests any of the four canonical shared modules has ever had (17; roadmap **E9**), and
`docker-build-smoke` now optionally **runs** the image it builds (`load: true` + a new `probe-targets` input) —
the first thing in this ecosystem's CI to ever start one of these containers (roadmap **B9**).
* **Two record corrections found in passing.** Roadmap **B8** (alto's `uvicorn --reload` in production) was
**already fixed** in code and had been described as open in six documents; recorded in
`docker_gha_roadmap.md` §8 per that file's convention. And `digests/55.digest.md`'s own pointer to "hub #56 and
the standing partner ask ... in the workplan's §7" was doubly wrong — **#56 is DOG/Switchboard registration**
and no "workplan" document exists in this repo — so #55's acceptance had no tracked vehicle until
`docs/k8s_acceptance_runbook.md`. Scope grew well past the issue's "days of work" estimate and past the Q3
milestone's 2026-09-30 due date; the milestone move is part of the GitHub-side follow-up, not a surprise for
later. Full detail: `digests/55.digest.md` · `plans/55.plan.md`.

## 2026-10-13 — #51's crate fix in code; the registry follows keyword-extract; the 502 retry text; docs for six
* **Why:** verifying the six open issues found that #51's 2026-09-17 claims (F6, the V-5 mitigation, F8) were never
  in the code: the crate kept minting `https://w3id.org/atrium/theme/<label>` for `teater_category`, and the F8
  fixture was still committed. The registry's theme maps still predated keyword-extract's 10-08 layout, and the
  shared 502 text told clients to retry every 502, an empty run included (atrium-nlp-enrich#41).
* **Shared modules (`docs/templates/shared/`):**
  * `atrium_rocrate.py`: the `teater_category` → `theme` row is gone. `SOURCE_CONCEPTS` and `_source_concepts()`
    turn `enrichment.items[].teater_category_ids` into `DefinedTerm`s with the source URIs (`api.aiscr.cz/id/…`,
    `teater.aiscr.cz/id/…`), filed under the asset's `scheme/amcr-harvest` / `scheme/teater-harvest`. An item without
    ids gives no term; one concept under two labels is one term (the first label in sort order).
  * `atrium_document.schema.json`: `enrichment.items[].teater_category_ids` declared (`[{source, id}]`, open);
    `teater_category`'s description says it is a source label. `test_schema_freeze.py`: one register entry.
  * `atrium_vocab.py`: `HESLAR_TO_THEME` drops `jazyk`, `TEATER_BRANCH_TO_THEME["1"]` is `Methods` (74 mappings);
    scheme authorities name the successor repositories.
  * `atrium_service.py`: the 502 description says to retry with `reason: upstream_unavailable` and to read `detail`
    without a reason. Without a reason the 502 can still be an upstream failure (keyword-extract's LLM backend), so
    the text does not call it final.
  * `test_atrium_rocrate.py`: +5 (`TestSourceConcepts`).
  * Re-vendored with `scripts/revendor_shared.sh` (36 copies); the six `service/openapi.json` regenerated.
* **Hub:**
  * `fixtures/atrium_document.example.json`: the `kostel` item carries its ids. The example crate has 50 entities
    (was 48, one of them `theme/kostel`); `docs/rocrate_export.md` updated.
  * `fixtures/e2e/VOCAB/teater_nested_vocab.json` deleted (F8).
  * `docs/skos_strategy.md`: counts 74/26; V-5, F3, F6 and F8 corrected with dates; the PAT note brought up to date.
  * `docs/document_schema.md`: "Changelog — 2026-10-13"; the text-inputs link points at ocr-postprocess.
  * Client guidance for the 502: `docs/agent_skill_strategy.md` §4.4, `docs_site/agent-skills.md`, the skill
    templates (`serviceREADME.template.md`, `atrium_client.skeleton.py`: `RETRY_502_REASONS`).
  * #32 sweep: the normative sections of `agent_skill_strategy.md` (§4.1, §4.2 table for the six services, §4.4,
    §4.8) and `docker_gha.md`, `k8s_deployment.md` (keyword-extract's upload row; "archived" → "superseded"),
    `k8s_acceptance_runbook.md`, two reusable comments and `MANIFEST.json` say six.
  * #72: `docs_site/workflows/llm-enrich.md` removed (out of the nav, still built and served); `pipelines.md` (CC0,
    keyword-extract's asset, `--from-release`) and `workflows/translator.md`; `release_trust.py` docstring.
  * `workflow-lint.reusable.yml` gains `require-sha-pins` (default false); `pin_hub_reusables.py` writes it `true`
    into a tool repo's workflow-lint caller when it pins, so the strict lint holds from the sweep on;
    `docs/release_trust.md` step 8 rewritten (its old text would have failed `hub-self-check.yml`). +1 test.
  * #52: `docs_site/contracts/schemas.md` and the translator reference list `unsupported_source_langs`; the
    translator changelog page gains `v1.2.2-beta`…`v1.4.0-beta`.
* **Checks:** `tests/` 463 passed, 4 skipped; `docs/templates/shared` 265 passed, 5 skipped; ruff clean;
  `workflow_lint.py` OK; `mkdocs build --strict` green over 30 pages; `revendor_shared.sh --check`: 145 in parity,
  0 drifted.
* **Dev logs:** the pairs of #72, #51, #32 and #67 refreshed.
* **Not done:** SHA pins wait for `v1` to move to this round's commit (pinning to `16f2215` would fail para-drift
  against the re-vendored copies). V-4's labels in the example fixture are unchanged. The V-5 contract question
  stays with its owner.

  Files delivered in chat; pushed in part as `f5578de` (`v1`). What did not land: the 2026-10-15 entry below.

## 2026-10-15 — The 13 October round's missing pieces; 11 issue pairs consolidated
* **What `f5578de` did not carry,** although the entry above lists it:
  * the two deletions: `fixtures/e2e/VOCAB/teater_nested_vocab.json` (F8) and `docs_site/workflows/llm-enrich.md`.
    `docs/skos_strategy.md:358`, `fixtures/e2e/README.md:73` and `docs/docker_gha_roadmap.md:773,817` already
    report them as done on 2026-10-13;
  * `docs_site/agent-skills.md`, `docs/templates/skill/serviceREADME.template.md` and
    `docs/templates/skill/atrium_client.skeleton.py` (`RETRY_502_REASONS`);
  * `docs_site/pipelines.md` (CC0, keyword-extract's asset, `--from-release`);
  * `docs_site/contracts/schemas.md` (`unsupported_source_langs`) and the translator changelog page;
  * keyword-extract's `tests/test_vocab_theme_maps.py`.
* **Redone:**
  * `atrium_client.skeleton.py`: `RETRY_502_REASONS = {"upstream_unavailable"}` and `is_retryable()`. A 503 or 504
    is retried. A 502 is retried when its error body names a reason in the set, or when the body is not the
    service's (a proxy's page). A 502 with `reason: null` is final.
  * The same rule in `serviceREADME.template.md` (rows split), `docs_site/agent-skills.md`,
    `docs/agent_skill_strategy.md` (the client's Retries line) and `docs/skills_catalog.md`. The skill clients
    published in September still retry every 502; they follow when they are regenerated.
  * `docs_site/pipelines.md` W7: the `load_vocab.py --from-release` stages, the CC0 paragraph, and the review half in
    keyword-extract with its release asset.
  * `docs_site/contracts/schemas.md`: the `unsupported_source_langs` row.
  * `docs_site/tools/translator/changelog.md`: arc 6 and the rows `v1.2.2-beta` … `v1.4.0-beta`.
  * The two files removed (`git rm`).
  * keyword-extract's test: see that repository's DEVLOG.
* **Issue logs:** the pairs of #4, #6, #10, #13, #16, #17, #24, #51, #66, #67 and #72 are consolidated: one header,
  one Status, one "Where it stands — 2026-10-15", and a short History. New findings recorded there:
  * **#72, release trust:** `immutable` is false on translator `v1.4.0-beta`, nlp-enrich `v1.0.1-beta` and
    page-classification `v1.9.3-beta`. No repository has a ruleset, and no caller pins a hub SHA.
  * **#72, AMČR's answers of 10-13:** the translator should read keyword-extract's curated list. The LLM backend is
    to be a translation alternative fed the vocabulary with descriptions (translator#4).
  * **#4 and #17, the public SSHOMP pages:**
    * the 09-25 versions have been live since 09-30;
    * CizIUW is still the 09-24 version, with CC BY-NC vocabularies;
    * 0xSpVP 1.1.0's step text links the predecessors in steps 5, 6 and 8.
  * **#16, new locations of real AMČR text:**
    * keyword-extract (`KW_PER_DOC_LLM_*`, `gold_workbook.csv`, `corpus_term_evidence.csv`);
    * digital-convert (`data_samples/`, the text of the 15 PDFs);
    * the cluster paths, the digital-convert#5 attachments, and the FileSender delivery of `DOC_LINE_CATEG_1210`.

    The ARUP-CAS forks lack the new files.
  * **#10:** the done-criterion names a SHA-pinned hub ref, since `v1` moves.
* **Checks:**
  * `tests/`: 415 passed, 7 skipped (this environment; the 10-13 count was taken elsewhere);
  * `tests/test_document_record_doc_id.py`: 18 passed;
  * ruff check and format clean on the skeleton;
  * `mkdocs build --strict` green, without the orphan-page notice now that `llm-enrich.md` is gone.

  Files delivered in chat.

## 2026-10-18 — Round 1 of the 18 October plan: the translator; three issue pairs; heads-ups and two issue proposals
* **Why:** the plan for the 14 open issues (after AMČR's grounding report of 30 September) orders the work: translator,
  then born-digital, then keyword-extract, then the hub. On 18 October the user decided:
  * the bake-off's LLM arm is a local vLLM serving Qwen3.8;
  * the docs say "archiving pending" for alto-postprocess and llm-enrich until they are archived;
  * the next tags of page-classification, nlp-enrich and the translator wait for immutable releases.
* **Found:**
  * ufal/atrium-alto-postprocess and ufal/atrium-llm-enrich are not archived (`archived: false`), although
    `docs_site/development-history.md:110` and `docs/skills_catalog.md:38-39` say they are (round 4);
  * no tool repository calls a hub reusable by SHA yet (42 callers at `@v1`);
  * three releases since 10-15, all immutable: digital-convert `v1.1.2-beta`, ocr-postprocess `v1.12.0-beta`, and
    keyword-extract `v1.3.0-beta` (vocabulary asset, 4,711 terms).
* **Translator (#72's vocabulary agreement; translator#4, #46):** the curated list with descriptions; an LLM glossary
  with descriptions; `VOCABULARY_PATH`; untranslatable pairs refused instead of rerouted to `cs-en`; the samples
  realigned; the bake-off harness and job T1. Detail: translator `DEVLOG.md`, 2026-10-18.
* **Issue pairs refreshed here:**
  * **#13:** version 5 of the report uploaded to Zenodo (K4TEL, 10-17); 13 days to the deadline.
  * **#22:** K4TEL's 10-12 comment applied. The Docling/MinerU bake-off is #22's again, deferred with it, and
    digital-convert#5's Docling records are its first evidence.
  * **#24:** the `v1.3.0-beta` vocabulary asset and the translator reading it.
* **Heads-ups drafted:**
  * #13 for David and Dana (the submission, the names, the Zenodo record);
  * #4 for David (the record texts; submission around 22 October);
  * #72 for Pavel (immutable releases in three repositories, rulesets, archiving the two predecessors).
* **Issue proposals drafted:**
  * a hub umbrella, "Pilot handover: production-test readiness of the six services";
  * "LINDAT services for AMČR: written permission, monitoring, licence switch" (report item 9 had no issue).
* **Not done in this round:** the hub docs listed for round 4 (`docs/k8s_deployment.md`, the workflow pages' sources,
  V-4, the F8 dates, SSHOMP texts).
* **#77 opened** (K4TEL, 12:36) from the umbrella proposal; its pair written. Four findings that shape it:
  * none of the six runbooks starts the published image or gives a fix per error;
  * the translator fetches FastText at run time with no revision;
  * the six `agent-skill` clients retry every 502, and two branches carry another tool's skill;
  * the E2E lane runs `master`'s source, not `test`'s.

  Files delivered in chat.

## 2026-10-18 (evening) — Round 2: born-digital releases prepared; the translator's T1 read; `k8s_deployment.md`
* **Tool repositories** (detail in each DEVLOG):
  * digital-convert `v1.2.0-beta` (#5): bold section titles as headings (`BOLD_HEADING_MAX_SHARE`), lines
    ocr-postprocess could not score keep the converter's values with the stage `partial`, the report's page
    quality over judged lines only. It tags after C4;
  * nlp-enrich `v1.1.0-beta` (#42) and page-classification `v1.9.4-beta` (the loader fix): rows, version files and
    specs; the tags wait for immutable releases (#72);
  * translator: job T1 (7143997) gave the LINDAT baseline (1,230 segments, 0 failed) and ran the live lane (4
    passed). The `ct2` arms failed on a missing CUDA 12 cuBLAS while their stages read ok, and vLLM refused Qwen3.8's
    default batch, so `warm()` now runs a probe generation, the bake-off exits 2 on a variant that measures nothing,
    and T1b re-runs those arms. The LINDAT replace samples, lost in the push, are restored again.
* **`docs/k8s_deployment.md`:**
  * ocr-postprocess's endpoints with `/score_record`;
  * `MAX_UPLOAD_MB`: digital-convert's 200 is now the highest (1.5 GB AMČR originals: raise per deployment), 20× the
    manifest's 10;
  * Table B: ocr-postprocess `PPL_BATCH_LINES` 32 (9.5 GB beside page-classification's 4 GB); digital-convert
    `STAGE_TIMEOUT_S` 360 and `BOLD_HEADING_MAX_SHARE`; page-classification `MAX_PDF_PAGES` behind `/describe`;
    translator `VOCABULARY_PATH`.
* **Issue pairs:** `{72}` (B.2 done, B.3 built, D.1 in the extras job, three releases held for E.2).
* **Cluster:** digital-convert#5's C4 (the samples job in a fresh folder) and `issue5_extras_job.sh` (nlp-enrich#42 on
  an AMČR record; the PyMuPDF label run); translator#4's T1b.
* **Checks:** hub tests 462 passed, 5 skipped (the modules this environment can import).

  Files delivered in chat.

## 2026-10-19 — Round 4: the runbook outline and its check (#77), V-4, the SSHOMP texts at the day's releases
* **Why:** AMČR colleagues run the six services themselves in S2 (#77); the SSHOMP milestone is due 31 October (#4);
  #72's update of 10-19 (immutable releases in all six, both predecessors archived, the first tag rulesets).
* **#77 A.1/A.2:**
  * `docs/templates/skill/serviceREADME.template.md` and `docs/agent_skill_strategy.md` Appendix D: five runbook
    sections (Start with the image, Models and caches, Errors with "What to do", Partial results, Known limits);
  * `tools/runbook_check.py` (stdlib; `--repo`, `--ref`; exit 0/1/2) and `tests/test_runbook_check.py` (8 tests).
    On `test`: 0/6. On the trees delivered on 10-19: 4/6 (nlp-enrich, keyword-extract, digital-convert,
    page-classification); ocr-postprocess and translator need code first (a model pre-fetch; FastText baked into
    the image).
* **V-4 (#51):** the worked example's page categories and line category are registry members (`TEXT`/`PHOTO`,
  `Clear`), pinned by `test_fixture_controlled_values_are_registry_members`. `skos_strategy.md` marks V-4 fixed and F3
  taken, and dates F8 2026-10-15 (`c72b931`), as do `fixtures/e2e/README.md` and `docs/docker_gha_roadmap.md`.
* **The predecessors:** "archived 2026-10-19" wherever the docs name them.
* **Workflow pages:** the six re-read against the current releases; each names the release it was read from.
* **SSHOMP (#4):** `plans/4.plan.md` bumped to the releases of 10-19, with § 0a giving what each release changed in
  its record. Two texts change: `EMhu3X` (the ATRIUM record as input and as the TEITOK layout) and `CizIUW` (the
  published vocabulary, a self-hosted language model, the Qwen3.8-27B licence row); the others change their version
  only. Submission set for 22 October.
* **Issue pairs and digests:** `{72}` (immutable releases, archives, the ruleset in 2 of 6, the label run's
  2,509/2,514), `{77}`, `{67}` (R7's items met; release trust left), `{51}` (F3, F6, F8, V-4 closed); the digests
  of #4, #22 (the first heading counts against Docling), #24 and #16 (new copies of documents already listed).
* **Checks:** hub tests 425 passed, 6 skipped; ruff clean; `mkdocs build --strict` green;
  `revendor_shared.sh --check`: 145 in parity, 0 drifted.

  Files delivered in chat.

## 2026-10-20 — Two new hub issues: the documentation overhaul (#79) and CI governance (#81)
* **Why:** motyc opened #79 (10-19; #80 closed as its duplicate) and #81 (10-20), both for K4TEL in the Q4
  milestone. On ocr-postprocess#5 he moved the editorial work to #79, so #5 can close.
* **#79, found:**
  * four READMEs are over 1,100 lines (page-classification 1,927); most headings carry emoji in ocr-postprocess
    (24 of 31), page-classification (27 of 30) and the translator (23 of 37); none of the six has a layered `docs/`;
  * 26 in-page links are broken because GitHub keeps U+FE0F in heading ids (13 of them in ocr-postprocess);
  * the hub's `docs_site/tools/page-classification/` and `tools/translator/` (10 pages, 2,369 lines) hold tool
    manuals that the issue gives to the tool repositories: a decision before those two tools.
* **#81, found:**
  * `api-contract.reusable.yml:77-84` turns "nothing collected" into success, and `build-and-push` publishes
    without waiting for the container probe;
  * `docker.yml` and `release.yml` run independently on a tag, and no release records an image digest;
  * the E2E lanes record no digests or source SHAs, and four repositories re-scan the base image instead of `-api`.
* **Issue pairs:** `{79}` and `{81}` written; no other file changed.

  Files delivered in chat.

## 2026-10-20 (later) — #4 corrected after motyc's review; his answers on #6 and #17; #81's release cases
* **Why:** motyc answered three threads on 10-19 (22:22 – 23:16) and approved #4's texts with corrections; checking
  the six repositories' releases against GHCR found two releases without images and one image without a release.
* **#4:** the four corrections applied to every appendix of `plans/4.plan.md` (§ 0b): component licences stated with
  their use and terms, and no output licence inferred from them; statistical vs vocabulary-controlled keywords (the
  latter experimental, not evaluated); ALTO word coordinates vs positions estimated from born-digital lines; PDF
  geometry vs office structure. ocr-postprocess's record names `v1.12.1-beta`. Submission stays 22 October.
* **#6:** the 10-02 rule is not adopted. motyc asks for a schema proposal that records evidence, processing policy and
  output rights separately (JSON Schema, RO-Crate 1.2 / Process Run Crate 0.5, REUSE), with a migration for
  `provenance.license`; `atrium_rocrate.py` should stop exporting the calculated licence as the root dataset's. The
  PyMuPDF label run (10-19) closes that evidence gap. The proposal is next round's.
* **#17:** one `0xSpVP` update by motyc after #4, from his step table; #17 closes when it is public.
* **#81:** ocr-postprocess `v1.12.0-beta` and nlp-enrich `v1.1.1-beta` were published without images (their Docker
  test steps failed); keyword-extract's first `v1.4.0-beta` tag promoted images before its release check failed.
  Recorded in § 3 as evidence for the release semantics.
* **Dev logs:** `{4}`, `{6}`, `{17}` pairs and the `{81}` digest. No code changed.

  Files delivered in chat.

---
_Timeline index refreshed 2026-09-07 against live `test`/`main` HEAD, the current release/CI/issue state of all
six repos (including direct CI-log inspection of the failing `e2e-digital-smoke.yml` run and its tracking issue
#49), and `docs/docker_gha_roadmap.md`. Nothing removed from the issues themselves (per #29); this file is a
derived reading aid in `agent_dev_logs/`._

## 2026-09-08

- **#51 SKOSification of internal data — DARIAH Vocabs standards** — split the issue in two and
  acted on the half that was never blocked. The namespace request stays deferred to @petrpajdla's
  18-month project per @motyc; the internal SKOS alignment he called "definitely desirable" is
  built. New hub-canonical `docs/templates/shared/atrium_vocab.py` (+ `.schema.json`) declares the
  six ATRIUM-authored label sets — page categories, line categories, quality bands, coarse entity
  types, CNEC codes, harmonisation themes — that previously lived in four repos in four different
  forms; vendored to all five tool repos and enforced by `para-drift.reusable.yml`.
  `vocab_build.py --skos` emits `union.skos.ttl` (5,594 concepts / 55,188 triples) using the
  sources' own URIs, so ATRIUM mints nothing that would later need migrating. `vocab_sources.py`
  stops discarding `closeMatch`/`broadMatch`/`relatedMatch`, and harvests TEATER's AAT citations as
  `dcterms:source` rather than as mappings. `vocab_manager.resolve_pid()` makes `entities[].pid`
  fillable for the first time since schema 1.0. Strategy: [`../docs/skos_strategy.md`](../docs/skos_strategy.md).
  Three defects recorded there, one of them live: `DROP_CATEGORIES` matches nothing on the OCR path
  because `lines[].categ`'s two originators emit disjoint label sets (V-1, documented not fixed —
  it changes what the model reads).

## 2026-09-09

- **#31 AGENT SKILL — API service per repo** — re-aligned all five `agent-skill` branches with
  their `test` branches and repaired the validation CI. The previous sync (2026-09-08) was real;
  `test` moved the same morning with the #51 SKOS work and dependency pins, putting
  `skill_drift_check.py` back to **0/5 aligned** within a day. Ported everything it flagged —
  including `atrium_document.schema.json`, whose one #51 blob was missing from all five — and
  newly vendored `atrium_vocab.py` + `atrium_vocab.schema.json`, absent from every skill branch
  because each importer guards with `try/except ImportError` and so degraded in silence. Now
  **5/5 aligned**, with three reviewed divergences declared in the tool rather than remembered.

  Three defects surfaced that no check was looking for. **(1)** All five `skill-validate` callers
  passed only `client-script`, so `app-import` fell back to `service.api` — wrong for
  alto-postprocess (`service.text_api`), whose step 4b had import-skipped on *every* run behind
  the `::warning::` that exists to stop a skip reading as a pass — and `primary-endpoints` fell
  back to `""`, disabling the primary-endpoint assertions in both 4a and 4b everywhere. The hub's
  caller template already carried both; `31.digest.md`/`31.plan.md` recorded the situation
  backwards, asserting the template was stale and the callers correct. **(2)** alto's skill-branch
  API container could not start: `service/text_api.py` imported `atrium_document` at line 21 with
  only `service/` ever added to `sys.path`, so `python service/text_api.py` — the compose `api`
  entrypoint — died at `ModuleNotFoundError`. Reproduced, then fixed by the port. **(3)** The
  issue-#55 container contract was gone from all five: no `HEALTHCHECK`, no `STOPSIGNAL`, no
  `--timeout-graceful-shutdown`, while `service/healthcheck.py` shipped inert on four branches,
  was missing outright on nlp-enrich (the cause of that repo's red run), and nlp-enrich's
  `service/README.md` documented the behaviour as live throughout. The `Dockerfile` /
  `docker-compose*` content allowlist is what hid it.

  Also: translator and llm-enrich now actually mount the `/frontend` their READMEs had advertised
  for six weeks, via an `.exists()`-guarded block that is a no-op elsewhere and so forward-merges
  to the default branches; llm-enrich's page, which had been left behind by the service redesign
  and answered 422 on every text submission, is rewritten against the live envelope.
  `skill_drift_check.py` gained a missing-`service/`-file check (it had called nlp-enrich clean
  while CI failed on exactly that), an issue-#55 container-contract check, and
  `DOCUMENTED_DIVERGENCES`. Strategy §5's claim that CI catches a false `/frontend` mount is
  corrected — it cannot, and did not. Full detail: `digests/31.digest.md` · `plans/31.plan.md`.

## 2026-09-11

- **#62 Build, release, run — retire the E2E entrypoint overrides** (with
  [alto#50](https://github.com/ufal/atrium-alto-postprocess/issues/50)) — roadmap **B9** closed, the
  last live §2.1 breakage and the sharpest build/release/run violation in the register: *a release
  artefact that re-resolves its own pinned dependency at run time.* Local and unpushed: 8 files
  across three repos.

  **The finding that resized the issue by an order of magnitude.** B9's second sentence — "E2E
  overrides every image's `--entrypoint`, so no Dockerfile ENTRYPOINT is ever exercised anywhere in
  CI" — is true as written and reads like a workflow rewrite. **Three of the four overrides were
  exact no-ops**: each replaced the image's real `ENTRYPOINT` with a command byte-identical in
  effect to the `ENTRYPOINT` it replaced. They cost nothing at runtime and everything in assurance —
  the lane *reported* that it never exercised a real entrypoint, and in three cases it silently did,
  with nothing in the file distinguishing them from Stage 2, which was doing real harm. Stage 1 had
  been running with no override for the life of the workflow and was the proof all along.

  **The expensive half had already landed.** alto#50 (`6ddabf7`) retired `alto-tools` rather than
  re-pinning it — the two code paths this ecosystem used are vendored into `alto_tools.py`,
  attributed in the README's "Vendored code 📦" section and `LICENSES/alto-tools-Apache-2.0.txt`,
  with the layoutreader clone pinned by commit in the same pass — and hub `6ba4807` dropped the
  Stage 2 `/bin/sh` shim, the `pip install` and the `PATH` re-export. Run
  [#130](https://github.com/ufal/atrium-project/actions/runs/34567086963) is green on that, Stage 2
  executing in 56 s. So this round is the three deletions, the arguments they expose, a guard, and
  the rider nobody owned. **Both `62.digest.md` and `62.plan.md` were a day stale and described a
  file two commits gone — every line number in the issue body (`:245`, `:272`, `:274`, `:289`,
  `:311`, `:336`) now points at something else.** Both refreshed against `test` HEAD.

- **The check the "they're no-ops, just delete them" framing would have skipped.** This lane defaults
  to `image-tag: latest` — **the last RELEASE of each tool, not `test`**, as the workflow's own
  header note is emphatic about. So reading `Dockerfile` on `test` proves nothing about what the lane
  will pull, and the deletions are only sound if the *published* images carry the entrypoints being
  fallen back on. Verified at each repo's newest release tag before landing: translator **v0.10.5**
  `["python", "main.py"]`, nlp-enrich **v0.20.1** `["python", "run_pipeline.py"]`, llm-enrich
  **v0.6.3** `["python"]` (`remote`). All three match. That was the single way this could have broken.

- **The trap that is invisible to every static check.** With the interpreter forced as the entrypoint,
  `main.py` was argv[1] *to Python*; without it, `ENTRYPOINT ["python", "main.py"]` already supplies
  the script, so leaving `main.py` in the command passes it as an argument *to* `main.py`. Stages 3
  and 4 drop the script name with the override; Stage 5 **keeps** `openrouter_client.py`, because
  llm-enrich's `remote` entrypoint is the bare interpreter and the script really is its first
  argument. All five commands were rendered as the shell will see them to confirm the
  arguments-only shape — reading the YAML is not enough, and the E2E run remains the real proof.

- **New guard: `tests/test_e2e_entrypoints.py`** (29 tests; hub suite 81 → 110), picked up for free
  by `hub-self-check.yml`'s existing `shared-tests` job. Asserts that no step's `run:` body overrides
  a container entrypoint unless the `(workflow, step)` pair is declared in an `ALLOWED_OVERRIDES` map
  *with a reason* — the issue's own "say why in a comment rather than leaving a silent override",
  with CI behind it — and that no `docker run` installs a dependency at run time, matched per logical
  line so a legitimate runner-side install in the same step is not implicated. **Parsed, not
  grepped**, so the comment blocks explaining the removal are not themselves offences. Deliberately
  *structural* rather than the issue's literal `grep -c "pip install" == 1`, which is brittle in both
  directions: red the day a second legitimate runner-side install appears, green if that one line
  ever moved *into* a container command. Both checks were confirmed **red** against purpose-built
  breakage — including the verbatim historical Stage 2 shim — before being trusted.

  A trap the issue sets for itself, recorded because it will catch the next person: `grep -c --
  "--entrypoint"` counts **comments**. Prose explaining the removal breaks the acceptance criterion.
  Both the existing Stage 2 block and the new Stage 3 block say *"entrypoint override"* and never
  spell the flag; the acceptance greps return **0** and **1**.

- **The orphaned rider, closed by fixing it.** K4TEL's comment on #62 named the bullet nobody could
  satisfy — "every `git+` requirement in the ecosystem carries an explicit ref" covers `flexiconv` in
  nlp-enrich and llm-enrich, *"which can't be fixed from this repo and have no issue in either.
  Either open two one-liners or strike the bullet."* Both framings accept the work not getting done;
  taken as a third option since both repos were in hand. Both now pin `@v0.3.10` — a published tag
  rather than a bare SHA so the intent stays readable — with the resolution recorded beside it
  (`a982b88f…`; `main` is ahead at `a4f0fd9…`, untagged), the way `workflow_lint.py` already requires
  for action SHAs. An ecosystem-wide sweep for `git+` / `git clone` now returns those two pinned
  lines and nothing else: **factor II is green.** Blast radius stated rather than assumed — no
  Dockerfile installs either file, only llm-enrich's `scheduled-smoke.yml` does and behind a
  `|| echo` fallback, and both repos' `test_flexiconv_convert.py` *skip* when the tool is absent, so
  llm-enrich's nightly is the only place a bad pin would ever surface.

- **The successor finding, named and not folded in.** Every stage still runs the image's *interpreter*
  against a *fresh checkout* (`-w /workspace/work/atrium-<tool>-main`) rather than the image's `/app`,
  so a source change that never reached the published image still passes E2E — same class as B9, other
  axis, arguably larger. It is also **why the entrypoint overrides looked harmless for so long**: with
  `-w` pointing at the checkout, the forced interpreter and the real entrypoint resolved the same
  relative script, so nothing ever misbehaved. This round is a prerequisite for closing it rather than
  a partial fix (once `-w` goes, `ENTRYPOINT ["python", "main.py"]` resolves `/app/main.py`, the
  desired end state), and it needs its own issue. Whether the lane should instead migrate onto
  `docker-build-smoke`'s proven `load: true` + `probe-targets` mechanism (#55) stays undecided.

  Still open: the E2E dispatch at both `latest` and `test`, which is the one thing no local check can
  supply; a deliberate `ENTRYPOINT` break to confirm the lane is now sensitive to what it claims to
  test; and closing alto#50 (🟢 since 2026-09-11) on GitHub. Full detail:
  `digests/62.digest.md` · `plans/62.plan.md` · `docs/docker_gha_roadmap.md` §9.

## 2026-09-16

- **The release gate blocked a second repo, for the same three CVEs, and the fix had never been ported.**
  `atrium-nlp-enrich` `v0.20.2` (run 34970419474) failed *"Fail the release on fixable CRITICAL
  vulnerabilities"* on **all three** matrix targets — `perl-base` 5.40.1-6 carrying CVE-2026-13221,
  CVE-2026-42496 and CVE-2026-8376, all fixed upstream in 5.40.1-6+deb13u1. Promotion is
  `if: success()`, so the release published **by digest only**: `:0.20.2` and `:latest` were never
  applied.

  The gate is `if: startsWith(github.ref, 'refs/tags/')`, which is why the identical commit `0aaff7e`
  passed on `master` and on `test` and failed only on the tag — the failure is invisible right up until
  a release. `atrium-translator` had hit this on 2026-09-13 with `v1.0.0-beta`, fixed it with a
  cache-bust-anchored `apt-get upgrade` (`Dockerfile:15-42`, naming these exact CVEs), and released
  `v1.1.0-beta` green on 09-14. `grep -rn "apt-get upgrade" atrium-*/Dockerfile` matched **translator
  alone**: the remaining four repos were each one tag away from the identical failure.

  Ported to nlp-enrich, llm-enrich, page-classification and alto-postprocess, merged into the existing
  apt layer so there is one `apt-get update` per image. `tests/test_dockerfile_security_layer.py` pins
  the two invisible properties — the layer sits below the `ATRIUM_RUNNER_REF` `ENV` (or `cache-from:
  type=gha` serves it forever and it silently stops patching) and above `USER atrium` (apt needs root)
  — and was **verified by breaking it**, twice, per this ecosystem's standard.

  Promoted to **para-drift canonical file #17** (`docs/templates/shared/MANIFEST.json`), which is #59's
  machinery doing exactly what it was built for: one manifest row plus one `ruff.toml` entry, and all
  three consumers pick it up. Made a ruff-format fixed point at line-length **100 and 120** so a missing
  exclude cannot split it into two variants the way it split `test_document_originators.py` on 08-05.
  nlp-enrich bumped `0.20.2` → `0.20.3`; the `v0.20.2` tag is left where it is.

- **`--best` cannot move to `v*.4` yet, and the reason is upstream.** All five `v*.4` revisions of
  `ufal/vit-historical-page` serve the **same** `regnety_160` checkpoint — identical 322,925,148-byte
  `model.safetensors`, `"architecture": "regnety_160"` in every `config.json` — against a correctly
  heterogeneous `v*.3` control (v1.3 `tf_efficientnetv2_m`; v2.3 ViT `hidden_size` 768; v5.3 ViT 1024,
  1,214,854,652 B). A bogus `@v9.9` is rejected, so the refs exist; they just do not hold what
  `REVISION_TO_BASE_MODEL` declares. Only `v4.4` is what its name says.

  This would have failed **silently**: `run.py --best` and the API's `version="all"` would average one
  model with itself five times, return well-formed Top-N predictions, and report "Ensemble (Average of
  5 Models)". `tests/test_best_ensemble_distinct.py` is the standing guard (static half offline, Hub
  half skipping on any transport error so it cannot flake);
  `data_scripts/unix/hf_reupload_v4_revisions.sh` is the repair — dry-run by default, and it refuses to
  push a checkpoint whose `config.json` disagrees with the registry, which is the check that was missing
  the first time.

  Also settled while here: `model_accuracies_new.csv` is **not** stale. It records a different
  namespace — the per-candidate sweep (`v7.3.1` = regnety_160) — while the published ensemble renumbered
  the five winners (`v4.3` = regnety_160). The two collide on `v1.3` and `v4.3`, and exact-key-first
  resolution is what keeps it correct. Documented in `model_registry.py` rather than "fixed".

- **The `agent-skill` branches were fetched for the first time, and three are broken as shipped.**
  `skill_drift_check.py` had never run against them (no clone had `origin/agent-skill`), which is
  #59's last unchecked box. It reports **0/5 aligned** — and once its two blind spots were closed
  (relative imports were skipped outright; package submodules and `subprocess`/shell invocations were
  unrepresentable), **seven genuinely missing files**, each verified by hand:
  nlp-enrich lacks `api_util/{document_hook,teitok_read,validate_teitok_xml}.py`; llm-enrich lacks
  `api_util/{doc_to_visual_md,layout_md}.py` — and its own `SKILL.md:130` tells the agent to run
  `api_util/xml_to_md.py`, which imports `layout_md`; page-classification's `run.py` imports
  `atrium_paradata` and `yolo_classifier`, neither on the branch.

  The mirror-image problem is now fixable too. `skill_ify.py`'s `derive()` was a pure **denylist** —
  it subtracted `TRIM_DIRS` from the whole default tree, so anything nobody named survived, and `plan`
  reported **"0 to delete" for every repo**. It now intersects against the same reachability closure,
  and `OVERLAY_DIRS`' bare `"service/frontend"` prefix (which had been protecting the dev-only
  `service/frontend-lindat/` on three branches, against §5) carries its trailing slash. Canonical
  para-drift files are deliberately exempt: they are held for ecosystem parity, not because a service
  imports them. Report: `skill_branch_report.md`.

- **Records corrected against the trees, not the logs.** `53.plan.md`'s three §A "false claims" and its
  §C amber all verify as fixed. `58.plan.md`/`58.digest.md` said `HOST` has no CI probe;
  `docker-tool.reusable.yml:553` is one. `59.plan.md` said "Closed" of an issue that is open on GitHub.
  `35.plan.md` was stale in every bullet but one, and its last acceptance gap — *the manifest carries
  it* — closed when `docs/templates/k8s/atrium-service.deployment.yaml` gained the per-repo constraint.
  translator's DEVLOG cited two files that were never written; page-classification's claimed it had no
  digests/plans/issues while all three existed.

  Still open and **not** closable by a file change: #58's deliberate-breakage run, #62's `image-tag:
  test` dispatch and entrypoint break, the `-w /workspace` successor issue, and #55's partner
  acceptance. Drafted comments: `issue_closure_notes.md`.

- **#54 FREEZE + #51 SKOS — the follow-through, and a record that had been wrong for a week.**
  `bbc8fde` landed §A (the tightened `required`/`anyOf`/`allOf`) and §B (`atrium_rocrate.py`,
  `docs/rocrate_export.md`) at **18:56** on 2026-09-09. `54.plan.md` and `54.digest.md` were
  committed at **18:57**, still reading 🔴 NOT DONE for every row, and `DEVLOG.md` has never
  mentioned RO-Crate at all. The five tool repos followed that night, `v1` was moved, and the issue
  still carries a comment saying "nothing pushed". Everything below is what that record said was
  outstanding — plus three things it did not know.

  **The fixture pass was the live defect, and it was bigger than the list.** An invalid *baseline*
  latches and demotes each stage's own-output gate from `raise` to `warn`, so for a week the freeze
  was weakening the exact gate it exists to strengthen. §A.4 enumerated ten baselines by hand; an
  AST sweep validating **every dict literal carrying a `schema_version` key in every `test_*.py`
  across all six repos** found **twelve**, and the four extras were the interesting ones:
  `nlp-enrich/tests/test_api_service.py`'s goes through a service endpoint, and two of them
  (`alto/tests/test_document_hook.py`, `translator/tests/test_atrium_document.py`) are
  *deliberately*-invalid fixtures that were invalid for **more reasons than the one they test** —
  an inherited-defect test that passes whether or not its check still works.
  `nlp-enrich/tests/test_document_hook.py` had already named that discipline in a comment; the
  other two now follow it.

  **`atrium_rocrate.py` had zero callers.** Vendored byte-identical in six repos, registered in
  `MANIFEST.json`, drift-gated, selftested — and not imported by any pipeline, service or CLI
  entrypoint, in no `Dockerfile`, in no release bundle. §B.3 chose hub-canonical distribution and
  got it; "distributed" turned out not to mean "reachable", and the DMP's WP3 RO-Crate commitment
  was a module nothing could invoke. `run_pipeline.py --rocrate-out DIR` (alto) is the first caller,
  after the fact over records already on disk so it stays off the hot path — which is what keeps it
  from quietly reversing the PROV-O/CIDOC-CRM rejection at 1.2M-page scale. Three release bundles
  now ship it.

  **F3 was not cosmetic.** The example fixture carried four values `atrium_vocab` does not know, and
  the exporter mints a `DefinedTerm` per controlled value — so each was a published identifier for a
  concept nobody declared. Fixed, with a test that fails on the old values.

  **F5.** `derived_from` widened to string-OR-`{ref, sha256, bytes}` so a crate can name a `hasPart`
  it can verify. Additive under versioning rule 1: `add_derived_from()` still writes a bare string
  unless given a checksum, and `derived_from_ref()` is the single reader both shapes go through —
  `str()` on the object form would have named a file that does not exist. Paradata now records the
  exact commit (`GITHUB_SHA`) beside the moving `runner_ref`; it is platform-supplied, so it joins
  `_NOT_OPERATOR_KNOBS` rather than being advertised in `.env` as a knob that does nothing off-CI.
  **F6**: the hub was the only repo without a `CITATION.cff`.

  **#51's behaviour fixes, both taken.** **V-1**: `DROP_CATEGORIES` was `digital-convert`'s two
  labels only, and alto-postprocess emits a disjoint set — so on the OCR path the filter matched
  *nothing* and every garbage line reached the model. It now filters on
  `UNTRUSTWORTHY_LINE_CATEGORIES`. **This changes what the model is shown**, which is why it waited
  for an owner. The suite never caught it because every fixture used the digital-born labels;
  `"Trash"` is the one label only alto emits, so the new tests discriminate.
  **V-2**: `collect_images()` took every `os.listdir` entry, so it raised `NotADirectoryError` on
  this repo's own `small_data_samples/` — and a stray *directory* would not have raised at all, it
  would have shifted every class index out of step with `model_registry.CATEGORIES`. Silently
  mislabelled training data is the worse half. `_advise_category_drift`'s docstring had prescribed
  the exact fix and said it was not applied; it now records that it was.

  **#51 F6, and the defect it surfaced.** `enrichment.items[].teater_category_uri` carries the source
  concept's own URI, populated through `vocab_manager.concept_index()` and **never** through
  `_settings.nested_keep` — that path serialises into the model's system prompt, and a provenance
  field must not change model behaviour. Wiring it exposed **V-5**: `teater_category` holds a
  *source* label (`kostel`), not one of the eleven ATRIUM themes, and both `validate_labels` and the
  crate read it as a theme — so the exporter was minting `w3id.org/atrium/theme/kostel`, an
  ATRIUM-authored identifier for an **AMCR** concept, against `skos_strategy.md` §3. The crate now
  prefers the source URI as a term's `@id` and mints nothing. The contract question — which of the
  two the field should hold — is recorded, not decided.

  **F3 (translator), half taken.** `load_vocab.py --from-flat` rebuilds the vocabulary from
  nlp-enrich's committed artifacts instead of harvesting: the duplicate harvester stays, but
  reproducing the shipped CSV no longer requires running it. The regenerated file is the five-column
  provenance form its own writer had supported for weeks without ever being rebuilt — and is **159
  terms lighter** (24 gained, 11 retranslated), the reproducibility-vs-coverage trade V-3 names.
  Worth a second look if those terms matter; the lever is the pinned TEATER snapshot ref, not this
  path. **F8**: deleted the orphaned `fixtures/e2e/VOCAB/teater_nested_vocab.json`, which the README
  had described as removed since 2026-08-19 while the file sat on disk.

  Also: `atrium-llm-enrich/scripts/revendor_shared.sh` deleted — a hand-written 9-entry list
  omitting `atrium_rocrate.py`, `atrium_vocab.*` and three contract tests, so a clean run of it did
  not mean para-drift would pass. Exactly the drift class `MANIFEST.json` (#59) exists to kill, and
  the only local copy in the ecosystem. page-classification's `CONTRIBUTING.md` called the schema
  tightening a "breaking change" while `document_schema.md` argues at length that it is not;
  reworded to "stricter validation", which is what it is.

  `docs/templates/workflows/update_issues.sh` exported a **placeholder** token (52 bytes, with a
  literal `...` in it) that shadowed the `-z` guard four lines below, so the guard could never fire
  and a missing token surfaced as an opaque API failure. Removed. `skos_strategy.md` §7's "it should
  be revoked" **overstates it**: the file has one commit in history and the value was elided in that
  commit too — no live credential was ever committed, and there is nothing to revoke.

  Verified: hub 174 + 139; alto and page-classification green; nlp-enrich 881, llm-enrich 884,
  translator 606. `revendor_shared.sh --check` in parity across all five repos, all six committed in
  one window. `atrium_rocrate.py --selftest` clean and byte-identical across processes.
  **Still open on #54: the freeze tag** — distinct from `v1`, and a remote action.

- **#57 GH PAGES — design refreshed, nothing built** (by decision). Every premise re-verified:
  `has_pages` false on all six, no site scaffolding anywhere, corpus **223 files / ~50,900 lines /
  ~2.9 MB**. Five corrections folded into `57.plan.md` (marked ⚡): reuse **#59's `MANIFEST.json`
  pattern** for `docs/site.yml` rather than inventing a second registration convention — it landed
  after this plan was written and already solves the same problem; the **`vit` default branch is a
  prerequisite, not a footnote**, since Pages publishes from the default branch; permissions are
  tighter than recorded (`admin: false` on **all six**, `maintain: false` on the hub and llm-enrich),
  so the `actions/configure-pages` path is the only path for every repo; **the hub has no
  `CONTRIBUTING.md` of its own**, only the template the five vendor, which changes what its
  Contributing page renders; and `atrium-page-classification/README.html` (178 KB, stale, at repo
  root) needs a decision before a generator emits a competing HTML tree.

## 2026-09-18 → 2026-09-19
- **#57 GH PAGES — the first thing actually built, after two design-only rounds.** `8bdc5b4 docs:
  added GH pages` (then `05f3a8b docs fixed tables`) put `mkdocs.yml`, `PAGES_SETUP.md`, `INDEX.md`,
  **38 `docs_site/` draft shells** and seven `_generators/` scripts on the hub. Five orphan
  `gh-pages` branches were pushed, one per tool repo, each holding a static landing card
  (`index.html`, `404.html`, `assets/style.css`, `.nojekyll`, `README.md`). Pages was switched on for
  page-classification, translator and nlp-enrich the same day; **alto-postprocess got the branch but
  not the setting**, and is still dark.

## 2026-09-21
- **#57 GH PAGES — the hub's Pages was switched on against the wrong source and broke.** stranak
  enabled Pages on `atrium-llm-enrich` (`gh-pages`, green) and on `atrium-project` — the latter
  pointed at **`main` / `/docs`** with the legacy Jekyll builder. Run `35582651532` fails on a
  **Liquid syntax error** at `docs/docker_gha_roadmap.md:79`.

  The root cause is a defect class the #57 survey missed: **Jekyll renders Liquid over all markdown,
  inside fenced code blocks and inline code spans too**, so every quoted GitHub Actions expression is
  read as a template variable. Nine occurrences in two hub files (`docker_gha.md:213`;
  `docker_gha_roadmap.md:79,80,92,99,190,252,414,437`); only `:79` hard-fails, the other eight would
  render empty.

  **The red build is load-bearing and must not be "fixed" in place.** `/docs` is the hub's canonical
  internal tree; a *green* Jekyll build from it publishes `docs/arub-p_contacts.md` — five ARÚP/ARÚB
  partner email addresses — plus `plan_repo_review.md` and the 97 KB internal roadmap. The failing log
  already reaches `Rendering: arub-p_contacts.md` and dies four files later. Nothing leaked, by
  accident rather than by design. **Order: move the source off `/docs` first, escape the Liquid
  second.**

  Landed: `.github/workflows/pages.yml` (`mkdocs build --strict` on every event; `mkdocs gh-deploy
  --force --no-history` to `gh-pages` only on push to `main`; 07:00 cron), `tools/docs/requirements.txt`
  (mkdocs <2 / material <10 / pymdownx <13 — Material warns on every build that MkDocs 2.0 removes the
  plugin system this site uses), `/site/` in `.gitignore`, and
  `validation: links: anchors: warn` in `mkdocs.yml` — **without which `strict: true` never checked the
  broken anchor its own header comment cites as the reason for it**, because MkDocs defaults anchor
  validation to `info` and `--strict` promotes warnings, not info.

  **`actions/configure-pages` was ruled out on evidence.** §A.3/§G's claim that it is "the only path —
  for every repo including the hub" was **wrong when written**: its `findOrCreatePagesSite` GETs the
  existing site first and returns it, POSTing `build_type: workflow` only when that GET fails. On a
  repository already enabled as a *branch* source it is a no-op. One owner-level dropdown is what is
  needed, on the hub and on alto-postprocess.

  Also: the **40 sibling links** on the five landing cards (4 per page × `index.html` + `404.html` × 5)
  pointed at `atrium-project/tools/<short>/`, a site that did not exist — 90 hub links across the five
  branches, all 404. The sibling four now point at `https://ufal.github.io/<slug>/`, the neighbour's
  own published page. The card's own four hub links stay on the hub deliberately. `make_stubs.py`
  `pipeline_html()` is the single place this is decided.

  Corrections folded into `digests/57.digest.md` and `plans/57.plan.md`: ten claims, one wrong on its
  own terms (above), the rest overtaken. §G's `pages-stub.reusable.yml` + per-repo caller is **struck**
  — the stubs shipped as static files and a reusable has nothing to build. `docs/site.yml` is listed by
  `INDEX.md` but **has never existed**, so its "38 = 38 = 38" had two terms. All seven `_generators/`
  files are committed, contrary to `INDEX.md`'s claim they should not be. Corpus re-measured at the
  default branches: **252 markdown files, 4,581,156 B**.

  **Then the legacy build itself was fixed, rather than merely worked around.**
  `pages-build-deployment` is a built-in job, not a workflow file here, so the only two levers are
  what lives under `docs/` and where the source points. `docs/_config.yml` takes the first:
  it excludes the three sensitive/internal files, `docker_gha.md` (its one `{{version}}` resolves to
  the empty string rather than raising — the page would ship silently claiming `type=semver,pattern=`)
  and `templates/` (vendored code and «placeholder» skeletons, not documentation). Nine reviewed files
  still publish, all clean of Liquid and of any address. **No source file was edited** — the markdown
  is correct, and `{% raw %}` or entity-escaping would corrupt GitHub's own rendering of it.

  This is §F's "explicit, tested step" arriving early. `tests/test_docs_pages_exclude.py` is
  bidirectional in the #59 sense — every exclusion names a file that exists, every file under `docs/`
  is excluded or reviewed — plus two assertions that would each have caught this incident: no
  publishable file may carry a Liquid construct, none may carry a partner address. Scoped to the two
  ARÚP/ARÚB domains, **not** "any email address", per §F's own warning. All six checks were
  deliberately broken and confirmed to fail before being trusted.

  Reproduced locally on `jekyll 3.10.0` / `liquid 4.0.4`, the versions the Pages image pins:
  byte-identical error, and the fenced build exits 0 with the excluded files absent. The trap worth
  recording: the reproduction needs `jekyll-optional-front-matter`, which GitHub Pages forces on —
  without it, front-matter-less `.md` is copied as a static asset, Liquid never runs, and a plain
  `jekyll build` **passes**.

  Verified: `mkdocs build --strict` exits 0 (mkdocs 1.6.1 / material 9.7.7 / pymdownx 12.0.1);
  `workflow_lint.py` OK with `pages.yml` in scope; hub suite **164 passed, 4 skipped** (141 + the 23
  new); `ruff` clean; `make_config.py` still regenerates `mkdocs.yml` byte-identically. **Not**
  verified: any live URL — `ufal.github.io` is blocked by the authoring environment's egress proxy, so
  every claim about a serving site is read from `pages build and deployment` run conclusions, not from
  the page.

- **#57 GH PAGES — the Pages folder moved from `/docs` to `/ (root)`, and the fence went inert.**
  Run `35612083327` reports `Source: /github/workspace/.` and **`Configuration file: none`**. Jekyll
  reads the `_config.yml` beside its source, so `docs/_config.yml` — merged that morning — stopped
  being consulted the instant the dropdown changed. Bypassed, not broken.

  **The blast radius went from 13 files plus `templates/` to every tracked file**, including all 79 of
  `agent_dev_logs/`, which `57.plan.md` §E says are never published and which hold 49 issue exports,
  several of them open memos to named individuals. Files carrying an email address went from 2 to
  **5** — `digests/project_state_1307.md`, `digests/project_state_2706.md` and
  `issues/2026-06-12.21.issue.open.md` were never in the docs-scoped fence's reach. Files carrying a
  Liquid construct went from 2 to **9**.

  **One of those nine is `PAGES_SETUP.md:66`, written earlier the same day**, which quotes the failing
  Liquid expression verbatim in a fenced block. Documenting the error reproduced it. Recorded plainly
  rather than quietly fixed: the corpus is *about* CI, so it is full of `${{ … }}`, and under a Jekyll
  build every markdown file in it is a loaded gun.

  **The real lesson is about scope, not about one more exclusion.** A fence pinned to one folder is a
  fence only while that folder is the source, and the source is a repository setting that changes
  without a commit, a review or a notification. So: `_config.yml` at the repository root is written to
  be correct under the wider setting; `docs/_config.yml` is kept for the narrower one; neither depends
  on the other; and `tests/test_pages_exclude.py` (renamed from `test_docs_pages_exclude.py`) checks
  both, because the next move of that dropdown will not announce itself either.

  The root fence excludes `agent_dev_logs`, `docs`, `docs_site`, `INDEX.md`, `PAGES_SETUP.md`,
  `fixtures`, `tests`, `tools`, `scripts`, `mkdocs.yml`, `ruff.toml` — Jekyll skips `.`/`_` entries on
  its own. **`README.md` is the only file published**, and `jekyll-readme-index` makes it the site
  index, so <https://ufal.github.io/atrium-project/> serves something true at last and the **20
  hub-root links** on the five stub cards resolve. The 40 deep `…/tools/<name>/` links still need the
  real site.

  The guard now compares against `git ls-files` rather than the filesystem — the Pages builder sees a
  fresh clone, so gitignored build output (`site/`, `stubs/`) is not there. It caught that itself on
  its first run, which is the cheapest possible evidence that a bidirectional check earns its keep.

  Verified against `main` at `ffa3053` by `git archive` into a scratch tree: `jekyll 3.10.0` /
  `liquid 4.0.4` with the plugin set github-pages forces reproduces the failure, and the same build
  with the root fence exits 0 with `README.md` → `index.html` as the *entire* output — zero addresses,
  zero `agent_dev_logs/`, zero `docs/`, zero vendored code. Five deliberate breaks of the new guard
  (drop `agent_dev_logs` from the list, add a tracked top-level file, put Liquid in `README.md`, put a
  partner address in `README.md`, delete the fence) each fail as designed.

## 2026-09-21 (later)
- **#57 GH Pages — the infrastructure finished, and the content became the problem.** Re-measured from
  every repository's `pages build and deployment` runs rather than from prose: **all six sites serve,
  all six sources are `gh-pages` / `/ (root)`, every build green.** The hub's
  [run 35614832294](https://github.com/ufal/atrium-project/actions/runs/35614832294) (14:50 UTC,
  `head_branch: gh-pages`) publishes `f9d77d1`, *"Deployed ec06086 with MkDocs version: 1.6.1"*, 87
  files, written by `pages.yml` exactly as designed. Both owner-level dropdowns the plan listed as
  outstanding are done.

  **Two records were wrong and are corrected rather than overwritten.** `atrium-alto-postprocess` was
  never "off, never built" — its `pages-build-deployment` workflow dates from 2026-09-19 08:22 UTC
  with three successful runs, i.e. it was enabled alongside its siblings and the claim was wrong when
  written. And `agent_dev_logs/` holds **23** issue exports, not 49; the full count is 24 digests, 24
  plans, 23 exports, 6 `project_state_*` snapshots, `DEVLOG.md` and `agent_skill_branch_plan.md` = 79.

  That is three editions running in which a hand-written per-repository state table went stale within
  hours. The lesson is the same shape as the fence lesson above: **stop asserting live infrastructure
  state in prose.** Read it from the Actions API at the moment it is needed.

- **#57 — the maintainer's verdict on what shipped: "no new information available."** Correct, and
  structural rather than a gap round 3 would have closed. Counted against the 38 shells' own
  `## Sources` tables: **34 of 38 pages are a second copy of something already published** — 25
  re-slice a tool `README.md`, 6 re-slice a hub `docs/*.md` that is already public on `main`, 3
  re-slice `CONTRIBUTING.md` / `DEVLOG.md` / the hub `README.md`. Four carry new writing.

  A mirror rebuilt on a cron can only tie its source or lag it; there is no state in which the reader
  is better off on the mirror. And the split makes the big manuals worse — the five READMEs are
  36–90 KB operator documents whose value is that one Ctrl-F covers the tool.

  Noted before it shipped: `docs_site/ecosystem/architecture.md` declared its sources as
  `digests/project_state_2706.md` and `project_state_1307.md` — **two of the files the fence exists to
  exclude**, both carrying a personal address. The aggregate design was arranged, by its own source
  table, to route content around the fence.

- **`PAGES_STRATEGY.md` added** — the replacement design. One rule: *the hub publishes what is true
  across repositories; anything true within one stays there and is linked to.* Site goes **38 pages →
  12**, eleven of which are writing that exists nowhere today. `pipelines.md` leads: the end-to-end
  narrative for both branches, including why the born-digital branch is two stages and not six
  (origin-consistency refusing `pages`/`lines` writes; `needs_ocr: true` as the single re-authorisation
  that lets two originators coexist) — reasoning that currently lives **only in the header comment of
  `e2e-digital-smoke.yml`**. Then `external-tools.md`, ~40 entries scoped by measured reference counts
  (Hugging Face 54, LINDAT 14, `w3id.org` 10, AMCR 8). §B (the assembler) and §G
  (`pages-stub.reusable.yml`) of `57.plan.md` are retired; the assembler existed only to manufacture
  the mirror.

  **De-duplication, measured before it was designed:** `CONTRIBUTING.md` is *not* duplicated — five
  files, five distinct checksums, 32,455–112,176 B, sharing a ~9 KB skeleton and four short identical
  sections and then diverging into real per-repo content. Collapsing them into one shared page would
  delete information. What is genuinely shared is `docs/templates/shared/`, whose concepts the hub now
  documents once and transcludes with `pymdownx.snippets` rather than re-splitting.

- **The fences are discharged.** With the Pages source on `gh-pages`, the legacy Jekyll builder no
  longer runs over `main`, so `_config.yml`, `docs/_config.yml` and `tests/test_pages_exclude.py`
  guard nothing. They were load-bearing exactly while they were needed — run 35612083327 is the proof
  — and §H's ordering constraint ("never delete the fence before the dropdown moves") is satisfied by
  the dropdown having moved. The removal is specified in `PAGES_STRATEGY.md` §8.1 with the caveat
  stated once: if anyone points Pages back at `main`, the root publishes unguarded.

  **The removal pass was verified in a scratch clone before being written down**, because deleting
  `docs_site/tools/**` alone fails the build: `mkdocs.yml`'s `nav:` still names all 25 pages and
  `strict: true` turns each into an error — *"Aborted with 25 warnings in strict mode!"* — which fails
  `pages.yml` and stops the deploy entirely. With the `- Tools:` nav block removed in the same commit:
  `mkdocs build --strict` green, `pytest tests/` **111 passed, 22 skipped**, and nothing under
  `.github/` or `scripts/` referencing any deleted file.

## 2026-09-21 (round 3) — the site gets its first real content

- **#57 — ten written tool pages replace the mirror.** `docs_site/tools/page-classification/**`
  and `docs_site/tools/translator/**`, five pages each (`index · guide · reference · changelog ·
  history`), plus the `- Tools:` nav block restored in `mkdocs.yml` for **those two repositories
  only** — under `strict: true` a nav entry with no file is a build failure, so a section may not
  be listed before its pages exist. `nav_order` keeps the round-2 scheme (30–34 and 50–54), which
  leaves 40–44 and 60–74 reserved.

  **The assembler is retired, not deferred.** §B of `57.plan.md` existed to slice each tool
  `README.md` into site pages at build time; that is precisely the mirror the maintainer rejected.
  Every `<!-- ASSEMBLER: -->` marker is gone from the pages that were written, and each page's
  `## Sources` table now records **provenance** — what was read, at which commit — rather than a
  build instruction.

- **The bar each page had to clear, and how it was met.** *A reader is better off here than on the
  README.* Three things earn that, and the shells had none: cross-repository facts the tool
  repository cannot state about itself (block ownership, what reads its output and what does not),
  values read out of the code rather than the prose, and named drift where the two disagree.

  The drift is the strongest evidence these are not mirrors: **30 items for page-classification,
  23 for the translator**, each verified against the source at a named commit and each reported on
  the page as a "Known drift" section. Among them — `v4.2`/`v5.2` accuracies swapped between a
  README table and the prose discussing it; `--file_format` documented as `jpeg` while the config
  ships `png`; `service/README.md`'s `/predict_image` example showing two fields that
  `response_model` filters out and never returns; the translator's README defaulting
  `--source_lang` to `cs` while the shipped `config.txt` says `auto`; a paradata example three
  versions stale, resolving to the wrong licence, with two markdown links pasted inside JSON
  string literals.

- **Two facts the tool repositories cannot publish about themselves, now stated once.**
  `page-classification → alto-postprocess is a human routing decision, not a file handoff` — alto
  never reads `page_categories`. And **no repository reads `TRANSLATED/`**: the translator is a
  terminal branch whose output persists as `derived_from.translated_xml` and is read by nothing.
  `docs_site/pipelines.md` draws both layers — the file DAG that fans out from alto and stops at
  the translator, and the linear record-accretion chain — as the corpus's **first two Mermaid
  diagrams**.

- **Two honest absences, stated rather than papered over.** There are **no published accuracy
  figures for the `v*.4` ensemble** that `--best` has averaged since v1.8.0-beta; every number in
  page-classification's README describes `v*.3`, and the only `v*.4` measurement is a 24-of-229
  prediction diff (#48). And **no BLEU, chrF or COMET number exists anywhere in the translator
  repository** — `eval/bakeoff.py` is a complete harness that has never been run (#4). Both are on
  the page, in an admonition, rather than left for a reader to infer from silence.

- **`fixtures/e2e/README.md`'s truncated section reconstructed.** The file stops mid-sentence at
  "`langID_classify.py` hard-requires CUDA". The explanation, recovered from the workflow itself:
  the E2E alto config sets `SKIP_CLASSIFY = true` because GitHub-hosted runners have no GPU, and
  the hub commits that stage's real output as `DOC_LINE_CATEG/CTX000000003.csv` so stages 4 and 5
  have something to read. It is now written out in `pipelines.md` §W6, with the reconstruction
  labelled as such.

- **`PAGES_STRATEGY.md` has never existed.** It is cited as the authoritative replacement design by
  `PAGES_SETUP.md`, by this file, by `digests/57.digest.md` and by `plans/57.plan.md` — with
  `§`-references (§§1–4, §7 A6, §8.1, §3) that point nowhere. It is in no commit. The 12-page
  design survives only as the entry above it in this log. `PAGES_SETUP.md` now says so at the top
  instead of deferring to it; writing the file is not this round's work, but pretending the
  citations resolve was making three documents wrong at once.

- **`INDEX.md` rewritten and `PAGES_SETUP.md` corrected.** Both still described 38 shells, live
  `_config.yml` fences and a `tests/test_pages_exclude.py` that `f47bf54` had already deleted. The
  same lesson as the three stale state tables before them: a hand-maintained inventory goes stale
  within hours of the commit that invalidates it, so `INDEX.md` now states the check
  (`nav` ↔ `docs_site/`, **23 ↔ 23**, enforced by the build) rather than a count that has to be
  re-typed.

- **Verified.** `mkdocs build --strict` **exits 0** over 23 pages on mkdocs 1.6.1 /
  mkdocs-material 9.7.7 / pymdown-extensions 12.0.1 — and it earned its keep immediately, catching
  **eight** cross-page anchor links whose slugs were guessed rather than computed (`·` and `—`
  each collapse to a doubled hyphen under `pymdownx.slugs.slugify`, which no amount of careful
  typing gets right). `pytest tests/` **111 passed, 22 skipped**, unchanged.
  `workflow_lint.py --offline` **OK**. The built `site/` carries no `ASSEMBLER` marker and no
  draft-shell admonition under `tools/`, and no reference to `arub-p_contacts`.

## 2026-09-22 → 2026-09-23 (round 4) — the static half of the site

- **#57 — the nine remaining hub shells written**, plus the portal: `ecosystem/repository-map`,
  `ecosystem/architecture`, `ecosystem/document-contract`, `contracts/schemas`, `contracts/skos`,
  `contracts/rocrate`, `agent-skills`, `operations`, `contributing-standards`, and `index.md`. **No
  page on the site is a round-2 shell any more.** Each is the page-classification + translator view
  of a contract whose normative text is in the hub's `docs/` — so it links to that text rather than
  condensing it, which was how round 2 produced six pages of re-sliced hub documents. The other
  three tools appear as identity rows only (role, default branch, owned blocks, landing page).

- **Round 3 had shipped two factual errors, now corrected line by line.** Both tool guides named
  the service image `ghcr.io/ufal/atrium-<tool>:<version>-api`. `docker-tool.reusable.yml` appends
  `-<stage>` to the image **name**, so the registry holds `atrium-<tool>-api:<version>` — and the
  version tag has no leading `v`. The wrong form came from the compose files, the Kubernetes
  template, `k8s_deployment.md` and both service READMEs, which all write it; it names a tag that is
  never published. And page-classification's overview repeated the hub schema's claim that the tool
  reads its label list from the filesystem at run time — true only for `--train`/`--eval`, which
  write no record; inference uses `model_registry.CATEGORIES`. Both were caught by reading the code
  this round's pages cite, not by review.

- **The translator's records under-state their licence, and it was run, not inferred.** Driving the
  shared `atrium_document.py` and `atrium_paradata.py` with the translator's own sequence of calls
  and its `para_config.txt`: `process_single_file()` attaches the licence block (`main.py:511`)
  before `lindat_cubbitt` is logged (`:675`, after the first success). The first record of every run
  therefore carries **no translator components** with an explicit `--source_lang` — the E2E's case —
  and only FastText's CC BY-NC 4.0 with `auto`; from the second file on it is correctly CC BY-NC-SA
  4.0. The HTTP service logs components after the call, so every service record under-states.
  page-classification has the mirror image: its CLI records resolve to MIT, its service records —
  written with no paradata logger — fall back to CC BY-NC 4.0 with a `license_note`. The worked
  example on the contract page is that run's output, validated with `jsonschema`, and it resolves to
  **MIT, determined by `vit_models` alone**, while describing a CC BY-NC-SA translation. The same
  licence flows into the RO-Crate: the exporter was run on the same record for the mapping table.

- **What a crate loses, measured.** `page_categories` becomes `DefinedTerm`s under the concept URIs
  but loses which page carries which label and every `category_confidence`; `translations`' contents
  (language pair, backend, output mode) are not mapped at all; both tools' `derived_from` values
  arrive as a bare filename and a run-wide CSV. And neither tool calls the exporter — it is a
  reader, run by hand.

- **Status tables in hub documents that the code contradicts.** `skos_strategy.md` marks F2 (filter
  `collect_images()` to directories) and F3 (`load_vocab.py --from-flat`, a 5-column 4,952-row
  vocabulary) as done 2026-09-16; neither is in `vit` @ `8c98a3d` or `master` @ `88242fe`, and V-3
  says the translator's harvester has no `main()` while it has one. Recorded on the SKOS page with
  both sides quoted — the same pattern as the three stale state tables before it: a hand-maintained
  status goes stale faster than anyone re-reads it.

- **The page-classification Agent Skill cannot start its service through Docker.** Its `server.sh`
  runs `docker compose -f docker-compose.yml up -d` with no `--profile api`, so only the batch service
  starts; `--gpu` passes the overlay alone; `--local` calls a setup script whose paths are relative
  to `setup/`; and the branch `Dockerfile` copies a `setup/requirements-test.txt` the branch does
  not contain. The translator's `server.sh` works — naming the service activates its profile. The
  hub's `server.template.sh` already does all four right; the branch predates it.

- **Formatting adopted from the maintainer.** Round 3's files came back from `b717aab` changed in
  table alignment only. The rule, reverse-engineered and checked against that commit — pad every
  column to its longest cell by character count, one space each side, dashes = width + 2 —
  reproduces 13 of the 14 reformatted files byte-for-byte; the 14th differs only in one table the
  formatter skipped. Applied to every file this round, including tables indented inside content tabs.

- **Not changed, flagged.** `mkdocs.yml`'s `copyright:` and every landing card say "MIT licensed";
  the hub has no `LICENSE` or `CITATION.cff`. The licence statement is the maintainer's to make.

- **Verified.** `mkdocs build --strict` exits 0 over 23 pages on the first pass, every anchor
  resolving; `nav` ↔ `docs_site/` 23 ↔ 23; `pytest tests/` 141 passed, 4 skipped (111 / 22 before —
  more dependencies installed here, no test changed); `workflow_lint.py --offline` OK. The built
  site greps clean for the personal contact address, the partner-contacts file, maintainer handles,
  token prefixes, the grant number and internal secret names. The 17 vendored shared files were
  re-verified byte-identical in both tools at their current heads.

## 2026-09-23 (round 5) — the designed sections filled

- **#57 — the three pages that still carried "pending" placeholders are written**, scoped to
  page-classification and the translator. `pipelines.md` gains W5 (Agent-Skill), W7 (vocabulary
  harvesting, the translator's half), W12 (the annotation round trip, page-classification's half)
  and W13 (RO-Crate export); "the remaining nine" becomes "the remaining five", all of which belong
  to the other three tools. `external-tools.md`'s "Still to write" block becomes real entries for
  everything the two tools depend on — the metadata standards they vendor, CoNLL-U, PDF
  rasterisation, the classifier's ML stack, the translator's other back-ends and metrics, the CI
  and runtime infrastructure, the institutions, and the DMP standards deliberately not implemented.
  `development-history.md` gets the cross-repository chronology, condensed from this file into six
  eras, and the four lessons it keeps repeating.

- **Every inferred behaviour was run, on copies, before it was published.** `sort.sh` reads its CSV
  by position — a wider CSV turns the rest of the row into a nested label folder — creates label
  folders for pages it then cannot find, and rejects a zero-padded page number as invalid octal.
  `filtering.py` refuses the annotation format (`CLASS`) and drops, rather than relabels, a page
  moved between folders. The shipped `small_data_samples/` cannot be trained on with the shipped
  config: its `LICENSE` file is listed as a category and `collect_images()` raises. `pdf2png.sh`
  deletes each PDF it converts and skips `.PDF`. The README's `downscale.py` and
  `result_analysis.sh` invocations fail on their flags. On the translator side, `load_vocab.py`'s
  TEATER `exportAll` path is a stub that returns nothing, the committed vocabulary is still the
  2-column file the harvester no longer writes, and the CTranslate2 scaffold's default compute type
  `int4` is rejected by CTranslate2 4.8.2. In the shared `para_licenses.py`, SPDX spellings such as
  `CC0-1.0` and `cc-by-sa-4.0` are unrecognised, and an unrecognised licence becomes the run's
  effective licence with no URL and both restriction flags false.

- **Four round-3 statements corrected, line by line.** page-classification's `--train` resolves to
  **CC BY-NC 4.0**, the value `para_config.txt` declares — not the README's CC BY-NC-SA 4.0, which
  round 3 repeated on `pipelines.md` W8 and on the tool's overview and reference pages;
  `amcr-inputs.txt` holds 15 URLs, not 16; OAI-PMH is named by all three repositories that use it,
  not by none; UDPipe's model names carry a `-241121` suffix.

- **Two things could not be checked from here, and the pages say so.** AIS CR's own site and the
  LINDAT dataset record were unreachable, so the AIS CR entry states only the hosts the code relies
  on, and the dataset's published licence is left as the README / `LICENSE` / `para_config.txt`
  disagreement it is.

- **Verified.** `mkdocs build --strict` exits 0 with no warnings; `nav` ↔ `docs_site/` 23 ↔ 23;
  every markdown table on the three pages renders as a table; `pytest tests/` 141 passed, 4 skipped;
  `workflow_lint.py --offline` OK. The built site greps clean for the personal contact address, the
  partner-contacts file, maintainer handles, token prefixes, the grant number, internal secret
  names, CI run IDs, and cluster paths and hostnames.

## 2026-09-23 (round 6) — the site states only what stays true

- **#57 — all 23 pages rewritten to a durable bar**, still scoped to page-classification and the
  translator. The maintainer's TODO asks for "static, unchangeable claims"; rounds 3–5 had held
  every page to "values verified against code, and named drift where the two disagree", which
  published audit material that goes stale within days — two tool "Known drift" lists (20 and 17
  items), the agent-skills drift table, the contributing-standards "Contradictions" section, the
  schemas "What the schema says that the code does not", the rocrate "What a crate cannot yet
  say", "Written so far / round N" admonitions, dated counts, and SHAs and `file:NN` references
  in prose. All of it was stripped from the published pages and **relocated, not deleted**:
  `agent_dev_logs/digests/57.findings.md` groups every finding by the repository that owns the
  fix, each re-checked against the current heads and marked open, resolved-at-SHA or unverified.
  It sits outside `docs_site/`, so MkDocs never publishes it. `INDEX.md`'s bar changes with it:
  a page must now also *stay true until the tool changes*.

- **Lasting content the pages lacked was written in their place.** page-classification: how a
  prediction is made (resize → normalise → softmax → Top-N; `--best` averages each model's Top-N
  probabilities, `--average` averages fold weights), label naming and what each category suggests
  doing next, preparing input and the `<doc>[-_]<page>.png` convention, reading the output with
  real rows from a committed `v4.3` result table, the `vX.Y` revision scheme, YOLO-cls and CLIP,
  `curl` examples, how to cite. Translator: how a translation is made, metadata (AMCR) mode step
  by step (secure parser, namespace discovery through OAI-PMH envelopes, per-field detection,
  idempotent `append`), vocabulary protection (Tag-and-Protect for `lindat`, prompt glossary for
  LLM back-ends — and none for the ct2 NMT families), language identification and pair discovery,
  a dual-pass Mermaid diagram, a code map, design limits. Hub: "How the ecosystem works" with a
  diagram on the portal, a workflow index on Pipelines, a glossary of terms on External tools,
  the deployment model and a batch-image quick start on Operations, "Anatomy of a tool" on
  Architecture, the record's life cycle and how its licence is computed on the document
  contract, release steps and a shared-code rule on Contributing standards, a Turtle concept and
  an RO-Crate excerpt produced by the real exporter.

- **Re-read at the current heads, and five things had moved.** page-classification `vit` is at
  `adee922` (the pages cited `8415ce7` / `8c98a3d`): `a95c6c6` reworked `pdf2png.sh`, `sort.sh`
  and `filtering.py`, so the round-5 data-script findings are resolved at source; the README now
  gives the dataset licence as CC BY-NC 4.0 everywhere. The translator `master` is at `71feaef`
  (pages cited `88242fe`): `ct2` is registered — the Reference's `--backend` row still said only
  `lindat` / `openai_compatible`. The translator's first-record licence ordering is **still**
  open at `71feaef`, so the document-contract worked example no longer displays the translator
  record's licence; the page states the rule, and the defect is in the register.

- **One site defect, found by building rather than reading.** Both tool index pages carry the
  `atrium-pipeline` strip as `markdown="0"` raw HTML with `href="../<tool>/index.md"`. MkDocs
  rewrites `.md` links only in Markdown-generated HTML, so the built pages linked to
  `…/tools/<tool>/index.md`, which does not exist — and `--strict` cannot see it. Now
  `../<tool>/`. Two smaller ones: page-classification's history linked an `agent_dev_logs/issues/`
  the repository does not have; `external-tools.md` pointed at a Known-drift item (handle
  `1-5959`) the list never contained.

- **Verified.** `mkdocs build --strict` exits 0 with no warnings over 23 pages, `nav` ↔
  `docs_site/` 23 ↔ 23; 128 of 128 markdown tables render as tables; seven Mermaid diagrams
  render; the pipeline-strip links resolve; the body sweep for time-bound wording leaves only
  tool names, settled history and behaviour; the built site greps clean for e-mail addresses,
  handles, token prefixes, the grant number and run IDs. `pytest tests/` 141 passed, 4 skipped;
  `workflow_lint.py --offline` OK — no code changed.

## 2026-09-23 — TEITOK format 2 reaches the hub (nlp-enrich #9/#10/#28, Stage 5)

* `fixtures/atrium_document.example.json`: TEITOK references are the file-local ids nlp-enrich's format-2
writer emits (`teitok_surface` `facs-1`/`facs-2`, `teitok_ref` `s-3`/`n-5`); `docs/document_schema.md`
documents them (local to `<doc_id>.teitok.xml`, plain strings, `teitok_surface` only for ALTO pages).
* `e2e-pipeline-smoke.yml`: nlp-enrich runs with `SAVE_TEITOK=true`, the failure artefact includes the TEITOK
file, and `tools/e2e/e2e_assert.py --teitok-dir` checks that the document's `.teitok.xml` exists, is TEI with
tokens, and contains every `<surface id>` / `teitok_ref` the record points at. Entity refs are strict for
`version="teitok-2"` files and only reported for older ones, so the lane stays green on released images.
Tests in `tests/test_e2e_assert.py`.
* Not touched, on purpose: `docs/templates/shared/atrium_vocab.py` (byte-identical in five tool repos; its
authority `teitok_alto.py _CNEC_TO_CONLL` still exists, now an alias of nlp-enrich's `ner_types.CNEC_TO_CONLL`
and pinned equal by nlp-enrich's `tests/test_ner_types.py`) and `docs_site/external-tools.md` (nlp/llm entries
belong to a later #57 round). Branch `claude/inspiring-cerf-2gdtd1`, local, awaiting review.

## 2026-09-24 — TEITOK round 4 (nlp-enrich #38); the hub's `13.*` logs were another repo's

* **The `13` mix-up.** `agent_dev_logs/digests/13.digest.md` and `plans/13.plan.md` held the data-format strategy of
**atrium-llm-enrich #13** ("The intermediate steps — data format to use"), while hub **#13** is the CAA Proceedings
paper. The 2026-09-23 "Current state summary" about TEITOK ids and the E2E check was posted on hub #13 for the same
reason. The pair is rewritten for the CAA paper (deadline 2026-10-31); the design content moved to llm-enrich's own
#13 logs; moving the misposted comment is a user action. Earlier lines of this file that say "#13" in the data-format
sense — 2026-07-24 ("digests + plans refreshed for #13"), 2026-07-29 ("the #13 document accretion") and the
2026-09-23 Stage-5 entry — mean atrium-llm-enrich #13.
* **nlp-enrich v0.21.0** (TEITOK format 2) is tagged and published, so `:latest` now writes format 2; the E2E, which
last ran on 09-23, has not run on it yet. Its `--teitok-dir` check is strict for exactly `version="teitok-2"`, which
the round-4 plan keeps. _(It ran after the push, 2026-09-24: run 35990199050, green — next entry.)_
* **Round-4 findings that touch the hub:** `docs_site/pipelines.md` W11 misdescribes flexiconv (it converts *into*
TEITOK, in nlp-enrich and llm-enrich only); `docs_site/external-tools.md` attributes TEI/TEITOK and flexiconv to the
wrong tools and has no TEITOK/flexi* entries; `docs/document_schema.md` needs `teitok_surface` for converted layout
documents, a note that `lines[].teitok_ref` is not written yet, and the record-vs-TEITOK bbox units;
`tools/e2e/e2e_assert.py` accepts a reference that matches any element id and does not check pages.
* **Small corrections:** `digests/24.digest.md` / `plans/24.plan.md` (llm-enrich no longer carries `teitok_alto.py`;
plan title), `digests/53.digest.md` (pin line), `plans/54.plan.md` (#13 references name atrium-llm-enrich). The
`13`, `24` and `53` files are on `test` as `d006088` (with the tables re-padded); `plans/54.plan.md` is not yet. _(`plans/54.plan.md` landed in `eec0682`; `d006088` had also written #54's plan over `plans/53.plan.md` — restored in round 5.)_
* **Round 4 implemented the same day (delivered as files, then pushed as `eec0682`).**
  * `tools/e2e/e2e_assert.py` `assert_teitok`: for a `teitok-2` file an `entities[].teitok_ref` must name a `<name>`
    and a `lines[].teitok_ref` an `<s>` (`wrong_kind`), and `entities[].page` must equal the `<pb n>` in force where
    the `<name>` starts (`wrong_page`) — the check that would have caught nlp-enrich's page defect; older files keep
    report-only refs; the legacy `</n>` close tag is repaired before parsing. Four new tests in
    `tests/test_e2e_assert.py`; a real stage-4 record + TEITOK pair from nlp-enrich's round 4 passes.
  * Docs: `docs_site/pipelines.md` (W11 in both tables: flexiconv converts *into* TEITOK, in nlp-enrich and
    llm-enrich), `docs_site/external-tools.md` (TEITOK writer/readers, flexiconv's licence, pin and owner),
    `docs/document_schema.md` (`teitok_surface` for converted layouts, `entities[].page` = the page of the `<pb>` in
    force, `lines[].teitok_ref` not written yet, record bbox units vs TEITOK boxes), `docs/agent_skill_strategy.md`
    (llm-enrich accepts no ALTO; nlp-enrich takes a lines file + ALTO or a converted TEITOK), `docs/docker_gha_roadmap.md`
    (H2: the VCS pins are closed, the hub's unpinned tooling installs remain).
  * `pytest tests/`: 169 passed; `mkdocs build --strict` and `tools/ci/workflow_lint.py --offline` clean.
  * Still the user's: move the misposted 09-23 comment from hub #13 to atrium-llm-enrich #13; dispatch the E2E on the
    released nlp-enrich image (the first format-2 run) and again once the round-4 change set is released. _(The first format-2 run happened on the push: 35990199050. The #13 note was left where it is, by decision.)_

## 2026-09-24 (later) — round 4 pushed and green; round 5: format docs, ALTO-only pages fixed, dev logs

* **Pushed.** `eec0682` on `test` and `main`, and `v1` moved to it. On it: the E2E pipeline smoke (35990199050, the
first run on TEITOK format 2, with the stricter `assert_teitok`: CTX000000003, 1/1 references resolved), the digital-born
smoke (35990199010), the cross-repo fast-lane matrix (35990199041), the docs site (35990199021) — all green. The tool
repos' round 4: nlp `8003051`, llm `951db5e` (+ `08dff48`), alto `fb72526` (+ #31 Phase 4 up to `2e2794d`).
* **Round 5 in the hub (docs only).** alto-postprocess was described as ALTO-only; now `docs_site/pipelines.md` (W1 note,
W11 with both format-adaptation routes, Sources row), `index.md` (diagram edge, card), `ecosystem/repository-map.md`
(role, per-format origins, Sources), `external-tools.md` (ALTO v3-only splitter caveat, links to alto-postprocess's
*Formats and their standards* and nlp-enrich's TEITOK sections, Sources), `_generators/repos.py` (tagline, role — the
regenerated alto landing card is not pushed), `docs/document_schema.md` (the bare `pdf` prefix the table lacked, the
origins alto-postprocess records, the `digital-born-*` kinds nobody originates yet), `docs/agent_skill_strategy.md` and
`docs/k8s_deployment.md` (alto inputs). `pytest tests/` 169 passed, `mkdocs build --strict` clean.
* **Dev logs.** Milestones relabelled on 2026-09-08 put into every pair that still had the old label (#4, #6, #10,
#15, #16, #17, #18, #21, #22, #32, #40, #51, #56). Threads recorded that the pairs had missed: #4 (the WP4 deliverable,
the five owned SSHOMP records), #6 (licence template, repos needing updates; licences added since), #18 (execute or
retire `docs/docker_gha_roadmap.md`), #21 (dataset re-published as hdl 1-5959), #22 (`bench_compare.py`, SDG, Alfie's
comment; the "re-integration already built" claim corrected), **#24 (the 2026-08-01 three-format decision and its
JSON-2-MD / TEITOK-2-MD TODO)**, #32 (JSON inputs on `test` and `agent-skill`; two of five gap fixes in the tree),
#51 (09-17 status, V-5), #53 (09-15/09-16 status; **plan restored** from `c6a8ce5` — `d006088` had overwritten it with
#54's), #54 (freeze tag still not cut), #55, #57, #58. **New pair: #66** (Galaxy).

## 2026-09-25 (round 7) — workflow narratives, landing cards, SSHOMP and Galaxy preparation

* **Inputs re-read.** All six repositories at their `test` heads (hub `8de7896`, pc `adee922`, alto `a584b7d`,
translator `524d627`, nlp `53e60c5`, llm `8831399`); every repository's issue exports (regenerated 09:21) checked
against the live API — the newest comments are K4TEL's on #4 (05:54: `j9fqxo` submitted, all five tool records
updated) and #57 (05:43). The SSH Open Marketplace record pages read anonymously: the four approved tool versions
(`106106`–`106124`) still carry the July texts plus one diagram each; `j9fqxo` and `0xSpVP` v`106039` are not public.
The marketplace API and every Galaxy site are blocked from this session; Galaxy was read through its GitHub sources.
* **#57 — Workflows section** (`docs_site/workflows/`, six pages). An overview with the fixed narrative shape, the two
depths and the field table (narrative → SSHOMP workflow record → Galaxy `.ga` → Workflow RO-Crate); full narratives
for page-classification and the translator, each with a Galaxy sheet; stable-core narratives for alto-postprocess,
nlp-enrich and llm-enrich, written from their release tags (`v1.5.1-beta`, `v0.21.0`, `v0.7.0`) with a *Scope* box.
`external-tools.md` gains SSH Open Marketplace, TaDiRAH, Galaxy, WorkflowHub and two glossary terms; the portal,
Pipelines, both tool overviews and the repository map link the new pages; `mkdocs.yml` nav has the new group.
* **#57 — landing cards.** `_generators/repos.py` gets `docs_path` per repository (tool section where one exists,
workflow page otherwise) and `make_stubs.py` uses it; nlp-enrich's chips become Python 3.11 and YAKE · KeyBERT. The
regenerated `gh-pages` files differ from the deployed ones only in the intended lines (alto: tagline, role, links;
nlp: chips, links; llm: links; pc/translator: date and README wording).
* **#4.** Digest and plan refreshed for the 09-25 submissions; `13eHAZ` decided → rebuild (B5 re-cut from the
translator narrative, durable wording); new Appendix C (page-classifier workflow record) and Appendix D (phrases in the
submitted texts that will date, with durable replacements).
* **#17.** Digest and plan rewritten: `0xSpVP` v`106039` (11 steps) submitted 09-24, awaiting moderation; the check to
run once it is public; relating `13eHAZ` and the new pc workflow record to it.
* **#66.** Digest and plan rewritten from the Galaxy research: DARIAH's `atrium-galaxy-tools` already pairs an
ATRIUM Galaxy workflow with its SSHOMP narrative (`IrpmkB`); ssh.usegalaxy.eu is a usegalaxy.eu subdomain with no MT,
UDPipe/NameTag, keyword, language-ID or OCR-QC tool; `alto` and `tei` datatypes exist, `conllu` does not; custom
containers run there. Seven questions for M. A. Greenwood (which server, which route, containers vs conda, network and
models, GPU, `.ga` metadata, access). The planned `docs_site/operations/galaxy.md` is replaced by the Galaxy sheets.
* **#57 digest / plan / findings.** Digest status and ⏳ Open rewritten (the fences and mirror were already gone); a
round-7 block with the remaining work at the top of the plan; `57.findings.md` gains round-7 lines and first sections
for alto-postprocess, nlp-enrich and llm-enrich.
* **Verified.** `mkdocs build --strict` exits 0 with no warnings (mkdocs 1.6.1, mkdocs-material 9.7.7,
pymdown-extensions 12.1); `nav` ↔ `docs_site/` 29 ↔ 29; 152 of 152 markdown tables render as tables; 7 Mermaid
diagrams; no built link to a missing tool section; no e-mail address or maintainer handle in the built site; the
time-bound-wording sweep is clean on the new pages; tables re-padded by the maintainer's rule; `ruff check
_generators/` clean; `pytest tests/` 154 passed, 2 skipped (HEAD export: 152 passed, 4 skipped — the two extra skips
need a git checkout); `workflow_lint.py --offline` OK.
* **Not pushed.** Hub files and the regenerated `gh-pages` cards are delivered as files; pushing is the user's step.

## 2026-09-25 — atrium-alto-postprocess#31 Phase 5: the cross-repo follow-ups

* **`KNOWN_PIPELINE_SUFFIXES`** (canonical `atrium_document.py` and the client skeleton's mirror): the single-dot inputs
  alto-postprocess's text-lines method reads (`.pdf .docx .docm .dotx .odt .ods .odp .xlsx .xlsm .pptx .pptm .epub .rtf
  .html .htm .xhtml .hocr .tei .jsonl .ndjson .tsv .tab .markdown .mdown .text .log .srt .vtt .eml .mbox .mbx .zip`);
  compression wrappers deliberately not (`x.txt.gz` would become `x.txt`). `scan.2019.pdf` is now `scan.2019`, not
  `scan`. **Decided with K4TEL:** this also turns `CTX01.scan.pdf` into `CTX01.scan` (it was `CTX01` by the first-dot
  fallback), so page-classification's two tests that pinned that change in the same re-vendor. Tests: canonical_doc_id
  cases and a skeleton-mirror check in `tests/test_document_record_doc_id.py`. Swapped into all five tool repos in-session:
  alto-postprocess, llm-enrich, nlp-enrich and translator unchanged; page-classification only the two tests above.
* **`tests/test_document_required.py`:** call sites named `<repo>/<file>::<function>` instead of line numbers (five had
  drifted); new shapes: json-keys `page_split`, `text_split` (OCR and born-digital, source only), and the text-lines
  extractor as the fifth extract twin; source-only records carry `assembled` without `blocks`, as the tools write it.
* **V-1:** the F1 row said "done 2026-09-16", but llm-enrich still filtered `{Garbage, Inverted}` and the pinning test did
  not exist. Fixed in llm-enrich now; `skos_strategy.md` §6/§7, `document_schema.md`, the canonical `atrium_vocab.py`
  comments and the schema's `categ` description agree.
* **`ORIGIN_ORIGINATORS`:** the `digital-born…` prefix stays by decision; `document_schema.md` says why (a §1a change
  for all repos; alto-postprocess's `SOURCE_ORIGIN_BY_KIND` is the per-site answer).
* Hub `pytest tests/` 184 passed, 1 skipped; shared tests 158 passed, 2 skipped; `ruff` clean. **Next (the user's):**
  merge, retag `v1`, re-vendor `atrium_document.py`, `atrium_document.schema.json` and `atrium_vocab.py` into the five
  tool repos together with page-classification's two tests. Not pushed: files delivered in chat.

## 2026-09-25 — llm-enrich#18 follow-ups: `style.region` declared, CDLA ranked, the digital smoke grows three cases

llm-enrich#18 (the explicit PDF/DOCX → JSON converter) is on llm-enrich `test` @ `c3575f5`, which is also its `main`;
`:latest` is still v0.7.0. The converter left four hub follow-ups; this pass delivers them. It is the first change after
the freeze tag `doc-schema-v1` (@ `544298b`), and it is additive.

* **Schema (hub-canonical):** `lines[].style.region`, a closed enum `page_header`/`page_footer`/`footnote` (absent = body).
  One writer (`digital-convert`), three module constants, validated by the writer's own output gate. #54's rule makes
  the narrowing additive, and `tests/test_document_required.py` enumerates it: a DOCX layout shape, plus
  `test_style_region_is_a_closed_enum`. The `style` description no longer claims heading-ness is carried by `categ`.
  Not a SKOS scheme; `atrium_vocab.py` untouched. No `SCHEMA_VERSION` bump.
* **`para_licenses.py` (hub-canonical):** CDLA-Permissive-2.0 at rank 1, with URL and aliases. Unranked, every
  `--engine docling` record resolved as unknown, i.e. non-commercial and share-alike. Three new cases in
  `test_para_licenses.py`.
* **`tools/e2e/e2e_assert.py --expect-layout`:** born-digital only. It requires a heading, a region, and every table
  joined to `lines[]` by at least one cell. Fails loudly on a scanned record. `tests/test_e2e_assert.py` gains the
  branch's first cases (8), including a minimal.pdf-shaped record that must fail.
* **`e2e-digital-smoke.yml`:**
  * The generator checkout follows the image channel (`ref: test` on `:test`).
  * A probe reads the image's `--help` for `--engine`.
  * Cases 4–6: D1d `rich.docx` and D1e `two_column.pdf` with `--expect-layout`; D1f `ocr_layer.pdf` must exit 3 and
    write no record.
  * Each case skips with a notice unless both the fixture and the image carry #18, because the nightly pairs
    `main`'s new generator with `:latest` = v0.7.0.
  * actionlint (with shellcheck) finds nothing new: only the info-level SC2086 on the folded `docker run` lines,
    which the existing stages share.
* **Docs:**
  * `document_schema.md` 2026-09-25 changelog, including why an enum here does not contradict the freeze's
    rejected alternative 3.
  * Its `quality_score` paragraph no longer describes a vowel/consonant ratio that was never built.
  * Roadmap H11 closed.
  * `docs_site/workflows/llm-enrich.md` (engines, route, MIT for the converter, Sources `test` @ `c3575f5`,
    unreleased) and the pipelines W2 row (the OCR-layer refusal).
* **Logs:**
  * `4.plan.md` E: the converter licence item confirmed and fixed.
  * `57.findings.md`: README converter section resolved @ `c3575f5`; the `pdf` prefix resolved @ `c2b423a`.
  * `54.digest.md`/`54.plan.md`: freeze tag cut, post-freeze note.
* **Left out on purpose:** llm-enrich's `agent-skill` branch drift predates this and is not a CI gate; not touched.
* **Verified:**
  * `pytest tests/` 194 passed, 1 skipped; `pytest docs/templates/shared` 161 passed, 2 skipped; `ruff` clean.
  * `workflow_lint.py --offline` OK; `mkdocs build --strict` exit 0.
  * `e2e_assert.py --expect-layout` passes on `rich.docx` and `two_column.pdf` records produced by llm-enrich
    `c3575f5` in the light image's dependency set, and fails on `minimal.pdf`'s.
  * `scripts/revendor_shared.sh` run locally into all five repos, then `--check` clean, and their shared tests pass.
* **Next (the user's):**
  1. Commit the hub files.
  2. Run `scripts/revendor_shared.sh` (then `--check`), and commit the five tool repos in one window.
  3. Move `v1`.

  Not pushed: files delivered in chat.

## 2026-09-26 (round 8) — translator production readiness (#46), site section re-read at `v1.2.1-beta`

* **Why:** translator #46's production run is next. The translator site section had been written at `71feaef`
  (`v1.1.0-beta`), before `v1.2.0-beta` reworked ALTO append, language detection and output checking.
* **Translator findings, fixed in the tool (`v1.2.1-beta`):**
  * document records understated their licence (CC BY-NC 4.0 instead of CC BY-NC-SA 4.0) for every one-page
    pipeline stage and every `/translate` call;
  * `--xsd` could not load AMCR 2.2 — its `xml.xsd` import needs HTTP, which lxml 6.1.3's libxml2 2.14.6 lacks;
  * `--xsd` validated the OAI-PMH envelope instead of the record.
* **The question those fixes answered:** AMCR 2.2 accepts the shipped records as source (15/15) and `replace`
  output (15/15), and rejects `append` output (0/15: `xml:lang` not declared on the free-text fields, repeated
  element not allowed). ALTO source/replace/append all validate against ALTO 3.1. Decision: both modes stay,
  `replace` stays the default, append on AMCR warns once per run.
* **Hub pages:**
  * `docs_site/tools/translator/{index,guide,reference,changelog,history}.md` and `docs_site/workflows/translator.md`
    rewritten where the code changed (append shape, language rules, output guard, log `status`, AMCR schema limit,
    new flags/variables, `v1.2.x` changelog, #46 history);
  * `contracts/schemas.md` (`translations.detected_source_lang`), `operations.md` (translator variables, FastText
    fallback), `external-tools.md` (FastText rules).
* **Deployment docs:** `docs/templates/k8s/atrium-service.deployment.yaml` image →
  `ghcr.io/ufal/atrium-<tool>-api:<version>` (the only name `docker-tool.reusable.yml` publishes); the template
  `Dockerfile` comment likewise; `docs/k8s_deployment.md` translator rows extended.
* **Logs:** `57.findings.md` translator section re-checked at `c4931a2` (11 rows resolved, round-8 rows added);
  `INDEX.md` round 8.
* **Not ours:** the translator's `live-backend` lane (0 dispatches), GitHub's `prerelease` flag on the beta
  releases, the LINDAT replica report, and the production run itself.

## 2026-09-26 — #54 follow-through: the freeze made traceable, and checked in every repository

* **Why:** `doc-schema-v1` (@ `544298b`) existed, but only `document_schema.md`'s changelog named it, and no repository
  could show that the schema it carries still honoured it. The 2026-09-25 issue comment asked for three things: verify
  the copies against the tag, name the tag in each repository's docs and release metadata, and document the rule for
  later changes. Checked first: `region` (llm-enrich#18) had fully landed — hub `337462d`, re-vendored, `v1` =
  `337462d`; the schema differs from the tag only by that enum and one description.
* **Decided (user):** one freeze tag per MAJOR. Additive changes keep `doc-schema-v1`, with no bump, but are
  registered and checked. A MAJOR cuts `doc-schema-v2`. The check is vendored, not hub-only.
* **Shared (MANIFEST 17 → 19), via `scripts/revendor_shared.sh`:**
  * `atrium_document.schema.doc-schema-v1.json`: the tagged file, git blob `1945c43e…`, beside
    `atrium_document.schema.json`;
  * `test_schema_freeze.py` → `tests/test_schema_freeze.py`, stdlib-only: blob pin, current MAJOR has a freeze,
    nothing declared at the freeze removed, every constraining difference in `POST_FREEZE_CHANGES` (one entry,
    `region`, pinned to its node).
  * `ruff.toml` format-exclude in the template and all five tool repos; the "17 files" counts (template,
    page-classification's `ruff.toml`, three docs_site pages) → 19.
* **Hub-only:** `tests/test_schema_freeze_records.py` — the live tag (skips when tagless), each register entry's
  changelog section, and every `VALID_SHAPES` record plus the example under both schemas, `INVALID_SHAPES` refused by
  both.
* **References:** `document_schema.md` "Freeze & conformance" (the three references, what conforming means, the
  post-freeze rule, the MAJOR procedure, the register) and a 2026-09-26 changelog; docs_site schemas / document-contract
  / architecture pages; each tool README gains *Document record schema 📑* under its paradata section; each tool
  `CITATION.cff` a `references:` entry (`type: standard`, commit `544298bb…`), nested so `check_version.py`'s
  column-0 `version:` is untouched.
* **Correction:** the hub `CITATION.cff` that `54.plan.md` marks done on 2026-09-16 (F6) is not in the tree; added.
* **Verified:**
  * hub `pytest tests/` 198 passed, 3 skipped; `pytest docs/templates/shared` 166 passed, 2 skipped; `ruff` clean
    under the hub config, the template and each tool repo's config; `mkdocs build --strict` exit 0.
  * `scripts/revendor_shared.sh`: 10 copied; all 19 canonical files in parity across the 5 repos.
  * In each tool repo: `tests/test_schema_freeze.py` + `test_document_originators.py` 61 passed; the README-reading
    contract tests (and nlp-enrich's `test_docs.py`) pass; `cffconvert --validate` and `check_version.py` OK.
  * Fails as intended on: a byte changed in the frozen copy, a frozen property renamed, an unregistered constraint,
    the registered enum widened, a missing changelog section, `SCHEMA_VERSION` = `2.0` without a freeze, a moved tag
    (scratch clone), a narrowing that excludes a producer. A description-only edit passes.
* **Next (the user's):**
  1. Commit the hub files.
  2. Run `scripts/revendor_shared.sh` (then `--check`) to vendor the two new shared files, and commit the five tool
     repos (those two files, `ruff.toml`, README, `CITATION.cff`) in one window.
  3. Move `v1` — until then para-drift reads the 17-file manifest at the old `v1` and ignores the two new files.
  4. Close #54.

  Not pushed: files delivered in chat.

## 2026-09-26 (later) — para-drift red in all five tool repos: a canonical file re-wrapped in the hub after vendoring

* **Symptom:** from 16:08, Paradata Canonical Drift failed in all five tool repos on `test` and on the default branch
  (`master` / `main` / `vit`), against `v1` = `6167803`. Nothing else was red: pre-commit, CodeQL, API contract,
  security, workflow lint and integration all passed on the same commits, and so did the hub's own CI.
* **The failure, identical in all five** (e.g. alto run 36254738179, llm-enrich run 36254836598): 18 of the 19 files
  in parity, and `MISMATCH: tests/test_schema_freeze.py`. The only difference is a line wrap in `load_snapshot()`:
  `pytest.fail(f"…")` on one line in the tool repos, across three in the hub.
  * The first red runs in translator and alto were a different, already-fixed cause: `MISSING` for the two new files,
    which the first tool-repo commits did not yet include.
* **Root cause, byte-exact:**
  * the tool repos carry blob `7699e78d`, the file exactly as delivered and as `revendor_shared.sh` copied it;
  * the hub's canonical is blob `7c35fbf1`, which is that file after `ruff format` with the hub config.
  * One line was 122 columns, so the file was not a formatter fixed point, and a formatter pass in the hub rewrote it
    after the copies were made.
* **Why the template did not stop it:** ruff applies the NEAREST config, so `docs/templates/shared/*.py` is governed by
  `docs/templates/ruff.toml` itself (`ruff check --show-settings`: project root `docs/templates`). The template's hub
  entry, `docs/templates/shared/*.py`, therefore resolved to `docs/templates/docs/templates/shared/` and excluded
  nothing. 10 of the 16 canonical `.py` files were formattable in the hub; 9 happened to be fixed points already.
* **Fix 1 (turns the five green; tool repos only, no hub commit, no `v1` move):** `scripts/revendor_shared.sh` from the
  hub at `6167803`, then commit `tests/test_schema_freeze.py` in each tool repo, on `test` and the default branch.
  Locally: 5 copied, then `--check` 19/19 in parity; each copy is blob `7c35fbf1`; 61 passed per repo
  (`test_schema_freeze.py` + `test_document_originators.py`); `ruff check` clean.
  * Stable after landing: llm-enrich and nlp-enrich (100 columns) exclude the file from formatting; at 120 columns it
    is already a fixed point.
* **Fix 2 (prevention, hub only; tool CI reads none of it, so no `v1` move):**
  * `docs/templates/ruff.toml`: the hub entry becomes `shared/*.py` (relative to `docs/templates/`), and the comment
    says why. It is inert in tool repos, none of which has a top-level `shared/`.
  * `tests/test_shared_manifest.py`: `test_the_template_keeps_formatters_off_the_canonical_files_in_the_hub` — a
    textual half, plus a ruff-backed half (`ruff format --check docs/templates/shared` reaches no file) that skips
    without ruff.
  * Verified: after the fix, `ruff format .` in the hub and an editor-style stdin format with an absolute
    `--stdin-filename` leave the pre-wrap file unchanged (`7699e78d`); with the old template both re-wrap it
    (`7c35fbf1`). All 16 canonical files are excluded from formatting, and `ruff check` still lints them.
  * The new test fails with the old spelling restored, and — ruff half alone — with a nearer `ruff.toml` dropped into
    `shared/`.
  * Hub `pytest tests/`: 199 passed, 3 skipped. `docs/templates/shared`: 166 passed, 2 skipped. `ruff check .` clean.
  * **Known limit:** ruff does not match directory globs when stdin is given a RELATIVE `--stdin-filename`; basename
    patterns still apply. Editors pass absolute paths.
* **Lesson for new canonical files:** before vendoring, run `ruff format --check` with `--isolated --line-length 120` on
  the canonical file. The formatter-exclusion now protects it inside the hub, but a file that is already a fixed point
  cannot drift at all.
* **Next (the user's):**
  1. Land Fix 1 in the five tool repos.
  2. Commit Fix 2 in the hub.

  Not pushed: files delivered in chat.

## 2026-09-26 (AMČR baseline) — #67 and fifteen thread comments; every digest+plan pair refreshed

* **What arrived (motyc, 15:57–16:32):** [#67](https://github.com/ufal/atrium-project/issues/67) — AMČR's proposed
  bucket for every open issue and seven pilot requests (R1 seeded record · R2 `CreateAction` paradata · R3
  record-only mode · R4 `atrium_rocrate.py` on RO-Crate 1.2 / Process Run Crate 0.5 · R5 `keywords` block · R6
  document quality summary, optional · R7 architecture cleanup) — plus fifteen comments carrying the thread-specific
  asks: hub #4, #6, #18, #22, #40, #53, #54; llm-enrich #10, #13, #18, #24, #25; nlp-enrich #10, #38; translator #46.
* **Adopted by ÚFAL as binding** (the user, 2026-09-26); the 30 September meeting may amend it, and each change is
  then recorded with its reason and who agreed.
* **Earlier the same day, landed:** Fix 1 and Fix 2 of the entry above — `tests/test_schema_freeze.py` re-vendored in
  all five tool repos (blob `7c35fbf1`, 18:36–18:39) and the template's formatter exclusion in the hub (`f9bfb1b`).
* **Dev logs (this repository):**
  * new: `digests/67.digest.md`, `plans/67.plan.md` (the baseline table across six repositories; R1–R7 with the code
    state, order and a per-repository work sheet); `digests/project_state_2609.md` (successor to `0709`);
  * 🔒 close-outs: 18, 54 (the RO-Crate half → #67 R4; the CI roadmap → a new issue, draft in chat);
  * ✅ finish: 6 (PyMuPDF, flexiconv licence), 32 (four of five CI defects fixed in the trees), 40 (branch protection
    on all six, immutable releases, `uses:` pinned by commit — with the matching `hub-ref`), 53 (close order #58 →
    #55 → #53; the factor III limits table, five services), 55, 58, 66;
  * 🔧 reshape: 10 (one bounded, advisory LLM-review check);
  * ⏸️ defer: 22 (OCR candidates out, Docling/MinerU → llm-enrich#10), 24, 51 (V-1 date corrected to 09-25), 56;
  * ⛔ stop: 26, 27, 31 (spill-over into 32/53/55 and `agent_skill_branch_plan.md` marked);
  * 🏛️ AMČR-owned: 4 (own-tool workflow records linking `0xSpVP`, no versions in the texts), 13, 15, 16, 17, 21
    (the two-record re-release marked done, 07-20);
  * 🧑‍⚖️ ÚFAL decides: 57 (three options; recommended: push rounds 7–8, clean up, close); `57.findings.md` rows
    re-bucketed.
* **Found while refreshing:**
  * alto-postprocess `/process` and llm-enrich return the untouched seed record when the seed's `doc_id` differs
    from the filename-derived id (`text_api.py:502,527-528`; `llm_client_shared.py:1248,1319`) — `finalize()` writes
    `<seed id>.document.json` (`atrium_document.py:1002`). Read, not reproduced. First step of #67 R1; issue body in
    chat.
  * para-drift and workflow-lint check the hub out at `hub-ref` (default `v1`), so #40's commit pin needs a matching
    `hub-ref`.
* **Pairs to remove** (issues already closed): nlp-enrich `11.*`, `19.*`; alto-postprocess `37.*`;
  page-classification `48.*`.
* **Verified:** relative links in the changed files resolve; changed tables re-padded to the formatter's rule; no
  trailing whitespace.

  Not pushed: files delivered in chat.

## 2026-09-28 — #32 round 2: the typed contract and the spec as a release artefact (prepared, not landed)

* **What was asked:** David Motyčka (AMČR, #32 09-26) writes the pilot's Temporal activities against the services'
  OpenAPI; K4TEL proposed three additions on 09-27 and David accepted them: typed requests and responses, one error
  model with registered reason codes, `openapi.json` attached to each release and compared with the previous one.
  Items 1 and 3 are to be confirmed on 30 September.
* **Decided (the user):** register `ocr_text_layer` only (api-digital is llm-enrich#10 W1); declare an optional
  `CreateAction` slot now (#67 R2); `reason` stays `string|null` with the registry in `x-atrium-reason-codes`; a
  breaking change fails unless the major version went up, 0.x included.
* **Delivered first, landed as `32dbbb7`:** the refined `digests/32.digest.md` and `plans/32.plan.md`.
* **Built against the fetched `test` heads** (hub `189f572`, pc `f518605`, translator `b733c78`, alto `6707320`,
  nlp `cd75d57`, llm `ab6b4ee`):
  * hub: `atrium_service.py` gen 3, new canonical `atrium_openapi.py` and `test_openapi_contract.py` (MANIFEST 24
    rows), `atrium_document.load_document` on `utf-8-sig`; `api-contract.reusable.yml` (the canonical test, pytest
    exit 5 tolerated — 07-23 defect 4 — and a new `openapi-compat` job), `docker-tool.reusable.yml` (the served
    spec is the committed one, `/info` `openapi_sha256` its digest), `hub-self-check.yml` (pins, oasdiff
    `v1.32.1`); strategy §2.2 reversed, §4.1, §4.4 registry, new §4.8, §12.1, appendices D–E; the README template;
    `plan_repo_review.md` A6–A9; `docker_gha.md`; the docs site's page-classification and translator error tables;
  * all five tool repos: typed responses and declared errors, 415 `unsupported_media_type` for every media-type
    refusal, `invalid_record`, a committed `service/openapi.json`, exact fastapi/pydantic pins, conformance tests
    against the published schema, the release gate and assets in `release.yml` with a `workflow_dispatch` dry run;
    the per-repo behaviour changes are in `plans/32.plan.md` *Implementation*.
* **Found on the way:** `atrium_openapi.py` is a runtime companion of `atrium_service.py`, so the alto, pc and
  translator release bundles must ship it (their closure checks would have failed the release); a BOM record
  passed `parse_record_part` and failed `load_document`; alto's `test_limits.py` fixture cleared the wrong module
  copy's cache; pc's `test_api_contract.py` never ran in the fast lane. Deferred: the translator's 502 (its
  `TranslationError` is also ct2's local error, and the batch loop swallows it); listed in the plan with four smaller
  findings.
* **Verified:** each repo's suite (llm 1102, nlp 1208, alto 1839, translator 975, pc 623 passed); hub `tests/` 273
  and `docs/templates/shared` 185; `revendor_shared.sh --check` in parity; `workflow_lint.py --offline` on all six;
  `compare` on each real spec against crafted breaking changes; the three bundles built locally. Not verifiable
  here: a real tag, the Docker smoke, the dry run.

  Not pushed: per-repo archives delivered in chat. Land the hub and the five tool repos in one window, then move
  `v1`.

## 2026-09-29 — #69 round 5: every CI-roadmap wave executed or retired

* **What was asked:** #69 (split from #18) — execute or explicitly retire each wave W1–W6 of
  `docs/docker_gha_roadmap.md`, and make the roadmap say which. The pilot's call (#67, 09-27): only what touches
  the images AMČR runs, plus what is cheap.
* **Decided (the user):**
  * scope: the pilot slice plus the cheap items; the W4 collapse and the rest of W5 are retired with reasons;
  * the nlp/llm `line-length` reformat is retired;
  * alto's weight pin fails closed until its two Hub values are pasted;
  * B6 runs the containers as the host uid.
* **Re-checked first** against the fetched `test` heads (hub `721f9c7`, alto `f43290c`, llm `626f2ed`, nlp
  `f0b1207`, pc `452ccad`, translator `71037ab`). The #32 round-2 landing moved line numbers only, and GHCR
  confirmed B2 and B3. The refreshed `digests/69.digest.md` and `plans/69.plan.md` were delivered first and
  landed as `f8f94b6`.
* **Landed (the hub half), `6ca3049` + `fb64b29`, with `v1` moved to it by the user:**
  * `workflow_lint.py`'s action floor, per-job `permissions` and compose rule (47 linter tests);
  * B3: `ATRIUM_RUNNER_IMAGE` from the metadata step, `tests/test_runner_image_tag.py`;
  * E11: `workflow_dispatch` on `hub-self-check`, `codeql`, `pre-commit`;
  * the E2E's `e2e-doc` input;
  * the two caller templates at the floor, without the fake `pip-audit` gate;
  * the arbitrary-UID user block in `docs/templates/Dockerfile`, `ATRIUM_UID` in the env template;
  * `fixtures/e2e/README.md`.
* **Delivered, not landed:**
  * the five tool repos: B2 (four repos; alto's GPU overlay and llm's `digital-docling` local with
    `pull_policy: build`); B6 (`data/.gitkeep`, pc's `data/output/.gitkeep`, `user: "${ATRIUM_UID:-10001}:0"`,
    images `atrium:0` + `g=u` + `HOME`); H3 (alto, fail closed, one layer); H4 (alto, pc, nlp); H5 (all five);
    D4 (pc's shellcheck hook + the two scripts);
  * the hub docs: `update_issues.sh` (R1, which was not in `fb64b29`), roadmap §10, `docker_gha.md`, this pair's
    status.
* **Retired, in roadmap §10 with reasons and revisit triggers:**
  * W3 `:edge` (superseded by `:test`);
  * W4 in full;
  * W5's H1/H2-tooling/H6/H7 and the size budget;
  * W6's compose `healthcheck:` and the GPU items (#40);
  * the E3 rules no finding drives;
  * S4 re-slotting;
  * the line-length reformat.
* **Found on the way:**
  * alto's GPU overlay kept the CPU image's `ATRIUM_RUNNER_IMAGE` once merged;
  * alto `api` baked the batch name through `extends:`;
  * pc bind-mounts a second `./data` directory;
  * `docker_gha.md` §2 still listed two hub workflows below the floor;
  * the fixtures README was truncated and named a script that no longer exists;
  * alto's "GPU test" needs no GPU;
  * R2, R3 and R7 were already fixed, while R5, R6 and R8 are still open;
  * `httpx2` is declared and unused in three repos.
* **Verified:**
  * hub `tests/` 299, `docs/templates/shared` 185; linter OK on all six, and it reported every defect on
    the original compose files;
  * fast suites translator 967, nlp 1207, llm 1102, pc 623, alto 1835 (pc and alto without torch: the
    PyTorch index is denied here);
  * `compose config` on every file and profile;
  * a stand-in image for H3 (all failure modes, one layer) and B6 (uid 1000:0 writes, the default is
    unchanged, no group 0 is denied).
  * No real tool image was built: Docker Hub rate-limited, and the Debian mirror and the Hub are denied.
* **Next (the user's):**
  1. Paste alto's `FASTTEXT_REVISION` / `FASTTEXT_SHA256` (the curl one-liner is in its Dockerfile).
  2. Land the five tool repos in one window: until then each one's `workflow-lint` fails the compose rule.
  3. Land the hub docs.
  4. Close #69, citing roadmap §10.

  Not pushed from here: files delivered in chat.

## 2026-09-30 — #69 closed out, #70 resolved (detail profiles, opt-in TEITOK projection, `translation_en` reserved), CC0 in nlp/llm

Against the `test` heads of 09-30 (hub `10ad2d3`, alto `8eca0ac`, llm `c83f6e2`, nlp `810f54e`, pc `8bf8ee0`,
translator `4ab3b1d`) and David's grounding report for the 30 September meeting. Translator (`v1.3.0-beta`) and
page-classification (`v1.9.0-beta`) were released; alto-postprocess, nlp-enrich and llm-enrich waited on #69 and #70.

* **#69, the leftovers of roadmap §10's *Found, not fixed*** (comments only, plus one unused install):
  * `security.reusable.yml` (R5), the caller-job count — 38 = 35 in the tool repos at `@v1` + 3 hub-local (R6),
    the `PC_REVISION` pointers in `docker-tool.reusable.yml` and pc's `docker.yml` (R8);
  * `pytest pytest-cov` without the unused `ruff`; the `dependabot.yml` header; the v0.5.2 notes in
    `e2e-digital-smoke.yml`; llm-enrich's `docker.yml` comment quoting the old install;
  * roadmap §10 addendum: the acceptance re-read (CI green on all six heads, alto's pinned build green on
    `6804032`) and the items still open with where they go. #69 can close citing §10.
  * Corrected on the way: the inherited "`httpx2` declared and never imported" is not dead weight — Starlette's
    `TestClient` asks for it (warning in alto's lane).
* **#70 item 1 — `--detail standard|minimal`** (llm-enrich): profile tables in `layout_md.py` (`PROFILE_CUES`,
  `BBOX_SCOPE`, `RESERVED` with reasons), block-union boxes for `standard`, skeleton-only `minimal`,
  `LAYOUT_MARGIN` for `full` on the record route; `detail` through `json_to_md` (`@1.1`), `xml_to_md`,
  `doc_to_visual_md`, the cache stamp, both clients and the recipe. `scripts/detail_budget.py`: real ALTO scans
  −35/−53 % (`standard`), −52/−64 % (`minimal`). `full` stays the default; #22 decides from quality.
  * Fixed on the way: a `json_to_md` recipe only for a record that renders (plain-text uploads recorded one), and
    the recipe names the record's own file when a seed keeps its id (#68).
* **#70 item 2 — record → TEITOK projection** (nlp-enrich, opt-in, off): `api_util/teitok_project.py` writes page
  categories (`pb/@ana` + `classDecl`), llm-enrich's TEATER/AMČR categories and cs/en keywords, and statistical
  keywords per document and per page (flexiconv#1) into the header only; idempotent, identity-checked, validated.
  XSD grown additively, `lint_projection`, `CTX_projected` + negatives in `teitok-schema.yml`. Switches:
  `run_pipeline.py --teitok-enrichment` / `TEITOK_ENRICHMENT`, `teitok_enrichment` on `/enrich`, `/enrich_text`,
  `/jobs`, and `POST /project_record`.
  * Found on the way: `run_pipeline._parse_config` kept `${NAME:-default}` literally, so an exported
    `TEITOK_ENRICHMENT=true` would never have reached the runner. It now expands the form like `source` does.
* **#70 item 3 — `entities[].translation_en` reserved**: schema descriptions (`entities`, `translation_en`,
  `regenerable.*.detail`), a comment beside the grant, `document_schema.md` (ownership row, detail profiles,
  projection note, 2026-09-30 changelog); translator `utils.py` and README say "decided". No constraint change.
* **CC0 relabel** (#6 request 12; also #72's licence item): nlp-enrich and llm-enrich `para_config.txt`,
  `vocab_sources.py`, the flat artefacts' `_meta` and the rebuilt `*.meta.json`/`union.skos.ttl`
  (`vocab_build.py --from-flat --update-legacy --skos`; `--check` up to date), comments, RUNBOOKs, README and tests.
* **Window:** `scripts/revendor_shared.sh` (10 copies, 24/24 in parity, 20 selftests); every `service/openapi.json`
  regenerated — nlp and llm by `export`, alto/pc/translator by transplanting the one changed component (identical
  in all five at HEAD) and then `check`ed as current with each repo's own generator.
* **Verified:** hub 299 + 185; linter clean on all six; llm 1128, nlp 1255, translator 967, pc 623, alto 1835
  (torch-free lanes); ruff clean; flexiconv v0.3.10 reads a projected document.
* **Next (the user's):** hub commit → move `v1` → the five tool repos in one window; fix #70's body citation
  (`utils.py:865-879`), post the verdicts, close #69 and #70; tick #6's nlp/llm boxes; post the encoding on
  flexiconv#1; version bumps (llm-enrich 0.9.0, nlp-enrich 0.23.0, alto-postprocess 1.7.0-beta).

  Not pushed from here: files delivered in chat.

## 2026-09-30 (after the meeting) — the grounding report against the tracker; the repository split planned

Against the `test` heads of 09-30 (hub `9bffcea`, pc `eed2522`, alto `b3b4401`, translator `8d74c4c`, llm `5cacf0b`,
nlp `b21fc5c`) and David's grounding report for the meeting (DOCX first draft and MD after the meeting; a
sentence-level diff of the two gives the post-meeting edits — the §2.2 tool table only).

* **What the meeting changed** (the report's table, plus four items the same afternoon): alto-postprocess →
  `ocr-postprocess` (alto#56); keywords of nlp-enrich and llm-enrich → a new `ufal/atrium-keyword-extractor` (nlp#40);
  llm-enrich's service → `/reformat`, the repository → the born-digital converter (llm#29); the TODO on #71 reads
  `doc-schema-v1` as beta. No dates were set.
* **Alignment matrix:** `digests/project_state_3009.md` — every report item and request → issue → pair → gap; the
  six-stage service map after the split; where report and tracker still disagree (request 12 already done, #73's
  owner, the default keyword method, `/convert` vs `/reformat`, the schema's reading).
* **Pairs:**
  * `73.*` ✍️ **written from scratch** — the pair on disk carried #71's content under #73's number. Block shape
    (`items[]` with method, score, rank, page), owner keyword-extractor, a band-free deterministic quality summary.
  * `72.*` ✍️ **rewritten** with code evidence — the moves as its largest items; shared layers with owners; the
    release-gate rename rule.
  * `71.*` 🔄 post-meeting banner; A.6 the successor map (`PROGRAM_SUCCESSORS`); the C.2 table under the post-split
    names (six services); question 6 (the pilot baseline).
  * `67.*` 🔄 the umbrella: where each request lives now, superseded lines marked (R3, R5's owner, R7's `llm` stage),
    the outcome of each question for 30 September, the thread trail to 09-30.
  * `6.*`, `32.*`, `66.*`, `57.*`, `4.*`, `17.*` 🧭 post-meeting banners (licences to inventory, two new services and a
    renamed one, wrappers after the renames, Pages URLs that do not redirect, SSHOMP records to re-point).
* **Found on the way:**
  * `atrium_openapi.py compare` treats a changed `x-atrium-service` as fatal whatever the version (`:417-420`) and
    picks its baseline by asset name (`:238-283`): the ocr-postprocess rename needs a declared-rename rule; the
    converter's service avoids it with its own asset (`openapi-digital.json`) and its final id from the first release.
  * `docs/document_schema.md` makes a re-attributed written block a MAJOR bump; adding successors beside their
    predecessors (multi-writer, as `pages` already is) is not. The OCR hand-off rule hard-codes
    `self.program == "alto-postprocess"` (`atrium_document.py:856`).
  * Two posted comments still carry placeholders: #6 (`<NLP_COMMIT>`/`<LLM_COMMIT>` = `ufal/atrium-nlp-enrich@d46239a`,
    `ufal/atrium-llm-enrich@b0e384c`) and translator#46 (`<result>`: the Integration workflow was never dispatched).
  * The translator harvests the AMČR and TEATER vocabularies itself (`load_vocab.py`): a third harvester for #72's
    one vocabulary artefact.
* **GitHub drafts** (not posted): `/home/user/github_drafts_2026-09-30.md` — the two placeholder fixes, replacement
  bodies for alto#56, nlp#40 and llm#29, comments on #67, #71, #72, #73, #32, #4, llm#28, llm#10, and five new issues:
  *Repository split after the 30 September meeting* (hub), *`doc-schema-v1` as the pilot baseline* (hub), *Written
  permission for AMČR's use of the LINDAT translation service* (translator; the report says it has no issue yet), and
  two for keyword-extractor once it exists.
* **Exports pending:** #73, llm#29, nlp#40, alto#56 (the new digests name the paths `update_issues.sh` will write);
  `update_issues.sh` `REPOS` and `scripts/revendor_shared.sh` need the new names at the split.
* **Next (the user's):** post the drafts in the order the file gives; agree the pilot baseline with AMČR; then the
  schema round, the time-box release (16 October) and the moves, in `project_state_3009.md`'s order.

  Not pushed from here: files delivered in chat.

## 2026-09-30 (#72 round 1) — production images declared and checked, PyMuPDF replaced, release-trust tooling

Against the `test` heads of 09-30 (hub `d1bb069`, pc `eed2522`, alto `bd5849f`, translator `c6699e0`, llm `54cbe6b`,
nlp `77278a1`) and the grounding report (S2 pins tool versions in Dec 2026–Jan 2027; item 7 asks a date for immutable
releases; the gate's diff review covers *"only the files that go into the image we use"*). The three repository moves
(nlp#40, llm#28/#29, alto#56) stay out of this round; the repositories are worked on under today's names.

* **Service map** — `docs/k8s_deployment.md` *Which image to deploy*: one production image per stage (repo, image,
  endpoints, program id, blocks, GPU, the other published targets and their role), the moves linked; the same table in
  `docs_site/pipelines.md` W4; each tool `docker.yml` names its production target.
* **Image closure** — `.github/production-image.json` in the five tool repos (target, entrypoint, core files, pinned
  copies of another repo's layer, `moving` rows for nlp-enrich's keyword code → nlp#40). `tools/ci/image_closure.py`
  (walker: `tools/skill_drift_check.py` roots mode, which follows guarded imports and script-directory imports) runs in
  `workflow-lint.reusable.yml`: an undeclared reached file, a stale declared one or an unpinned copy fails.
  `tests/test_image_closure.py` (22). llm-enrich and nlp-enrich keep their review tools out of the images
  (`.dockerignore`), proven unreachable from every published entrypoint first.
* **Forbidden packages** — `docker-tool.reusable.yml` inputs `forbidden-distributions` (default `["pymupdf"]`) and
  `forbidden-modules`; a probe step fails a `probe-targets` image that has one, before publishing.
* **PyMuPDF → pypdfium2** (page-classification, #6 request 11) — `service/pdf_render.py`, plain render at
  `PDF_RENDER_DPI / 72` under a process lock (PDFium is not thread-safe); `MAX_IMAGE_PIXELS` checked on PDFium's own
  rounding (a 595.2 pt page at 300 dpi is 2481 px, not 2480). Decision and measurements in the repository:
  `data_scripts/pdf_rasteriser_comparison.md` (pdftoppm, the training renderer, as reference; twelve geometries from a
  74 × 105 mm slip to an A1 plan; `data_scripts/compare_pdf_rasterisers.py`). The AMČR label run is the user's.
  alto-postprocess's `/process` logs `pypdfium2`/`charset_normalizer` when its reader used them (#6, 09-26 promise).
* **Tool-to-tool drift** — `para-drift.reusable.yml` job `vendored-parity` (`vendored-from`, `vendored-ref`,
  `vendored-tests`): clones the owner beside the caller and runs its pin tests, failing on a skip; llm-enrich passes
  `vendored-from: atrium-nlp-enrich`.
* **Release gate renames** — `atrium_openapi.py compare` accepts a changed `x-atrium-service` only when the new spec
  declares `info.x-atrium-service-previous` equal to the baseline's id (`attach_openapi_contract(..., previous=)`);
  canonical contract test asserts `service_previous`; revendored ×5.
* **Release trust** — `workflow_lint.py`: hub refs `@v1` or `@<sha>  # v1` with a matching `hub-ref`,
  `--require-sha-pins`, release assets attached before publishing (softprops v3.0.3 drafts non-prereleases first, so the
  five `release.yml` already work with immutable releases). `scripts/pin_hub_reusables.py` (the sweep, `--check`),
  `scripts/release_trust.py` (status, checks, immutable, tag-rules, branch-rules; `--dry-run`),
  `docs/release_trust.md` (the order). `docs/docker_gha.md` updated (reusables, ref-pin box, known-open item 1).
* **Tag drafts** for all five tools (pc `v1.10.0-beta`, shipped as `v1.9.1-beta`; alto `v1.7.0-beta`, translator `v1.3.1-beta`, llm `v0.9.0`,
  nlp `v0.23.0`), to follow `release_trust.py immutable`.
* **Next (the user's):** land the hub, move `v1`, land the five; `release_trust.py status` → `immutable` → `tag-rules`
  → `branch-rules`; the tags; the pin sweep, then `--require-sha-pins`; the AMČR label run.

  Not pushed from here: files delivered in chat.

## 2026-10-01 · transfer round 1 — the hub follows the repository moves (#72)

`alto-postprocess` → **`ocr-postprocess`**; the keyword extraction of `nlp-enrich` and `llm-enrich` →
**`keyword-extract`**; the rest of `llm-enrich` → **`digital-convert`**. The three were created as **new** repositories
(no GitHub redirects; AMČR re-forked them under these names), the old ones are to be archived. Hub side:

* **Record contract** — `PROGRAM_SUCCESSORS` (`alto-postprocess` → `ocr-postprocess`, `llm-enrich` → `keyword-extract`),
  `canonical_program()`, `same_program()`; each successor is added beside its predecessor in `BLOCK_OWNERS` /
  `BLOCK_FIELD_OWNERS` (built once by `_add_successors()`), and the §1a origin check, the `needs_ocr` hand-off and
  `merge_document_records()` compare canonical names, so `enrichment` stays a single-owner block. Stamps already written are
  never rewritten. `atrium_vocab.validate_labels(originator=)` resolves `ocr-postprocess` by alias;
  `atrium_rocrate.REPO_URLS` / `atrium_paradata._REPO_URLS` give every current program its own repository and keep the
  predecessors'. Schema JSON: descriptions only (freeze register untouched). `docs/document_schema.md`: *Program successors*.
  Tests: the successor cases in `test_document_originators.py` (+7), `test_atrium_vocab.py`, `test_atrium_rocrate.py`.
  Needs: re-vendor ×6, move `v1`.
* **Lists** — `revendor_shared.sh` (done in `aeec306`), `release_trust.py`, `pin_hub_reusables.py`,
  `skill_drift_check.py`, `update_issues.sh`, `all-repos-smoke.yml` matrix, the landing-card generator, `image_closure`
  (its `moving` example now → keyword-extract#1).
* **E2E** — `e2e-pipeline-smoke.yml`: Stage 2 → `ocr-postprocess` (checkout + image); the former Stage 5 (llm-enrich) is
  **gone** — controlled keywords return when keyword-extract ships that kind; in its place a keyword-extract **service
  smoke** (production `-api` image, `POST /extract_keywords`, YAKE, statistical kind) that warns on an unpublished image and
  fails on the schedule. `tests/test_e2e_entrypoints.py` counts four numbered stages. `e2e-digital-smoke.yml`:
  digital-convert images and generator checkout; Stage D2 (llm-enrich) removed. `e2e_assert.py` names the current writer in
  its owner report and accepts either spelling of the originator.
* **Docs** — `docs_site/workflows/`: `alto-postprocess.md` → `ocr-postprocess.md`, `llm-enrich.md` → `digital-convert.md`
  (the converter), new `keyword-extract.md`, `nlp-enrich.md` without keywords; the index, nav, repository map, pipelines,
  external tools, contracts, tool pages, history; `docs/k8s_deployment.md` service map (+ runbooks, skills catalog,
  `docker_gha.md`); name banners on the dated planning documents; `PAGES_SETUP.md` addendum; README.
* **Open for the repositories** — nlp-enrich 1.0.0 (LINDAT only), keyword-extract 1.0.0, ocr-postprocess 2.0.0-beta; the
  controlled kind and `keywords` block (#73); digital-convert cleanup; old images stay published, no new tags.
* **Licence note** — YAKE is **AGPL-3.0** (`para_config.txt` of nlp-enrich: conditional). It is selectable in keyword-extract's
  production image, so a run that uses it is declared AGPL; the same class of finding as PyMuPDF (#72). Decision for #72.

  Not pushed from here: files delivered in chat.

## 2026-10-04 — W3 in the shared module: the quality model scores a born-digital record (atrium-digital-convert#2/#4)
* **Canonical `atrium_document.py`:**
  * `SCORING_FIELDS` (`lines`: categ/quality_score/lang; `pages`: quality_score/quality_band) and
    `SCORING_PROGRAM = "ocr-postprocess"`.
  * A merge by ocr-postprocess limited to them, into a plane another originator wrote, is noted, not refused (also
    under `strict`). It updates existing rows only (an unmatched row is a complaint) and is stamped
    `contribution: "scoring"`.
  * `merge_document_records()` does not read such a stamp as a second originator.
  * The origin check now receives a merge's writable fields; deferred checks keep them.
  * The schema JSON is unchanged, so no service spec changes and no freeze-register entry.
* **Canonical tests and E2E:** `test_document_originators.py` +8; `tools/e2e/e2e_assert.py` accepts the scoring stamp
  on the born-digital branch (+2 tests).
* **`scripts/revendor_shared.sh`:** a `SIBLING_FILES` list of tool-to-tool copies refreshed by the same run (first
  row: `text_formats.py`, atrium-ocr-postprocess → atrium-digital-convert; `--check`, `--repo` = consumer, a NOTE to
  update the consumer's SHA pin). Plain strings, so `test_shared_manifest`'s no-literal-array rule holds. Re-vendored
  into the six repositories: parity, 24 selftests, 73 originator tests in each.
* **Docs:**
  * `docs/document_schema.md` (the co-contribution, a changelog);
  * `docs/k8s_deployment.md`:
    * digital-convert's service map row, Table B settings and upload limit (50 MB);
    * the LLM rows → keyword-extract's two OpenRouter names.
  * `docs_site/pipelines.md`, `docs_site/workflows/digital-convert.md`.
* **Checks:** hub suite 641 passed. One local-only failure: `test_table_b_names_exist_in_their_own_repos_env_example`
  reads keyword-extract's `.env.example`, which gets `OPENROUTER_*` with keyword-extract#2; it skips in CI. nlp-enrich
  (918) and keyword-extract (725) green on the new module; translator's failures are pre-existing (identical either
  way).
* **For the tracker:** `source_digest_mismatch` is still registered at runtime by digital-convert. Adding it to the
  canonical `atrium_service.py` changes every service's published registry, so it waits for one re-vendor round
  with spec regeneration in all six. The proposed additive `pages[].text_layer` is for the #71 schema round.

  Files delivered in chat; pushed by the maintainer as `fc06875`, and `v1` moved to it. The six tool repositories
  carry the re-vendored copies on `test` (digital-convert `b1cbb0c`, page-classification `41c84ca`, ocr-postprocess
  `648aae7`, nlp-enrich `5065929`, keyword-extract `dffe368`, translator `561d4a6`); para-drift is green in each.

## 2026-10-05 — Ecosystem alignment after the digital-convert v1.1.0-beta round
* **Why:** a sweep of all eight ATRIUM repositories (`origin/test`) for current-state text that this round made
  wrong: digital-convert is its own repository with eight formats and two endpoints, page-classification's release is
  `v1.9.2-beta`, and W3 lets one scoring-only write onto a born-digital record.
* **Fixed here:**
  * `.github/workflows/e2e-digital-smoke.yml`: the header names the W3 exception to "ocr MUST NOT run"; the
    `packages: read` comment no longer mentions a `-remote` image;
  * `.github/workflows/docker-tool.reusable.yml` (comment only; rides the next `v1` move) and
    `docs/agent_skill_strategy.md`: no second HTTP image / `openapi-digital.json` is planned any more;
  * `docs/skos_strategy.md` (who declares `line-category` and `quality-band`), `docs/document_schema.md` (the
    renderer is digital-convert's), `PAGES_SETUP.md` (what digital-convert replaces), two comments in
    `tests/test_document_required.py`;
  * docs site: the home page, the workflows index, the repository map (formats; the provenance paragraph), the
    ocr-postprocess workflow (`POST /score_record`), page-classification's reference (`pages`, `page_label`, the
    422/413 cases) and changelog (v1.9.0–v1.9.2).
* **Elsewhere, same pass:** ocr-postprocess (comments and docstrings that placed digital-convert inside
  llm-enrich; `text_formats.py`, re-vendored into digital-convert with a new pin), nlp-enrich README ("Where things
  went"), llm-enrich README (the successor banner), digital-convert `release.yml` (image tags carry no `v`).
* **Checked, nothing to change:** shared-file parity (`revendor_shared.sh --check`: 145 files, the sibling copy
  in parity), image names in compose/E2E/k8s docs, version mentions.
* **For the maintainer (GitHub settings, not files):** digital-convert's description and homepage, keyword-extract's
  and ocr-postprocess's homepages, and archiving atrium-llm-enrich / atrium-alto-postprocess, which the hub README
  already calls archived.

  Files delivered in chat; pushed by the maintainer as `ab607cf`, and `v1` moved to it.

## 2026-10-05 (later) — The docker smoke's probe containers share one model cache
* **Why:** page-classification's v1.9.2-beta tag run (37269822039) went red in `docker-build-smoke (api)`, at the
  `PORT=9000` step, although the same commit passed on `test` and `vit`, and `build-and-push` had already published
  the images.
  * The four probe steps (default port, `PORT=9000`, `HOST=127.0.0.1`, `LOG_LEVEL=WARNING`) each start a fresh
    container.
  * page-classification's lifespan warms five models before uvicorn listens, and its image downloads them from
    the Hugging Face Hub into `HF_HOME`, so every step downloaded them again.
  * On a slow Hub day the third container was still at the fifth model when the HEALTHCHECK budget (180 s
    start + 3 × 30 s) ran out, and the step blamed `$PORT`.
* **Fix (`.github/workflows/docker-tool.reusable.yml`, `docker-build-smoke`):**
  * a new step reads `HF_HOME` from the image and creates one named volume;
  * all four `docker run` lines mount it (`${SMOKE_CACHE_MOUNT:+"$SMOKE_CACHE_MOUNT"}`), so the first container
    downloads and the others start from disk;
  * an image without `HF_HOME` (nlp-enrich, digital-convert) gets no mount, so its probes are unchanged;
  * a named volume, not a bind mount: Docker seeds it with the image's `/cache/huggingface`, which
    page-classification, ocr-postprocess, keyword-extract and translator create owned by `atrium`, so the
    non-root user can write;
  * the `PORT=9000` "unhealthy" message now also names an unfinished warm-up.
* **Checks:** YAML parses; actionlint with shellcheck reports no new findings (the 6 it reports were there before);
  `tools/ci/workflow_lint.py` OK; hub suite 390 passed; shared templates 232 passed. Docker could not run here, so
  the proof is the next smoke after `v1` moves.
* **Also found in the same survey (not files):** digital-convert's `v1.1.0-beta` release is blocked by the API
  gate until `v1.0.0-beta` is marked a pre-release; atrium-llm-enrich's scheduled smoke is red on `main`, to be
  retired by archiving.

  Files delivered in chat; pushed by the maintainer as `4cbf900`, and `v1` moved to it.

## 2026-10-05 — The shared-module round: W4's per-page OCR hand-off, `pages[].text_layer`, `source_digest_mismatch`
* **Why:** the three items ufal/atrium-project#71 listed as "proposed next" on 5 October, taken in this round
  without new issues: the OCR hand-off (atrium-digital-convert#4 W4, AMČR's "merges those pages into a record that
  digital-convert started, keeping its born-digital pages"), the text-layer verdict as a field, and the reason code
  AMČR accepted on atrium-digital-convert#2 in the shared registry.
* **`docs/templates/shared/atrium_document.py`:**
  * the hand-off is **per page**: `_assert_origin_consistent()` takes the pages a row write touches, refuses a row on
    a page the record does not flag, and refuses a wholesale `set_block()` under the hand-off (before, one flagged
    page opened the whole plane, `content` and `tables` included);
  * `DocumentRecord.replace_page_rows()` (new) replaces whole pages of a `page`-keyed block and keeps the block in
    page order (`page_index`), so an OCR'd page holds the OCR lines only;
  * `OCR_HANDOFF = "ocr-handoff"` on both stamps; `merge_document_records()` accepts it while the merged `pages[]`
    flags a page (the fan-in question #71 left open); `ocr_handoff_pages()`, `handoff_pages()`;
  * `BLOCK_FIELD_OWNERS["pages"]["digital-convert"]` gains `text_layer`.
* **Schema:** `pages[].text_layer`, a closed enum `digital | garbled | ocr | none | blank` (registered in
  `test_schema_freeze.py`, changelog 2026-10-05 in `docs/document_schema.md`); the `needs_ocr` description says the
  hand-off is per page. No `SCHEMA_VERSION` bump.
* **`atrium_service.py`:** `source_digest_mismatch` (422), digital-convert's published wording.
* **Tests:** `test_document_originators.py` +13; `tests/test_document_required.py` (a W4 record shape, the
  `text_layer` enum); `tests/test_atrium_service.py` (published codes); `tests/test_e2e_assert.py` +6.
* **`tools/e2e/e2e_assert.py`** (born-digital branch): accepts an `ocr-handoff` stamp when a page is flagged (and
  only then); checks `needs_ocr` against `text_layer` where a page has it; `--expect-needs-ocr` accepts the
  hand-off in place of the `Garbage` evidence the OCR pass replaced.
* **Docs:** `docs/document_schema.md` (the hand-off rules, the ownership row, the register, the changelog),
  `docs/agent_skill_strategy.md` (the reason table), `docs/skos_strategy.md` (V-6, below), and the docs site:
  `contracts/schemas.md`, `pipelines.md` (W3), `workflows/digital-convert.md`, `workflows/ocr-postprocess.md`,
  `workflows/keyword-extract.md`.
* **Re-vendored** into the six tool repositories with `scripts/revendor_shared.sh` (30 files; parity and the 24
  selftests OK), and every service spec regenerated: each gains `source_digest_mismatch`, and each spec that
  embeds the record schema gains `text_layer`. Each is *compatible* with the repository's latest release.
* **Consumers:** ocr-postprocess `v1.9.1-beta` (`/process` takes an ATR ALTO page with the record and an optional
  `page`); digital-convert `v1.1.1-beta` (writes `text_layer`; no longer registers the reason itself).
* **Found by the end-to-end check** (converter record → ocr-postprocess `/process` → `merge_document_records()` →
  `e2e_assert.py` → keyword-extract): keyword-extract skipped `Trash`/`Empty` only, so it extracted keywords from a
  born-digital record's `Garbage` lines. Fixed there from `atrium_vocab.UNTRUSTWORTHY_LINE_CATEGORIES`, and recorded
  as V-6 in `docs/skos_strategy.md`.
* **Checks:** hub suite 659 passed, 10 skipped; the 7 failures are the same as on the clean export (they need sibling
  git checkouts). `tools/ci/workflow_lint.py` OK; ruff clean.

  Files delivered in chat; pushed by the maintainer as `e8b1335` (end-of-file fix `260d394`), `v1` moved to `260d394`, then the six tool repositories.

## 2026-10-05 (evening) — Issue logs and docs refreshed after the 4–5 October releases
* **Why:** the digest/plan pairs predated the releases of the three new repositories, the shared-module round and
  the tag runs.
* **Read:**
  * the seven `test` heads and their newest tags;
  * the hub E2E runs at `da4d0c9`, all green: seeded 37304422223, born-digital 37304422187, and the dispatch on
    `-digital:latest`, 37305992407;
  * the six tool repositories' Docker runs;
  * the one red tag run, page-classification `v1.9.2-beta` (37269822039): a model warm-up timeout, fixed by
    `4cbf900`;
  * the releases API: `immutable` is on in 3 of 6 tool repositories.
* **Pairs:**
  * #53, #67, #69, #71, #72 and #73 rewritten;
  * #58 rewritten for the six `-api` images (all green; only the deliberate red run is left);
  * #40 given a 2026-10-05 status block.
* **Found:**
  * page-classification returns no `paradata` (`/predict_image` gives `null`, `/predict_document` omits it), which
    contradicts #71's 2026-10-01 comment;
  * docs still cited `v1.10.0-beta` / `v1.2.0-beta`, though the releases shipped as `v1.9.1-beta` / `v1.1.1-beta`;
  * `<HUB_COMMIT>` in #69's 2026-09-30 comment is `1917c4c`;
  * #67 still has its `#NEW-SPLIT` / `#NEW-BASELINE` placeholders;
  * the hub docs call `atrium-alto-postprocess` and `atrium-llm-enrich` archived, though neither is yet.
* **Docs:**
  * version numbers in `tools/e2e/e2e_assert.py`, `tests/test_document_required.py` and `docs/document_schema.md`
    (in `da4d0c9`);
  * `docs/release_trust.md`: five → six tool repositories, the rulesets on all seven repositories, and a bundle
    only where a repository has one.
* **DEVLOG:** the "Tag draft … Not pushed" lines of the earlier 2026-10-05 entries now name what shipped.

  Files delivered in chat. The maintainer pushed:
  * #71's first version in `da4d0c9`;
  * the #67, #69, #72 and #73 pairs as `f18ce5f`;
  * #53 and #71's update as `4133d5a`;
  * #40 and `docs/release_trust.md` as `1c62e43`.

  The #58 pair and this DEVLOG entry were delivered last.

## 2026-10-07 — Board round: the digital E2E on `-api`, and the six landing cards regenerated
* **Why:** a pass over every open issue of the seven repositories for what can close. Two hub-side items stood
  between issues and closing.
* **`.github/workflows/e2e-digital-smoke.yml`, Case 7 (atrium-digital-convert#2 H.1):**
  * a new step starts `ghcr.io/ufal/atrium-digital-convert-api:${IMAGE_TAG}` on `PORT=8080` and calls
    `POST /reformat`:
    * `minimal.pdf` with the AMČR seed → `e2e_assert.py --seed`; `paradata` checked with
      `atrium_rocrate.action_problems()`, its `@id` the run_uuid of every block the converter stamped;
    * `garbled.pdf` → `--expect-needs-ocr`, which checks `text_layer` against `needs_ocr`;
    * a seed with a wrong `sha512` → 422 `source_digest_mismatch`;
    * `ocr_layer.pdf`, when Case 6 is enabled → 422 `ocr_text_layer`;
  * a missing image warns on a push or a dispatch and fails on the schedule (the keyword step's rule); the responses
    join the failure artefact; `API_IMAGE` in the workflow env; the header names Case 7;
  * checked locally against the service under uvicorn, with `docker` stubbed (no daemon here): the four cases pass,
    and three negative checks (a wrong reason, a wrong status, a stamp that is not the action's run) fail as they
    should. actionlint with shellcheck: no new findings; `tools/ci/workflow_lint.py` OK;
  * **done when** it is green on `image-tag: latest`; dc#2 and dc#4 then close together (their plan, H.1).
* **Landing cards (#57; the "Pages" items of ocr-postprocess#6 and digital-convert#1):**
  * the `gh-pages` branches of the three new repositories held their predecessors' cards (keyword-extract's was
    nlp-enrich's), every card's pipeline strip linked atrium-alto-postprocess and atrium-llm-enrich, and
    ocr-postprocess's "Documentation →" pointed at the removed `workflows/alto-postprocess/`;
  * `_generators/repos.py`: nlp-enrich's title after the split, digital-convert's eight formats and its README's
    record chip, ocr-postprocess's title as its README writes it. `make_stubs.py`: `GENERATED = "2026-10-07"`;
  * `PAGES_SETUP.md`: the gh-pages table lists the six current tool repositories, the predecessors as such;
  * all six cards regenerated (`index.html`, `404.html`, `README.md`; `assets/style.css` and `.nojekyll` unchanged).
    Every link resolves to a current repository or an existing `docs_site` page; none names a predecessor.
* **Checks:** hub suite 666 passed, 10 skipped; ruff clean.
* **For the maintainer (not files):** the 18 card files onto the six `gh-pages` branches; Pages on for keyword-extract
  and digital-convert; the homepage fields of ocr-postprocess, digital-convert and keyword-extract, and "documenta" in
  digital-convert's description.

  Files delivered in chat.

## 2026-10-07 (evening) — The controlled kind in the E2E lane; the docs sweep after the split
* **`e2e-pipeline-smoke.yml` (atrium-keyword-extract#1, #2):** "Keyword Extract (controlled kind, OpenRouter)" starts
  the production `-api` image with `LLM_BACKEND=openrouter` and the hub's `OPENROUTER_KEY`, sends it the record
  nlp-enrich wrote, and keeps the answer as `5_kw.json`. "Assert the record after keyword-extract" then runs
  `e2e_assert.py --llm-stage-ran true` over the five stage records. Asserted: `/info` reports the backend ready, the
  outcome is `contributed`, the record validates, `enrichment` is stamped `keyword-extract`, and the response's
  CreateAction passes `action_problems()` and is the stamp's run. What the model answers is printed, not asserted.
  Without the secret the step warns, and fails on the schedule; a missing image warns; records over
  `E2E_CONTROLLED_MAX_LINES` (25) are skipped. `HF_TOKEN` is declared as an optional secret of the reusable call
  (an actionlint error already on `test`).
* **The line gate counts what the service sends.** `tools/e2e/controlled_rows.py` (10 tests in
  `tests/test_controlled_rows.py`): the chain's record can hold its text in `content.text` and no `lines[]` (OCR runs
  with `SKIP_CLASSIFY=true`), and the service then sends every non-empty line of it. The first gate counted `lines[]`,
  read 0 for such a record, and would have let the 372- and 485-row fixtures through to hundreds of paid calls.
* **Checked locally** (no Docker daemon: `docker` stubbed, keyword-extract's service under uvicorn, a stand-in
  OpenRouter): a record with `lines[]` runs; a content-only record of 3 lines runs; one of 400 is skipped by the
  gate; no key warns, and errors on the schedule. actionlint and `workflow_lint.py` clean. **Not run on GitHub:** it
  needs `OPENROUTER_KEY` and a published keyword-extract image; **done when** the first dispatch on
  `image-tag: latest` is green.
* **Docs sweep (#57, #72):** `docs_site/` and the `docs/` headers after the split and the 7 October releases: the
  predecessors "superseded and kept as history" where a page said "archived" (the archive is the maintainer's action);
  `workflows/llm-enrich.md` removed (keyword-extract and digital-convert have their pages); image names are the
  `-api` services; the translator pages say CC0 for the AMČR and TEATER data (`para_config.txt`, 28 September) and
  `v1.3.2-beta`; page-classification's PDF rendering is pypdfium2 (Apache-2.0), not PyMuPDF; `mkdocs.yml`,
  `INDEX.md` (30 pages), `PAGES_SETUP.md` (Pages and the homepage fields done on 7 October; the archive is left) and the
  `pages.yml` header; `docs/k8s_deployment.md` names `ghcr.io/ufal/atrium-<tool>-api:<version>`.
* **Checks:** hub suite 677 passed, 9 skipped; `mkdocs build --strict` green over 30 pages; ruff clean.
* **Dev logs:** the pairs of #4, #6, #32, #40, #53, #57, #66, #67, #72 and #73 refreshed (a dated section each; the
  sections it supersedes are marked, not rewritten). Plan 4's Appendix E is rewritten for keyword-extract
  `v1.1.0-beta`, and the versions of its Appendices A and F are bumped. The pairs of #18, #26, #27, #31, #54, #55, #58,
  #68, #69, #70 and #71 belong to closed issues and can be deleted.

  Files delivered in chat.

## 2026-10-09 — #73's two record blocks, the reason `upstream_unavailable`, the keyword record in the E2E
* **Why:** #73 R5 and R6 in one additive schema round, as proposed on #67 (09-27); the registered reason motyc asked
  for on atrium-nlp-enrich#41 (10-08).
* **Shared modules (`docs/templates/shared/`):**
  * `atrium_document.schema.json`: `keywords` (`{document, pages[{page, keywords}]}`, each keyword
    `$defs/statistical_keyword` = `keyword`, `method`, `score`, `rank`, all required), `quality_summary`
    (`pages{total, scored, mean, median, min, max}`, `lines{total, by_categ}`), and their stamp/payload clauses
    `/allOf/12` and `/allOf/13`. `schema_version` stays `1.0`.
  * `atrium_document.py`: `BLOCK_OWNERS` gives `keywords` to keyword-extract and `quality_summary` to ocr-postprocess;
    `to_dict()` orders them; `quality_summary(record)` derives the block (sorted keys, four decimals, booleans not
    counted as scores, the four statistics left out when no page is scored).
  * `atrium_service.py`: `upstream_unavailable`, allowed with 502 only.
  * `test_schema_freeze.py`: five `POST_FREEZE_CHANGES` entries; `test_document_originators.py`: 8 tests (owners,
    refusals, invalid shapes, the summary on a born-digital record, determinism).
  * Re-vendored into the six repositories with `scripts/revendor_shared.sh`; their `service/openapi.json` regenerated.
* **Hub tests:** `tests/test_document_required.py` (4 valid shapes; the two new clauses are checked against the current
  schema only, since the frozen one accepts a stamp without its block), `tests/test_atrium_service.py`.
* **E2E:** `tools/e2e/e2e_assert.py`:
  * `--keywords-stage-ran`: the block stamped keyword-extract, the four fields of every keyword, ranks 1..n per list,
    one method per block, page labels of the record, no controlled fields mixed in;
  * `--quality-summary` (default `auto`): when present, stamped ocr-postprocess and equal to `quality_summary()` of
    the record of the stage that wrote it; no `band` key;
  * 13 tests in `tests/test_e2e_assert.py`;
  * `e2e-pipeline-smoke.yml`: the statistical step reads the image's `/info` version and, from `1.2.0-beta`, keeps
    its record as `5_kw_stat.json` and asserts it; the controlled step reads that record; the final assert passes
    `--keywords-stage-ran auto` over all stage records. `workflow_lint.py` OK; actionlint: no new findings.
* **Docs:** `docs/document_schema.md` (ownership, the two read-outs, five register rows, "Changelog — 2026-10-09"),
  `docs/agent_skill_strategy.md` §4.4 (the 502 row, the reason table), `docs_site/` (document-contract,
  repository-map, the keyword-extract and ocr-postprocess workflow pages, pipelines, the translator's reference and
  guide for `unsupported_lang`).
* **Checks:** suite 720 passed, 9 skipped (`docs/templates/shared` alone: 259 passed, 5 skipped); ruff check and
  format clean; `revendor_shared.sh --check`: 145 in parity, 0 drifted; `workflow_lint.py` OK; `mkdocs build --strict`
  green.
* **Dev logs:** the pairs of #73, #72, #51 and #67 refreshed.
* **Not done:** `fixtures/atrium_document.example.json` keeps its blocks (it would change the RO-Crate entity count
  that `docs/rocrate_export.md` and the E2E tests quote); the new shapes are in `VALID_SHAPES`. SHA pins wait for
  `v1` to move. `atrium_vocab.py`'s theme maps for `heslar:jazyk` and TEATER branch `1` still predate
  keyword-extract's 10-08 layout; recorded on #51 for the next shared-module round.

  Files delivered in chat.

## 2026-10-20 — #82 opened: shared-component governance; its pair

- **Why:** `@motyc` opened `#82` (*"Shared component governance: explicit owners, pinned adoption and compatibility policy"*, assigned to `@K4TEL`, milestone `Q4 [WP3]`), requesting an owner/consumer map and policy in `docs/shared_components.md`, a pinning recommendation, reproducible consumer pins, a 5–7 item PR checklist, and one end-to-end representative update.
- **Found:**
  - 24 hub-canonical files × 6 tools = 144 copies, plus 14 sibling copies of 12 owner files across `digital-convert` and `keyword-extract`, all currently in byte parity with their pins and owner `test` heads; plus 1 release data artifact (the vocabulary zip in `translator`, pinned only in prose at `v1.3.0-beta`).
  - Five partial inventories (`MANIFEST.json`, `SIBLING_FILES` in `revendor_shared.sh`, `VENDORED` dicts, `production-image.json` `vendored` maps, and caller `vendored-from` inputs) with no single complete map.
  - `vendored-parity` (`para-drift.reusable.yml:34-40, :149-150, :168-171`) compares consumer copies against the owner's moving `test` branch and logs the owner SHA only to stdout, so any owner commit to `test` touching a shared file turns an unchanged consumer red.
  - The sole recorded owner revision (`digital-convert/tests/test_vendored_reader_parity.py:30-31`) is a comment naming `6707320` (2026-09-27), whereas the pinned bytes are from `2464756` (2026-10-05); `nlp-enrich`'s `teitok_read.py` and `flexiconv_convert.py` headers still name archived `atrium-llm-enrich`.
  - No hub page requires AMČR's agreement for Class (c) changes that alter record meaning (`docs/document_schema.md:458-487` is purely technical; the commitment lives only in `#54` and `#67`).
- **Recommendation:** Pin `vendored-parity` blocking checks to an explicit `ADOPTED["commit"]` (40-hex owner SHA) in each consumer's parity test (`tools/ci/vendored_pins.py`), and report owner-`test` advances as a non-blocking step-summary notice (`#81` monitoring tier); derive sibling topology from a `siblings` section in `MANIFEST.json`.
- **Issue pairs:** `{82}` (`agent_dev_logs/digests/82.digest.md`, `agent_dev_logs/plans/82.plan.md`). Files delivered in chat.

## 2026-10-21 — One round across #77, #72, #82, #81 and #79, aligned with motyc's asks of 10-19/20

- **Why:** motyc opened #79, #81 and #82 and commented on #77, #72, #6, #13 and #15. Every adjacent open issue gets
  an answer this round, steered into those trackers. Nothing pushed or posted: files and comment drafts delivered
  in chat.
- **#77 + #72, the handover:**
  - `docs/k8s_acceptance_runbook.md` rewritten: handover rules, the image identity (source `vX` → GHCR `X` →
    digest), one shared procedure that asserts the HTTP code and a body field, a drain test that proves the request
    was in flight (`kill -0`), all six services, nlp-enrich jobs marked not durable across a restart, a results table
    with digests;
  - `docs/templates/k8s/atrium-service.deployment.yaml`: the Service is real; `GRACEFUL_SHUTDOWN_S`;
  - `docs/k8s_deployment.md`, `docs_site/operations.md`: the tag form, `MAX_PDF_PAGES` configurable,
    `LANG_ID_MODEL_PATH`; new `tests/test_k8s_handover.py`;
  - `docs_site/pilot.md` (Operations nav); `e2e-pipeline-smoke.yml` runs each image's own code, guarded by
    `tests/test_e2e_entrypoints.py`;
  - `scripts/release_trust.py`: the hub's tag rule covers `doc-schema-v*` only (`v1` moves); the ruleset is updated
    under its existing name. `docs/release_trust.md`: Tag identity, the hub exception, the status of 10-20
    (rulesets 2 of 6, immutable latest releases 6 of 6, 0 of 42 pinned).
- **#82:** `docs/shared_components.md` (rules, map, impact classes, checklist); count fixes across the hub;
  **prepared for motyc's OK:** `tools/ci/vendored_pins.py` (stdlib `ast`, 15 tests) and `vendored-parity` checking
  each owner out at `ADOPTED["commit"]` (blocking), with the owner's newer changes as a job summary (advisory).
  Every pinned file matches its owner at the adopted commit.
- **#81:** `docs/ci_policy.md`; `api-contract.reusable.yml` fails on an empty or fully skipped contract run;
  skip reasons go to job summaries; `workflow_lint.py` requires `# ci-optional:` on optional exits (4 marked).
  A.3 (release ↔ image) waits on motyc's answer.
- **#79:** `docs/documentation-style.md`, `docs/templates/README.template.md`, `tools/docs_check.py` with tests; the
  hub README rewritten; the ocr-postprocess pilot (map: `plans/79.ocr_relocation_map.md`).
- **#6:** `docs/proposals/rights-and-policy.md` and `docs/proposals/atrium_rights.schema.json`, for review.
- **#13, #15:** revision briefs, no LaTeX edited (`plans/13.revision_brief.md`, `plans/15.revision_brief.md`).
  Found in page-classification's stored splits: 4,296 of the 5,449 "held-out" pages are in fold 1's training
  partition; the 99.16 % figure is in no stored table.
- **#66:** a page-classification wrapper drafted for `DARIAH-ERIC/atrium-galaxy-tools` (`planemo lint` passes; tests
  need Docker and huggingface.co). Two page-classification bugs found on the way (see its DEVLOG).
- **#4, #51, translator#46, nlp-enrich#42:** the SSHOMP record corrections; #51's done-criteria; four stale paradata
  files removed; #42's plan names `v1.1.2-beta`.
- **Dev logs:** the #78 pair is new; dated sections in the plans of #4, #6, #13, #15, #40, #51, #66, #72, #77, #79,
  #81 and #82. The pairs of ten closed issues are removed (#21, #26, #27, #54, #58, #68, #69, #70, #71, #73, each
  confirmed closed). Six are kept, because pages or shared code cite them as records: #18, #31, #32, #53, #55 and
  #57 with its findings register.
- **Not done:** `siblings` in `MANIFEST.json` (#82 C, after B); #81 A.3 (needs GitHub runs); version bumps and
  releases; the hub's own emoji headings (75 left).

  Files delivered in chat.

## 2026-10-21 (round 2) — Today's replies folded in; the CAA letters; licences in plain words; the six skill branches
Against `test` `73f7261` and the issue exports of 12:37. New replies: motyc on #13 (10:42), Pavel on #4, #6 and
#15, David Spáčil on #13 (10-20 15:48). Nothing new on #72, #77, #78, #79, #81 or #82.
- **#13 (CAA, due 10-31):** digest and plan rewritten. The four questions are answered, the Zenodo correction is
  approved, and the paper cites the concept DOI `10.5281/zenodo.19224825`. The chairs are written to when the
  submission is ready. David Spáčil is asked to be corresponding author and is available from 10-23. One open
  evidence decision: Table 2 takes the `vX.4` re-run, not 99.16 %. New `plans/13.letters.md` with the exact Zenodo
  values and three drafts: to the Session 38 chairs (Pagé-Perron, Callieri, Richards, to confirm against the
  programme), to the six contributors, and the PCI cover letter. The brief has the concept DOI, the chairs and
  Decision A. No manuscript edited.
- **#15:** Pavel's venue figures (IJDAR, ACM JOCCH indexed; no data paper); the re-run needs page-classification#61;
  the brief's split check is now `data_scripts/eval_by_document_overlap.py` there.
- **Licences, in plain words (Pavel on #4/#6; motyc's 10-20 ask):** new `docs_site/ecosystem/licences.md` (in the
  nav); `docs/proposals/rights-and-policy.md` opens with a summary in plain words, the design under "For
  implementers"; the document-contract page's licence and paradata sections rewritten (the old anchor kept, since
  it was linked on #4). The six workflow pages list "Component licences", never an output licence; the same
  correction on the pipelines, external-tools, RO-Crate, and two tool reference pages. Docs only: `para_licenses`
  is unchanged until AMČR agrees (#6).
- **#4:** the 22–24 October order; the three LINDAT rows of the record texts name LINDAT's Terms of Use.
- **#77 C (skill branches, archives only):** re-derived from `test`; the 502 rule in all six clients (and exit 1
  on a usage error, in the skeleton too); every `server.sh` waits for `/ready`. digital-convert and keyword-extract
  have skills of their own (tried on samples against a local server); ocr-postprocess's skill is renamed; nlp-enrich's
  no longer offers keywords; each `service/README.md` is its repo's runbook. `tools/skill_drift_check.py` fails a
  client that retries every 502, skips paths `skill_ify` trims, and declares the runbooks (tests:
  `tests/test_skill_drift_check.py`). `tools/skill_ify.py apply` keeps skill-only files and file modes
  (`tests/test_skill_ify.py`), and trims digital-convert's `digital_born/` exploration (5 MB). Drift check: 6/6 aligned. `docs/skills_catalog.md`, `docs_site/agent-skills.md`,
  the SKILL template and strategy Appendix B say the same.
- **#81 B.3 / #77:** `tools/e2e/e2e_manifest.py` records each E2E image by digest (`e2e-manifest.json`, job
  summary); both lanes run it `if: always()`; `docs/ci_policy.md`, `docs_site/pilot.md` and the runbook point at it.
- **Dev logs:** the ten closed-issue pairs removed now (round 1's line above was ahead of the files). The digests of
  #51, #66, #72, #77, #78, #79, #81 and #82 record the morning's posts, and the plans of #4, #6 and #77 are refreshed.
- **Checks:** see the round's summary in chat (pytest, ruff, workflow_lint, mkdocs --strict, docs and drift checks).

## 2026-10-21 (round 3) — The evaluation set's selection bug; the skill branches carry their image's data; plain headings
Against `test` `a38ae4d` and every `agent-skill` head of 12:29–12:53 (the round-2 archives, pushed; CI green on all
13 branches). No new replies since motyc's 10:42 on #13; the user's own UPD on #4 (12:56) answers Pavel.
- **#15 / #13, the 5,449-page set.** Kate: the test sets are held out by design. They were: the set is
  page-classification's `result/stats/unused_entries_da5_f12345.csv`, which `unused.sh` selected as the pages no
  fold trained on. The script compared names as text and missed zero-padded page numbers (`-01.png`; 3,679 of fold
  1's 4,296) and ids with a letter (`CTX193401761A`; 617). Fixed in page-classification (tests; `v1.9.6-beta`
  prepared); matched correctly, 130 of 5,450 pages are in no fold's training partition. The README's `Best_Acc`
  values are the stored 5,449-page tables' figures; the v4.3 table's labels look shifted. The #13 and #15 digests,
  plans and the #15 brief say so; Decision A is the `vX.4` re-run on the LINDAT test sets. "Table 2" is now "the
  classifier results table" outside the brief. `docs_site/tools/page-classification/index.md` (it said "4,823
  pages") and `docs_site/external-tools.md` carry the scope.
- **#77 C, the data their image carries.** `tools/skill_ify.py` keeps a `data_samples/` file when the repository's
  `.dockerignore` lets it into the image (a small matcher: globs, `**/`, `!`, last match wins), and trims
  keyword-extract's `ker_data/` (26 MB, read by nothing). The keyword-extract branch gains its vocabulary and taxonomy
  (7 files; a local server from the skill tree has the controlled kind ready, 4,712 terms), the translator branch
  `vocabulary.csv` and its sample inputs (19), ocr-postprocess `data_samples/` (71). Tests in
  `tests/test_skill_ify.py`; strategy §5 states the rule. `skill_drift_check.py` treats `result/` as never runtime
  (page-classification's README now names `result/stats/unused.sh`). keyword-extract's runbook links the two
  vocabulary files the image leaves out to `test`. Drift check on the local trees: 6/6 aligned; skill-validate
  steps 1–4a pass on all six.
- **#79:** the hub's own 75 emoji headings in ten files are plain (`docs/templates/skill/SKILL.template.md` keeps
  the skill files' convention); the six in-file links to changed anchors follow; no other repository linked them.
  `tools/docs_check.py --repo atrium-project`: 75 errors on `origin/test`, none now. `docs_site/contributing-standards.md`
  repairs its broken "## Sources" bullet and links the style guide.
- **Small fixes:** `docs_site/contracts/skos.md` counts 24 shared files (#82 F.1; the other locations were already
  right); the `mkdocs.yml` comment names the heading's real home; the status tables of the #77, #79 and #81 plans
  follow their "Where it stands" sections.
- **Releases, drafted in chat:** page-classification `v1.9.6-beta` (#61 and the selection fix) and nlp-enrich
  `v1.1.3-beta` (the owner headers, for #82's end-to-end adoption, prepared as separate digital-convert and
  keyword-extract archives to push after it).
- **Left out:** a response field for page-classification's reduced ensemble (an API decision; asked on #77); the
  daily LINDAT lane (#78); the schema text for `none` (dc #5, class c).

## 2026-10-21 (evening) — #13: Session 11, not 38; page-classification's v1.9.6-beta images held by the CVE gate
- **#13:** the talk ("Digitized Yet Hidden: FAIRifying Archaeological Archives through Vision and Language Models",
  slides `10.5281/zenodo.19500212`) was in **Session 11**, "Reframing Cultural Properties Rather than as ‘Relics of
  the Past’", organised by Fujita Haruhiro and Kawano Kazutaka (Kate; the presentation file is titled "(S11)").
  Round 2's Session 38 and its chairs came from the ARIADNE/ATRIUM calls and were wrong. Letters 1 and 3, the
  digest, the plan and the brief now name Session 11 and its organisers, and the talk title is filled in.

## 2026-10-22 — #15, #13: the vX.4 results; the old figures' problems; page-classification v1.9.9-beta
- **The run** (page-classification job 7271549, `v1.9.8-beta`): each `vX.4` model on its fold's test pages of the
  LINDAT record. Top-1 94.64–95.87 % (95 % intervals about ±0.6), unseen documents 93.87–95.60 %, top-3
  99.75–99.90 %, no page in training; models on the same fold do not differ (McNemar p = 0.86 and 0.76).
- **The old figures**, checked against the files preserved at page-classification `789ff04`:
  - every `vX.3` figure is the 2025 sweep's on the 5,449-page set, which also chose each base model's fold;
  - README text and plots disagreed (`v4.3` 99.16 % against 98.92 %, `v1.3` 98.83 % against 96.81 %);
  - the brief's "shifted labels" was wrong, and is corrected in `plans/15.revision_brief.md` §1.
- **Docs:**
  - `docs_site/tools/page-classification/index.md` "How well it works" now has the held-out table;
  - `docs_site/external-tools.md` RegNetY-160 has `v4.4`'s figure;
  - the #15 and #13 digests and plans carry the figures, pending the co-authors' review (motyc, 10-22).

  `mkdocs build --strict` passes. Comments for #15 and #13 and a refined Hugging Face model card are drafted in chat.
- **page-classification v1.9.9-beta** (prepared): the documentation in `result/README.md`, and evaluation paradata
  that counts pages and declares the dataset.

## 2026-10-22 (round 4) — motyc's decisions of 21–22 October built: #81, #6, #51, #77, #78, #79, #82
- **#81:** `docker-tool.reusable.yml` gains `release-gate` (a failed or missing probe stops push and promotion),
  `simulate-probe-failure` (the demonstration), the probe on `workflow_dispatch`, and an `images` job whose
  `images-json` output names each promoted image by digest; digital-convert's `release.yml` uses them first.
  `.github/actions/lane-failure-issue` (11 tests) keeps one issue per failing scheduled lane; the E2E lanes,
  `all-repos-smoke`, the smoke template and the six tools' scheduled lanes use it. `ci_policy.md`,
  `release_trust.md`, the roadmap, `docker_gha.md`.
- **#6:** the proposal is approved: `scope` and `basis` mandatory, AMČR's per-document permission
  (aiscr-webamcr#2590), the record and paradata migrations apart; the draft schema follows. The output-licence
  correction is held (RO-Crate 1.2 requires the root `license`), asked on #6.
- **#51:** option 1; `atrium_vocab.py` reads no theme from a record field, two shared tests, V-5 closed, the SKOS
  page and a schema changelog line; re-vendored into the six tools.
- **#77, translator#46:** the pilot page (11 November for the images, acceptance in the second half of November
  with @rharasim, 250 MB, nlp-enrich's `/jobs`); the acceptance runbook's translator metadata run; the K8s pages at
  250 MB. page-classification `v1.9.10-beta` carries `models_used` (`v1.9.9-beta` was tagged before it).
- **#78:** translator's `lindat-daily.yml` (24 identical requests, numbers and target language checked), in
  `ci_policy.md` and the architecture page.
- **#79:** digital-convert and keyword-extract on the README skeleton, with relocation maps; the workflow pages
  point to their documentation maps; the landing-card titles; the README template names LINDAT/CLARIAH-CZ and AIS
  CR; the next round (nlp-enrich, the hub's two tool sections) planned in `79.plan.md`.
- **#82:** the rollback check's three files prepared for a temporary digital-convert branch.
- **Pushing:** the tools' archives were pushed before this one, so their para-drift and digital-convert's lint stay
  red until `v1` moves here; page-classification's README, CONTRIBUTING and DEVLOG of `c91665b` were overwritten
  by this round's whole files and are merged back in a corrective archive.
- Digests 6, 51, 77, 78, 79, 81, 82 and plans 6, 51, 77, 78, 79, 81, 82 updated.

## 2026-10-25 — Pilot readiness across the six tools: citations, the release gate everywhere, the docs overhaul, the pins' gap
- **Why:** motyc's review of 10-24 on #13 (the ORCID and `CITATION.cff` audit), and the open items of #79, #81, #72
  and #6; K4TEL's SSHOMP records of 10-24 (#4). Nothing pushed or posted: per-repository archives and comment drafts.
- **#13:** the wrong ORCID (`0009-0005-8722-0245`) is gone from the seven `CITATION.cff` files and from the shared
  `atrium_rocrate.py` (every crate's tool creators); affiliations in their ROR names; `plans/13.letters.md` § 0b
  is the Zenodo check (Zenodo is unreachable from the sandbox).
- **#6:** the record schema's descriptions, `document_schema.md`, `paradata_schema.md` and `rocrate_export.md` call
  `provenance.license` a calculation from the components; the crate root is unchanged until motyc answers the
  RO-Crate 1.2 point (two options in the proposal). One re-vendor carried both, and each tool's `openapi.json`.
- **#81:** the gate in the other five `release.yml`; `docs/decisions/` holds the history moved out of
  `docker-tool.reusable.yml` (comments 428 → 155) and the two E2E lanes (non-comment lines unchanged, checked);
  keyword-extract's live lane reports failures; `ci_policy.md` and `release_trust.md` follow. The 10-22 comment
  cited a simulated-failure run that was never made: digital-convert's two dispatches come before the push of the
  five gates.
- **#72:** the pin sweep and `workflow_lint.py` now cover the hub's composite actions (9 steps ran
  `lane-failure-issue@v1` unseen); tests. The sweep itself follows the hub push (step B).
- **#79:** nlp-enrich, page-classification and translator on the README skeleton (maps in `plans/79.*`); the hub's
  `tools/page-classification/` and `tools/translator/` pages are short "moved" pages outside the nav, every link
  repointed (anchors checked); `docs_check` OK in all seven; the landing cards regenerated (titles, an SSH OMP chip,
  Documentation → the workflow page).
- **#77:** the pilot page names the newest releases; translator's and ocr-postprocess's runbooks at commits until
  their next releases (both are needed before 11 November).
- **#78:** nlp-enrich's daily UDPipe/NameTag check, after translator's.
- **#4, #17:** `jGxgQI` and the re-pointed `j9fqxo` on the workflow pages; the `0xSpVP` step table names all six.
- **Dev logs:** pairs refreshed for #4, #6, #17, #67, #72, #77; translator#46 and keyword-extract#2 in their repositories.
- **Checks:** hub 845 passed, 9 skipped; `mkdocs build --strict`; `workflow_lint` over the six; docs_check 7/7.

## 2026-10-25 (evening) — The documentation check in CI; the evidence the gates and the LINDAT probe still need
- **Why:** this round takes only what is decided and needs nobody else: #79's step 6 (motyc: a lightweight
  documentation check on pull requests and releases), #81's last acceptance point (the CI change checklist as the
  norm), and #72's step B, announced on 10-25. All seven heads and every scheduled lane were green at the start.
- **#79 E:** `workflow-lint.reusable.yml` runs `tools/docs_check.py` over the caller's tree, advisory until the
  newcomer review (D) and blocking after it; the hub's self-check runs it on the hub through the same reusable.
  `ci_policy.md` has its row and `documentation-style.md` says where it runs. The six quick starts were checked
  statically against the releases they name: nothing to fix.
- **#81:** `ci_policy.md` cites digital-convert's two dry runs and no longer says the five lack the gate; each
  tool's CONTRIBUTING links the "Changing CI" checklist. The other five each get one clean dry run (dispatched by
  the maintainer) before their first gated tag.
- **#72:** step B's target is this commit (the maintainer's call), so the tools adopt the documentation check with
  their pins.
- **#78:** nlp-enrich's daily probe gets one dispatched run before its first scheduled one, because its fixtures
  were written without access to LINDAT.
- **#13:** David Spáčil's answers (10-25) recorded in `plans/13.letters.md`; the `CITATION.cff` files wait for the
  other co-authors.
- **Housekeeping:** the #82 pair removed (the issue closed on 10-23; nothing cites it).
- Digests 6, 17, 72, 79, 81 and plans 13 (letters), 67, 72, 77, 78, 79, 81 updated.
- **Checks:** hub 845 passed, 9 skipped; `workflow_lint` on the hub; `docs_check` 7/7, also as CI lays it out.

## 2026-10-25 (night) — The tools pinned by commit (#72); the CAA paper checked against the repositories (#13)
- **Why:** the maintainer pushed batch 1 (`d8b94ba`) and the issue-log refresh (`18f0668`), moved `v1` to it, and
  asked for the paper to be checked against the `test` heads and the issues, the issue exports refreshed, and the
  pins built.
- **#72 E.4 step B:** the six tools call the hub at `18f0668` (48 callers, 10 action steps, `hub-ref` the same,
  `require-sha-pins` on); `workflow_lint` with the pins required is OK in all six. `release_trust.md`,
  `ci_policy.md` and the architecture page record it. Left: the four tag rulesets (@stranak).
- **#13:** the manuscript checked claim by claim against the six tools and the hub. The corrections: the table and
  form categories exist; LayoutReader orders ALTO only; Docling refines the light engine; the translator protects
  terms and writes back into the source structure; the stamps and the paradata as the schema docs describe them;
  the born-digital smoke's own fixtures; one Galaxy wrapper; the training-set counts; `0xSpVP`'s title; the
  Process Run Crate 0.5 citation. 4,975 words; it compiles to 16 pages. The plan and digest are refreshed (they
  stood at 10-21).
- **Issue exports:** the maintainer's refresh (`18f0668`, gh2md) matches the agent's regeneration line for line,
  footer aside. The agent's copy is dropped.
- Plans 13, 67, 72 and 81 and digests 13 and 72 updated.
- **Checks:** `pin_hub_reusables.py --check` 0 to change; `workflow_lint --require-sha-pins` 6/6; `mkdocs build
  --strict`.

## 2026-10-26 — The paper's typography; #81 closes on real tags; the SWAG base licence
- **Why:** the maintainer's Overleaf build of the 10-25 revision (v15) and four decisions: keep page-classification's
  `README.html` and the #82 pair, take the first gated tags as #81's release evidence (no dispatched dry runs), name
  `vit` as page-classification's default branch, and state the SWAG base licence in the docs while asking #6.
- **#13:** the four render defects of v15 fixed (Table 1's names, the repository citations, letter-spaced URLs,
  hyphenated figure boxes); content unchanged. The plan records v15.
- **#81, #40:** the plans record what is ticked, what is tickable and what waits for the tags; #40's stale "0 of 42
  pinned" is replaced by the pins at `18f0668`.
- **page-classification:** CONTRIBUTING's branch table; `licences.md`/`models.md` state that the RegNetY base
  (`regnety_160.swag_ft_in1k`, SWAG) is CC BY-NC 4.0; `para_config.txt` is unchanged until #6 answers.
- Plans 13, 40 and 81 and digest 40 updated.

## 2026-10-26 (morning) — The first Monday with the pins; the #13 letters for the co-author round
- **Lanes (#81):** every scheduled lane of the six tools and the hub green, the first Monday on pinned workflows,
  except the weekly Security & Supply-chain scan of digital-convert, nlp-enrich and keyword-extract: Trivy could not
  download its database (`mirror.gcr.io`, 404 for the layer, 05:12–05:16 UTC), so nothing was scanned. One re-run
  each is asked of the maintainer; `ci_policy.md` (Noise) records the case, which a release's CVE gate would meet
  the same way.
- **#13:** `plans/13.letters.md` follows the manuscript of 25 October (v17): the title, the abstract, the authors
  and affiliations as printed, Kate as corresponding author, the software identifiers the paper cites; letter 2
  points to the PDF's own statements. The plan names the 28 October step.
- Plans 13 and 81 updated.

## 2026-10-26 (triage) — Every open issue read against the seven repositories
- **Scope:** the 25 open issues and one PR of the seven repositories (project 21's board is not readable here), each
  checked against its thread, its plan and digest, and the `test` heads (equal to the default branches).
- **Closable:** none. **Moved:** #78's Monitoring is met (nlp-enrich's first scheduled LINDAT check green, 10-26
  07:12; the translator's daily since 10-23).
- **Boxes and comments drafted for the maintainer:** #78 (Monitoring), #79 (98 and 101, with the three missing
  relocation maps), #81 (the three provable boxes), #6 (box 1, with a link to the licence summary), #4 (the "???"
  line as the six tool records), #56 (the current repositories; after the pilot), and comments on #10 (deferred after
  the pilot, the maintainer's decision), #15 (the IJDL submission closed; IJDAR proposed; Pavel asked to review the
  corrected evaluation, as motyc suggested), #24, nlp-enrich#7 and #18 (deferred after the pilot, never said on
  their threads), page-classification#62 (`@dependabot rebase`: red only from its stale base).
- **Left with others:** the rulesets and branch protection (@stranak; none of the 14 default and `test` branches is
  protected, and four tools still lack the `v*` tag ruleset), the LINDAT terms (@stranak, AMČR), the crate root,
  `0xSpVP` and the data copies (motyc), the #79 review and the keyword-extract halves (@david-spacil), the
  11 November images and the acceptance (AMČR).
- **Fixed in the repositories:** the **Record** rows of `docs_site/workflows/digital-convert.md` and
  `keyword-extract.md`; `docs/docker_gha_roadmap.md` (W7) says `issue-log-refresh.yml` was deleted in `3ea60ff`.
  In the tools: three READMEs link their SSHOMP records, translator's silent vocabulary-test skip, nlp-enrich's
  `v.0.4.0` row, keyword-extract's workflow comments.
- **Not changed, on purpose:** page-classification's two strict xfails on `v4.3.1`. In the sweep numbering the
  registry documents, `v4.3.x` is EfficientNetV2-L, so reordering the keys would break those revisions; it stays a
  documented collision. Also the hub's provenance tables (they name the release they were read at), the pilot page's
  commit-pinned runbooks, translator's deliberate `v1.3.0-beta` vocabulary pin.
- **Cluster jobs for the maintainer:** ocr-postprocess#8's two rerun reports (print them, or submit
  `tools/page_stats_rerun.sh` for a missing one) and digital-convert#5's C5 routing counts (the samples job, then a
  CPU job that compares its `/describe` reports with C4's in `data_samples/`, counts only).
- **#13:** David Spáčil resolved his three `CHECK(David)` notes in Overleaf (10-26 07:29; v18 builds at 14 pages,
  4,709 words); the 28 October comment now names his corrections, and letter 2's table offers the Brno affiliation
  to the three acknowledged contributors if they choose co-authorship.
- Plans and digests 4, 6, 10, 13, 15, 16, 22, 24, 56, 66, 78, 79 and 81 updated.

## 2026-10-27 – 10-28 — The alignment released; four releases repaired; the paper's citations; Galaxy round 2

- **Released, each with a GitHub release and `images.json`:** page-classification `v1.10.5-beta`, ocr-postprocess
  `v1.13.1-beta`, keyword-extract `v1.5.1-beta` (10-27), translator `v1.6.1-beta` (10-28). digital-convert
  `v1.3.0-beta` and nlp-enrich `v1.2.0-beta` were released on 10-26. The service–CLI alignment is in all six (#72).
- **The failed tags and their guards (#72, #81):** four tags published images but no release. The causes were the
  bundle `cp` list (page-classification, ocr-postprocess), stale vocabulary stamps (keyword-extract), a torch-only
  test's stand-in (page-classification `v1.10.4`) and the runner's Python 3.14 (translator). Each now fails on push.
- **Hub:** `atrium_rocrate.py` names each tool's own authors from its `CITATION.cff` (`PROGRAM_AUTHORS`; `CORE_AUTHORS`
  for a program it does not list); its shared test and the self-check follow; the tools re-vendor it after the `v1`
  move. The six workflow pages are re-read at the new releases, and the pilot page lists them.
- **Documentation (#79, #6):** decorative emoji out of the tools' user pages; the agreed licence-label wording in
  ocr-postprocess and digital-convert; flags, version examples and runbooks checked at the new tags.
- **#13:** citation-only edits to v27 prepared as files (HF models, Process Run Crate, "Taming the Beast", KER, YAKE
  2018); no undefined citation in a TeX Live build. Pavel's rule of 10-27 ("without any AI") is recorded; using the
  edits is Kate's and Pavel's call.
- **#4:** the six redrawn diagrams reviewed against the code; the differences are suggestions in plan § 9.
- **#66:** the refined page-classification wrapper (image `1.10.5-beta`, a data manager for staged models, PDFs, the
  ensemble, one workflow), lint-clean and its job scripts run under Docker against the real entry point; a plan for
  the other five, which first need the same entry-point change.
- Plans and digests 4, 6, 13, 66, 67, 72, 77, 79 and 81 updated.

## 2026-10-28 (afternoon) — #72: the two differences left, aligned

- **page-classification `v1.11.0-beta`** (to tag): the service puts a transparent image on white, as the command line
  does, and `version=all` averages each member's own top-N, as `--best`.
- **ocr-postprocess `v1.14.0-beta`** (to tag): a blank line is an `Empty` line numbered with the rest on both sides (an
  ALTO page's paragraph breaks; a text-lines input's only with `KEEP_BLANK_LINES`, which the service now reads);
  `reading_order=alto` reads the page with the vendored alto-tools, as `--method alto-tools`; a page's `quality_score`
  is the batch's mean of its `Clear` and `Noisy` lines on both sides. The parity tests run the batch stages themselves.
- The #72 plan says what a blank line is, for motyc's question; whether born-digital inputs keep them by default is open.
- `atrium_rocrate.py` is re-vendored in all six tools; `v1` = `5a996d3`.

## 2026-10-28 (evening) — Para-drift red in all six tools; the re-vendor now checks the pins

- **Released:** page-classification `v1.11.0-beta` and ocr-postprocess `v1.14.0-beta` (#72), each with its GitHub release.
- **Para-drift red in all six tools** (`test`, the default branches, page-classification's `vit`) since the morning
  pushes: `atrium_rocrate.py` and its test were re-vendored from `5a996d3` (`v1`) while every caller still passed
  `hub-ref: 18f0668`, the pin of 10-25, and para-drift reads the canonical files at the pin. Between the two commits
  only those two files changed, so moving the pins to `v1` (`scripts/pin_hub_reusables.py`, rehearsed: only pin lines
  change, the lint with `--require-sha-pins` and pre-commit clean in all six) restores it without changing any workflow.
- **Guard:** `scripts/revendor_shared.sh` reads each tool's pins (`pin_hub_reusables.py --print-pins`, new) and exits 1
  when a pinned commit has other canonical files than the hub checkout, with the sweep command; `--check` against the six
  as they are fails, and passes after the sweep. `tests/test_revendor_pins.py` (a scratch hub with two commits) and a
  `--print-pins` test. `docs/docker_gha.md` "The procedure" now reads: land the hub change, move `v1`, then one commit
  per tool with the copies and the pins; `docs/document_schema.md` and `docs/release_trust.md` point to it.
- **Hub pre-commit red on `d6b27f1`:** this file ended with a blank line (end-of-file-fixer); fixed. Every delivery now
  runs the repository's pre-commit hooks on the files it changes.

## 2026-10-29 — #72/#77: each tool's two entry points compared case by case; six pilot candidates

- **Method:** each tool's command line and service ran the same inputs over a matrix of input kinds and options, the
  real code on both sides and only the model or remote call stubbed alike (scratch harnesses, not committed):
  page-classification 50 cases, digital-convert 240, nlp-enrich 38, keyword-extract 90, translator 256;
  ocr-postprocess by its 99 parity tests and the audit. What differed is fixed or documented in each tool's
  `docs/usage.md` parity table; the per-tool list is in the #72 plan.
- **Candidates (to tag):** page-classification `v1.12.0-beta` (one ensemble average, unrounded; a failing member left
  out), ocr-postprocess `v1.15.0-beta` (ALTO without coordinates and an out-of-memory page kept, as the service does),
  digital-convert `v1.4.0-beta` (an unopenable or invalid seed refused or accreted alike), nlp-enrich `v1.3.0-beta`
  (the CLI's doc_id in the service, `include_record`), keyword-extract `v1.6.0-beta` (one licence list per method),
  translator `v1.7.0-beta` (the same paradata keys from the service).
- **Cross-tool:** a CLI run outside the checkout read `para_config.txt` from the working directory and recorded version
  `unknown`; keyword-extract, the translator and nlp-enrich's TEITOK projection now pass the repository root.
- **Docs:** each tool's README, usage, configuration and service README re-read against its source; the OpenAPI
  descriptions corrected in the code and the specs regenerated.
- **Hub:** the pilot page lists the candidates and links each runbook at its tag; the six workflow pages are read at
  the new releases; `pipelines.md` says what keyword-extract reads. Found: `atrium_document.merge_block` raises
  `AttributeError` on a baseline whose `pages` is not a list (left for after the tags).
- **Order:** the pin sweep to `v1` = `9a08026` first (para-drift red in all six since 10-28), then the release
  commits and the tags. Plans and digests 72 and 77 updated; a #77 comment drafted.

## 2026-10-29 (noon) — The six pilot tags; para-drift and a Trivy DB retry

- **Tagged 11:41–11:54 UTC**, the `test` heads equal to the prepared commits. Released: nlp-enrich `v1.3.0-beta`
  (11:48), translator `v1.7.0-beta` (11:50), page-classification `v1.12.0-beta` (12:00), digital-convert
  `v1.4.0-beta` (12:01), ocr-postprocess `v1.15.0-beta` (12:07), keyword-extract `v1.6.0-beta` last (its three
  images). Each release carries `images.json` (two images each; keyword-extract three); `runbook_check.py --ref`
  passes on all six tags. Nothing of the follow-up below needs a tag.
- **Red on every push, in all six: Paradata Canonical Drift.** The pin sweep had not been run, so the callers still
  pass `hub-ref: 18f0668` and para-drift compares the re-vendored `atrium_rocrate.py` and its test with that commit.
  It does not block a release. The sweep moves the pins to the commit `v1` points to after this hub change.
- **The weekly Security scans of 10-26 (digital-convert, keyword-extract) failed** on Trivy's DB download:
  `mirror.gcr.io` answered 404, and Trivy tries its second source only after an error it counts as temporary. The
  release job makes the same download after its images are pushed. Both report-only scans
  (`docker-tool.reusable.yml`, `security.reusable.yml`) now retry once from `ghcr.io`; the retry is not
  `continue-on-error`, and the CVE release gate reads the DB already on disk. Recorded in
  `docs/decisions/docker-tool-reusable.md` ("Trivy DB retry"); `tests/test_trivy_db_retry.py` holds the shape.

## 2026-10-29 (evening) — #72's last items met; one shared fix and six patch releases prepared

- **Seen since the noon entry:**
  - **The pin sweep ran** (12:15–12:17 UTC, "fix GHA problems" in all six). Every tool calls the hub at `b07090f`
    (= `v1`), 8 callers and 1–3 action steps each, so para-drift is green again.
  - **The four missing rulesets are on.** stranak added the "Protect v* Tags" ruleset to ocr-postprocess,
    digital-convert, keyword-extract and the translator at 10:18–10:19 UTC (#72, 10:20), before the six tags, so the
    ruleset is now in 6 of 6.
  - **keyword-extract `v1.6.0-beta`** was released at 12:49 UTC, not before noon: its `-llm` image took 44 minutes
    to build. All six releases of 10-29 are now immutable and carry `images.json`.
  - **E2E:** the scanned-document E2E is green on those tags (run 40871582603). The born-digital lane has not yet
    run on digital-convert 1.4.0 (next: 10-31 06:00).
  - **Weekly scans:** the Security scans of 10-26 were never re-run. The scans of 11-02 are the first run with the
    Trivy retry.
- **#72, `merge_block` (the fix decided at noon, built now that the tags exist):**
  - `atrium_document.py` raises `InvalidRecordError` (a `ValueError` with `reason = "invalid_record"`) when a
    list block the merge adds rows to is not a list of objects, before anything is written. It used to be an
    `AttributeError`: a 500 from a service, a traceback from a CLI.
  - `atrium_service.attach_error_handlers()` answers it with 422 `invalid_record`. The registry text names the case,
    so all six specs carry it.
  - Tests: `tests/test_document_block_shape.py` (new) and `tests/test_atrium_service.py`.
  - digital-convert's command line exits 3 `invalid_record`, as its service.
  - The other five CLIs report the named error.
  - Each tool's README error row names the blocks that tool merges into (the translator merges none). Also
    updated: `docs/agent_skill_strategy.md`, `docs/document_schema.md` (rule 6) and the runbook template.
- **Six patch releases prepared (the maintainer's decision):** page-classification `v1.12.1-beta`,
  ocr-postprocess `v1.15.1-beta`, digital-convert `v1.4.1-beta`, nlp-enrich `v1.3.1-beta`, keyword-extract
  `v1.6.1-beta`, translator `v1.7.1-beta`.
  - Each changes `CITATION.cff`, `para_config.txt`, the spec's version and registry text, a CONTRIBUTING row and the
    version examples. keyword-extract's vocabulary sidecars are restamped (`vocab_build.py --from-flat --skos`:
    only the stamps and times change).
  - The pilot candidates move to these releases. `docs_site/pilot.md` and the acceptance runbook's examples go in
    a second hub archive, unpacked after the tags.
- **Decided fixes carried by the same releases:**
  - the translator's release runs on `v*` tags (#81 A.3), and its `data_samples/README.md` says "calculated
    licence summary" (#6);
  - keyword-extract's quick start sets `DEFAULT_KW_METHOD=yake`, so "no model to download" holds, and its YAKE line
    no longer says a run "is declared AGPL-3.0";
  - the page-classification and translator READMEs link the style guide on `main`.
- **Hub docs:**
  - `release_trust.md`: the state of 10-29.
  - `ci_policy.md`:
    - the other five checked on their first gated tags (the decision of 10-26);
    - what a published image does not promise (images without a release are not a release);
    - the Trivy retry;
    - the map's rows.
  - `docker_gha.md`: the "immutable `v1.x.y` tag" sentence goes (the maintainer: drop it), and the commit pins
    close the old trade-off.
  - `external-tools.md`: the tools call the hub by commit.
  - The workflow pages:
    - "each component's licence" for "the licence it resolved to";
    - `13eHAZ` to be rebuilt;
    - the Sources row names `jGxgQI` and `j9fqxo`;
    - digital-convert names its `0xSpVP` step.
- **Decisions of this round (the maintainer):**
  - archives only: the vendored shared files are not in the tool archives, and the hub's `revendor_shared.sh`
    writes them;
  - `release_trust.md`'s admin-bypass wording is kept;
  - #72 and #67 are proposed for closing, with flexiconv's missing LICENSE moved to #6;
  - the translator gets a patch release too, so that all six candidates carry one generation of the shared modules
    and specs, although its answers do not change (motyc's "no routine docs-only patch releases", #79 10-21, was
    weighed);
  - the published releases' notes are not amended: the gaps go into the repositories' logs and the patch
    releases' notes.
- **Order:**
  1. the hub, then move `v1`;
  2. in each tool, one commit: `revendor_shared.sh`, the tool archive, `pin_hub_reusables.py --sha`, then
     `revendor_shared.sh --check`;
  3. the six tags;
  4. the hub's after-tags archive;
  5. the comments.
- **Checks:**
  - hub: 601 passed, 4 skipped, and the shared modules 270 passed, 5 skipped;
  - tools, without torch: page-classification 859, ocr-postprocess 2307, digital-convert 970, nlp-enrich 1117,
    keyword-extract 1058, translator 1217 passed;
  - `mkdocs build --strict`; `docs_check` 7/7; `runbook_check` 6/6; `workflow_lint --require-sha-pins` 6/6;
    pre-commit on the changed files in all seven;
  - `revendor_shared.sh --check`: 145 copies in parity; the pins are stale until the move.
- Plans and digests 4, 6, 17, 40, 67, 72, 77, 79 and 81 updated.

## 2026-11-02 — #6: flexiconv is MIT; motyc's 10-29 answers applied in config and docs

- **flexiconv:** its LICENSE is MIT (`1aed8ca`, 10-29), first tagged in v0.3.11 (`50937b9`, 10-31); its
  `pyproject.toml` still says GPL-3.0-or-later (raised on ufal/flexiconv#1). nlp-enrich and digital-convert pin
  v0.3.11 and declare it MIT; `external-tools.md` and `workflows/nlp-enrich.md` follow.
- **page-classification:** `vit_models` is CC BY-NC 4.0 (motyc: "MIT is software licence … it needs to stay
  CC BY-NC 4.0"); `workflows/page-classification.md` and the document contract's example follow.
- **The calculated licence (motyc: "Even a warning can be missleading"):** `ecosystem/licences.md` replaces "The
  licence the tools compute, and what it is not" with a short "An old field to ignore"; the field is named there
  only. `document-contract.md`, `external-tools.md` (CUBBITT, Ultralytics, back-ends, SPDX: the rank table goes),
  `pipelines.md`, `contracts/rocrate.md`, `architecture.md`, `index.md` and the seven workflow pages list
  components instead. `#what-changes` and `#what-a-run-records` keep their headings.
- **Proposal:** point 2 records option 1, chosen 10-29. The code (crate root, `license_basis`, paradata 3.0) is
  not in this round.
- **#6 records:** the export takes the five comments of 10-29 to 10-30; digest and plan refreshed.
- **Checks:** `mkdocs build --strict`; `docs_check` 7/7; `runbook_check` 6/6.

## 2026-11-02 (evening) — #79 phase F's tool round; the 11-02 CI failures read

- **#79, F3–F7 in the six tools** (prepared, not pushed): README openings of 70–79 words, "What you need", maps by
  reader; runbooks in the template's order with "At a glance"; usage pages by task; "In short" on every evaluation
  and decision page; one working-records pointer per tool. Map: `plans/79.F-relocation_map.md`.
- **Hub:** the glossary takes 14 terms (59 in all); `development-history.md` links each tool's working-records
  section; the runbook template's optional "Shutdown behaviour"; the ocr-postprocess landing title;
  `operations.md`'s translator egress (the image carries FastText).
- **CI on the 11-02 `test` heads:** ocr-postprocess, nlp-enrich, translator and the hub green. digital-convert's
  para-drift red: `ADOPTED` still named nlp-enrich `477f68c` (fixed: `ba81709`, `v1.3.2-beta`). page-classification's
  api smoke test: the service answers nothing until its five models are downloaded and warm, and a slow download
  passed the 270 s health budget (re-run; a lasting fix needs `/health` during warm-up or a cached model volume).
  keyword-extract's `llm` build-and-push hit the 45-minute job limit during Trivy (re-run; the `test` run of 10-29
  took 31 minutes).
- **Checks:** `docs_check` 7/7, `runbook_check` 6/6, `mkdocs build --strict`, the six suites unchanged, the anchored
  links between the repositories (68) resolve.
- Plans and digests 79 updated.

## 2026-11-03 — What the green runs on the 11-02 `test` heads hid; CI fixes in the hub and the six tools

Every run on the seven `test` heads (hub `bd475e6`) was green. Their logs showed what the green hid. Prepared, not
pushed.

- **Hub workflows:**
  - **`docker-tool.reusable.yml`, build cache:** each target and job has its own cache scope, `mode=min`,
    `ignore-error`. Unscoped, every build overwrote one shared entry; keyword-extract's `llm` build missed it and
    spent 2182 s exporting it (11-02).
  - **The `LOG_LEVEL=WARNING` probe** also fails on uvicorn's `INFO:` lines. It printed "confirmed: no INFO record"
    above them, in all six.
  - **Trivy:** 0.76.1 instead of the action's 0.70.0, in both reusables. The CRITICAL and HIGH counts now reach the
    job summary (report-only).
  - **`hub-self-check.yml`:** full history with tags, the six tools' `test` heads cloned beside the hub, `ruff` and
    `httpx2`, `-rs`. 21 release-gate tests had skipped on every run.
  - **Smaller:**
    - CodeQL extracts with Python 3.11;
    - the E2E keyword step gets `HF_TOKEN`;
    - `pages.yml` reports a build-only run as one, and its deployed text no longer says Pages is unset.
  - **Records:** `ci_policy.md` rows; `decisions/docker-tool-reusable.md` § Build cache and § Log level suppression.
- **Tools** (each one's DEVLOG has the detail):
  - **All six:** uvicorn gets the configured log level.
  - **page-classification:**
    - the CLI checks an AMČR seed against the seed profile; the full schema had demoted its own output check on every pilot run;
    - `/health` answers while the models load;
    - `v4.3.1` resolves to RegNetY.
  - **Tests that ran in no lane now run:**
    - ocr-postprocess: 6, placeholder modules;
    - nlp-enrich: 1, a module-level skip;
    - keyword-extract: `llm_run`, gated on the optional pysqlite3.
  - **Also:** `ruff-check`; `httpx2`; the weekly scans target `-api`; scheduled lanes install what their tests need.
- **Checks:**
  - **Suites:** the six suites pass (page-classification 830, +7; nlp-enrich +1; the rest unchanged without torch).
    With torch: page-classification 921 passed (coverage 71.7 %), ocr-postprocess 2318, keyword-extract's LLM tests 68.
  - **Hub:** 600 passed with the six beside it; with tags, the tag test passes too. `workflow_lint` OK.
  - **Docs:** `docs_check` 7/7, `runbook_check` 6/6.
  - **Log level:** dc, kw, nlp, translator and pc started with `LOG_LEVEL=WARNING` log no INFO line, in either format; ocr passes WARNING to uvicorn.
  - **page-classification start-up:** `/health` 200 at 11 s, `/ready` 503 during warm-up, exit 1.25 s after SIGTERM.
- **Yours:**
  1. merge digital-convert `test` into `main` (its para-drift there still runs `055cc21`);
  2. push the tools, then the hub; move `v1`; re-pin with `pin_hub_reusables.py --sha`. The probe's stricter grep needs the tools' uvicorn fix first;
  3. `CODECOV_TOKEN` is empty in all six;
  4. Dependabot has not run in digital-convert since 10-18, and never in ocr-postprocess.

## 2026-11-03 (afternoon) — The tools' pins move to `6a10787`; six patch releases prepared

- **`v1` = `6a10787`** (the CI-audit commit). No canonical shared file changed since the tools' pin `439488bb`, so the
  sweep needs no re-vendoring: `scripts/pin_hub_reusables.py --sha 6a10787…` moves 48 callers and 10 action steps
  in 58 files. Dry run on the six `test` heads: one ref per repo, and `workflow_lint --require-sha-pins` OK in all six.
  The sweep itself runs on the maintainers' machine.
- **`docs/ci_policy.md`:** the Workflow-policy row names the new pin (it still said `b07090f`, which `439488bb`
  replaced on 10-29).
- **Releases prepared** (version files, CONTRIBUTING rows, notes):
  - page-classification v1.12.2-beta;
  - ocr-postprocess v1.15.2-beta;
  - digital-convert v1.4.2-beta;
  - nlp-enrich v1.3.2-beta, the release digital-convert's `ADOPTED` names;
  - keyword-extract v1.6.2-beta;
  - translator v1.7.2-beta.

## 2026-11-03 (evening) — The releases' runs read; no build cache on tags, and the scan summary lists findings

The six releases and the pin move to `6a10787` landed as prepared. Every run since 15:30Z is green but one:
- the stricter LOG_LEVEL probe passes in all six;
- Trivy is 0.76.1;
- CRITICAL is 0 everywhere;
- digital-convert's `main` para-drift is green.

- **keyword-extract `test`:** `build-and-push (llm)` failed on a read timeout from `download-r2.pytorch.org` (25.7
  of 196.2 MB of the CPU torch wheel). The tag's release run succeeded. Fixed in the three Dockerfiles that download
  torch there (keyword-extract, ocr-postprocess, page-classification): `PIP_DEFAULT_TIMEOUT=60` and
  `PIP_RESUME_RETRIES=5`.
- **Build cache, `docker-tool.reusable.yml`:** none on a tag. A tag run restores only its own ref's caches and the
  default branch's, and neither holds these, so each tag build exported minutes of cache that no run could read
  (keyword-extract `llm` 374 s). The `test` scopes are reused from the next push on.
  History: `decisions/docker-tool-reusable.md` § Build cache.
- **Scan summary:** the count step in both reusables also lists each CRITICAL and HIGH finding (ID, package,
  installed, fixed; the first 20). The first runs counted HIGH 5 in page-classification and ocr-postprocess and 2
  in the other four, without saying which.
- **New test:** `tests/test_build_cache_and_scan_summary.py` checks both build caches (scoped, off on tags) and runs
  the summary script, the same in both reusables, on a Trivy-shaped SARIF.
- **nlp-enrich v1.3.2-beta** was tagged on `af74dea`, before its pin commit `17bbf81`, so it was built with the old
  pin `439488bb`. Its CONTRIBUTING row says so now, and its release notes need the same edit.
- **Yours after this commit:**
  - move `v1` to it;
  - run the pin sweep with its SHA;
  - merge page-classification `test` → `master`.

## 2026-11-04 — The week's comments read into the records; the next round listed

- **Why:** the digests and plans were written from the exports of 10-29 15:36. Comments and body edits since then
  were missing from them.
- **Read (GitHub, 11-04):**
  - the 26 open issues of the seven repositories;
  - every issue updated since 10-28 (none closed);
  - every scheduled run of the seven repositories from 10-28 to 11-04.

  Eleven tracked issues changed: hub #4, #6, #13, #22, #66, #67, #72, #77, #79, #81 and page-classification#58. The
  others have no activity in the window (#10, #15, #16, #17, #24, #40, #56, #78; digital-convert#5,
  keyword-extract#2, nlp-enrich#7 and #18, ocr-postprocess#4).
- **Exports refreshed** (missing comments appended in the export's format; body edits; ticked boxes; footer dated):
  - #4: the body rewritten 10-29 15:43, nine records, all ticked;
  - #6, #66, #77: one comment each;
  - #22: the body's UPD and one comment;
  - #67 and #72: two comments each;
  - #79: one comment, and one box ticked;
  - #81: one comment, and two boxes ticked;
  - page-classification#58: the body's UPD and one comment.

  The #13 export was already complete.
- **Pairs refreshed:** 4, 6, 13, 22, 66, 67, 72, 77, 79 and 81; page-classification 58 (with an entry in its
  DEVLOG). Each gets a dated section and a "next round" list.
- **Found:**
  1. **#6, the code half is not built.** The 11-02 comment says "The code follows". The canonical
     `docs/templates/shared/atrium_rocrate.py` still puts the calculated licence on the crate root (:885, :1155;
     described at :355). `para_licenses.py` still writes the "most restrictive" sentence (:180). No repository has
     `license_basis`.
  2. **The CSV's `CATEGORY` column is missing from three summaries.** Mark's `planemo test` expected
     `FILE,PAGE,CLASS-1,SCORE-1`; at `-tn 1` page-classification adds `CATEGORY` (`utils.py:176`). It is documented
     only in `docs/reference/outputs.md:23`. The summaries that omit it: page-classification `README.md:16`,
     `docs/how-it-works.md:187`, and the hub's `docs_site/workflows/page-classification.md:72`.
  3. **#77, two candidate sets.** The thread and `docs_site/pilot.md` name the `.1` releases; the `.2` releases of
     11-03 are newer and change what an operator sees (uvicorn's log level; page-classification's `/health` during
     warm-up).
  4. **#72, the 10-29 comment is overtaken.** Its "flexiconv still has no LICENSE" was overtaken that evening (MIT,
     `1aed8ca`). motyc's 10-28 question, what a blank line is, was never answered on the thread.
  5. **#13, the deadline is now 30 November** (motyc, 10-29), and the plan's October schedule is marked superseded. The
     10-28 comment reports AI-assisted reference work; Pavel's 10-27 rule allows a spellchecker only.
  6. **#79:** the "cross-links" box was ticked on 10-29; the 11-02 records still called it tickable.
  7. **Scheduled lanes:** one red run in the window, ocr-postprocess `scheduled-smoke` (41764533125, 11-04). It failed
     at install: `scipy>=1.18.1` (`setup/requirements-finetune.txt`, since `247b6ae`, 10-13) needs Python ≥ 3.12, and
     the lane runs 3.11. The file joined the lane in the 11-03 audit (`0590568`), so this was its first run with it.
     It opened ocr-postprocess#9, whose fixed text guesses an upstream model move.
     - page-classification#64 is stale: the lane failed on 10-27 (`page_inputs` missing at `1191e20`) and is green
       every day since 10-28.
     - Before the window, `security.yml` failed on 10-26 in digital-convert, keyword-extract and nlp-enrich; it was
       green on 11-02, the Trivy DB retry's first scheduled run.
     - nlp-enrich's `gpu-inference.yml` no longer exists; its last scheduled run (07-27, cancelled) is history.
- **Next round, to implement:**
  1. **ocr-postprocess, the red lane:** `scipy>=1.17.1` (the last release for Python 3.11; scikit-learn 1.9.1 needs
     ≥ 1.10.0), and a Dependabot `ignore` for `scipy >= 1.18` beside numpy's, with the same reason. Optionally, a
     push-time check that each lane's `REQUIREMENTS` set resolves on the lane's Python. Then dispatch
     `scheduled-smoke` and close #9 on green.
  2. **page-classification#64:** close it, citing the green runs since 10-28.
  3. **`CATEGORY`:**
     - the three summaries above name it and link `docs/reference/outputs.md`;
     - our copy of the Galaxy wrapper takes Mark's `,CATEGORY` line.
  4. **#6 step 1** in `docs/templates/shared/`, then re-vendored to the six tools, with tests:
     - `#no-licence-asserted` on the crate root;
     - no "most restrictive" sentence;
     - `provenance.license_basis: "calculated"`.
  5. **#77:** the candidate decision (recommended `.2`). Then `runbook_check.py --ref`, `docs_site/pilot.md` and
     `docs/k8s_acceptance_runbook.md` on the chosen tags, and both E2E lanes dispatched on that set.
  6. **#4:** the SSHOMP version fields at the chosen releases.
- **Next round, comment drafts for the maintainer to post** (raw Markdown, short, nothing the thread already says):
  - **#4:** after the SSHOMP check: which records are public, the versions, and what remains.
  - **#6:** after the code: what a record and a crate say now, with one example.
  - **#13:** only a short notice before a revision round, then the submission links (motyc's rule: no change lists).
  - **#66:** to Mark: thanks; why `CATEGORY` exists; our run once the tool is on the test instance.
  - **#72:** the flexiconv and release corrections, and the blank-line answer.
  - **#77:** the final candidate set with its six `-api` digests and the E2E runs.
  - **#79:** to @david-spacil, the READMEs and runbooks changed; to @stranak, the acknowledgement wording.
  - **#81:** the scheduled-lane fix; propose closing, with C as later work.
  - **ocr-postprocess#9 and page-classification#64:** the cause and the green run, on closing.
- **Next round, body boxes to tick:**
  - **now:** #6 box 1 ("review and summarise"; the summary was posted 10-29);
  - **after D (6 November):** the three open #79 boxes;
  - **already all ticked:** #4, #67, #77, #81;
  - **not ticked:** #6 box 2, which stays open for #78. The other changed issues have no checkboxes.
- **Checks:** the comment counts in the exports match GitHub; every comment ID from 10-28 on appears in its export and
  its digest; relative links in the changed files resolve; no trailing whitespace in the changed digests and plans.
- Not pushed: files delivered in chat.

## 2026-11-04 (fix round) — #6 step 1 in the shared modules; six `.3` releases; the red lane fixed

The round the entry above listed. Prepared, not pushed. **The maintainer's decision (11-04):** the pilot
candidates are six `.3` releases carrying #6's step 1.

- **#6, step 1 of the rights proposal** (`docs/templates/shared/`, then `scripts/revendor_shared.sh` into the six
  tools, byte-identical):
  - **`atrium_rocrate.py`:**
    - a document or run crate's root `license` names `#no-licence-asserted`, a contextual entity that asserts
      nothing; its description says the rights depend on the source and on AMČR's permission;
    - the default root description says the rights are not established;
    - the calculated value is not exported, and the "most restrictive" entity is gone;
    - a fragment carries no licence entity;
    - `wrap_fragment()` takes a licence only when the host asserts one, and its stub root names the same entity
      otherwise (the CLI's `--wrap` and `tools/ci/rocrate_check.py` follow).
  - **`atrium_document.py`:** `provenance.license_basis: "calculated"` (`LICENSE_BASIS_CALCULATED`), in
    `_provenance()` and `merge_document_records()`, also on the conservative default. An older record gets it when
    next written.
  - **Schema:** `license_basis` declared (closed enum `calculated`). It is registered in `test_schema_freeze.py`'s
    `POST_FREEZE_CHANGES`, with a changelog section and register row in `docs/document_schema.md`;
    `tests/test_document_required.py`'s floor shape carries it. `doc-schema-v1` is untouched; a record with the
    field still validates under it.
  - **`para_licenses.py`:** the notes list the components and say no output licence is asserted, and name the
    NON-COMMERCIAL and SHARE-ALIKE components. The "Effective output license … most restrictive" sentence is gone;
    `effective_license` and the flags stay, as the calculated label.
  - **Tests:** a `TestNoLicenceAsserted` class (7 tests) and a record/merge test in the canonical files; the
    `--wrap` CLI test asserts the new root.
  - **Hub:**
    - `fixtures/atrium_document.example.json`;
    - `docs/rocrate_export.md` (the mapping row, the example root, and the re-vendor paragraph, which pointed at
      the pre-pin "one window" procedure and now points to `docker_gha.md`);
    - the site's `ecosystem/licences.md` (what is done, what is next), `contracts/rocrate.md` and
      `ecosystem/document-contract.md`.
  - **Tools:**
    - each `service/openapi.json` carries the new record schema (digest `13349c066d40`). It was rebuilt the way
      `atrium_service._finish_openapi()` hoists the schema; the method reproduces the committed `.2` specs byte
      for byte;
    - ocr-postprocess `run_pipeline.py` prints the component count, not "Effective output license";
    - the licence/paradata pages of translator, nlp-enrich and digital-convert.
- **ocr-postprocess's red scheduled lane (#9):**
  - `scipy>=1.17.1,<1.18`;
  - `numpy>=2.4.6,<2.5` in its three requirement files;
  - Dependabot ignores scipy >= 1.18.

  59 floors in the seven repositories were checked against PyPI; no other one excludes Python 3.11.
- **The `CATEGORY` column (#66):** page-classification's README and `docs/how-it-works.md`, and the hub's
  `workflows/page-classification.md`. The wrapper zip on #66 answers 403 here, so Mark's copy is the reference.
- **Six `.3` releases prepared:**
  - page-classification `v1.12.3-beta`, ocr-postprocess `v1.15.3-beta`, digital-convert `v1.4.3-beta`,
    nlp-enrich `v1.3.3-beta`, keyword-extract `v1.6.3-beta`, translator `v1.7.3-beta`;
  - in each: `CITATION.cff`, `para_config.txt`, the spec, the version examples and the `CONTRIBUTING.md` row;
  - keyword-extract's three vocabulary sidecars re-stamped by `vocab_build.py`.

  digital-convert's `ADOPTED` is unchanged (no TEITOK file moved).
- **After the tags** (a separate archive): `docs_site/pilot.md` and `docs/k8s_acceptance_runbook.md` on `.3`.
  `docs/release_trust.md`'s table stays: it is the dated evidence of the 10-29 pin sweep.
- **Records:** the 11-04 sections of the pairs 4, 6, 66, 72, 77 and 81 have a fix-round block. Comment drafts for
  #4, #6, #66, #72, #77, #79, #81, ocr-postprocess#9 and page-classification#64 are in chat.
- **Checks (Python 3.11):**

  | Suite                  | Result                             |
  |------------------------|------------------------------------|
  | hub `tests/`           | 604 passed, 6 skipped              |
  | canonical shared tests | 279 passed, 5 skipped              |
  | page-classification    | 838 passed, 17 skipped             |
  | ocr-postprocess        | 2320 passed, 14 skipped, 2 xfailed |
  | digital-convert        | 980 passed, 4 skipped              |
  | nlp-enrich             | 1128 passed, 11 skipped            |
  | keyword-extract        | 1030 passed, 7 skipped             |
  | translator             | 1234 passed, 1 skipped             |

  - the six tool suites ran without torch;
  - each tool's OpenAPI contract test: 12 of 12;
  - `check_version.py --tag` agrees in all six;
  - the 24 vendored selftests pass;
  - `docs_check` 7/7, `runbook_check` 6/6, `mkdocs build --strict` (also with the after-tags pages);
  - ruff clean.
- **Not run here:** rocrate-validator, because this session cannot reach w3id.org; `hub-self-check` runs it on the
  push.
- **Yours, in order:**
  1. push the hub and move `v1` to it;
  2. in each tool, `python3 scripts/pin_hub_reusables.py --sha <v1>` from the hub, committed with the copies
     (`revendor_shared.sh` now reports the pins STALE, as it should before that);
  3. push the six;
  4. tag `.3`;
  5. apply the after-tags archive;
  6. dispatch both E2E lanes and ocr-postprocess `scheduled-smoke`;
  7. post the comments, and close ocr-postprocess#9 and page-classification#64.
- Not pushed: files delivered in chat.

## 2026-11-04 (after the `.3` push) — CI read on the new commits; three releases out; a pause before the Trivy retry

- **Read (10:08–10:30Z):** the pushed heads of the seven repositories and every run on them.
  - hub `14110d7` (`v1`); page-classification `0a96bce`; ocr-postprocess `9ab887a`; digital-convert `c4587c1`;
    nlp-enrich `b0e80ca`; keyword-extract `a137011`; translator `31cd016`.
  - The pushed files equal the fix-round files byte for byte; the workflows pin `14110d7`.
  - Every push run is green, para-drift included.
- **The releases:**

  | Tool                | `.3`             | State (11-04, 10:30Z)                                                                                                    |
  |---------------------|------------------|--------------------------------------------------------------------------------------------------------------------------|
  | page-classification | `v1.12.3-beta`   | released 10:13Z                                                                                                          |
  | ocr-postprocess     | `v1.15.3-beta`   | released 10:00Z                                                                                                          |
  | nlp-enrich          | `v1.3.3-beta`    | released 10:04Z                                                                                                          |
  | keyword-extract     | `v1.6.3-beta`    | the first tag was `v1.6.3.-beta` (stray dot; no run). The right tag is pushed; its Release run 41813324882 is in progress |
  | translator          | `v1.7.3-beta`    | Release Bundle 41809705322 failed: Trivy's own download exited 6 twice in the api job; no release yet                      |
  | digital-convert     | `v1.4.3-beta`    | the tag exists at `c4587c1`, but no run was created; no release yet                                                       |

- **Causes:**
  - translator: an infra failure. Trivy's binary download exited 6 (host not resolved) on the scan and on its retry
    a second later; the base job installed it 13 s after. Re-running the failed jobs publishes it.
  - keyword-extract: a typo in the tag. It was pushed right at 10:18Z.
  - digital-convert: unknown. The tag push, and the `test` push of the same commit, created no event; `main` ran.
    A push carrying more than three tags creates no tag events. A dispatch of `release.yml` is only a dry run, so an
    admin deletes the tag (a logged bypass of the `v*` ruleset) and pushes it again, alone.
- **Hardening, hub (prepared):**
  - a guarded `sleep 30` between the report-only Trivy scan and its retry, in `docker-tool.reusable.yml` and
    `security.reusable.yml`; the comments and `ci-optional` markers say the scan can fail on Trivy's own download;
  - `tests/test_trivy_db_retry.py` checks that the step between the two only pauses;
  - `decisions/docker-tool-reusable.md` has the note.

  A tool gets it at its next pin sweep; the pilot set is not re-pinned for it.
- **Not yet run on `14110d7`:** the main-only E2E and cross-repo lanes (no `main` push run). The 11-05 schedule runs
  them, or a dispatch once the six are out.
- **Records:** the #77 and #81 plans; DEVLOG entries in translator, keyword-extract and digital-convert. The
  page-classification #58 export, which the push left out, is re-delivered.
- **Local trees:** each repository moved to its pushed `test` head; the stale fix-round working trees are in
  `git stash`.
- **Checks:**
  - hub `tests/` 606 passed, 6 skipped (the Trivy tests 7 of 7);
  - `workflow_lint.py --offline` OK;
  - `mkdocs build --strict`;
  - `docs_check` OK.
- **Release notes** for the six `.3` releases are drafted in chat. Each is the part above the generated
  "Images this release certifies" list.
- Not pushed: files delivered in chat.

## 2026-11-04 (later) — `.4` for three tools; the CVE gate runs once more after a failure

- **Since the last entry:**
  - the maintainer pushed hub `5c25d32` (the pause before the scan's retry; `v1`) and re-pinned digital-convert,
    keyword-extract and translator to it;
  - keyword-extract's corrected tag `v1.6.3-beta` ran: Release 41813324882 failed in `build-and-push (llm)`, step
    "Fail the release on fixable CRITICAL vulnerabilities". Trivy stopped with `failed to extract the archive: stream
    error: stream ID 5; PROTOCOL_ERROR; received from peer` while pulling a layer. There was no finding, and the
    gate had no retry;
  - translator's run 41809705322 was not re-run, and digital-convert's tag still had no run.
- **The maintainer's decision:** the three ship as `.4` with the `.3` code, and the gate retries as well.
- **Hub (prepared):**
  - in `docker-tool.reusable.yml`, the gate has `id: gate` and is `continue-on-error`
    (`ci-optional`: the retry below is blocking); it is followed by a guarded `sleep 30` and the same gate again,
    blocking;
  - `tests/test_trivy_db_retry.py`: `test_the_release_gate_stays_blocking` replaces "is unchanged";
  - `docs/ci_policy.md`, `docs_site/operations.md` (the release gate, step 3) and
    `decisions/docker-tool-reusable.md` § The CVE release gate.
- **Tools (prepared, not tagged):**
  - digital-convert `v1.4.4-beta`, keyword-extract `v1.6.4-beta`, translator `v1.7.4-beta`;
  - version files, the spec's version, the examples, keyword-extract's sidecars, the CONTRIBUTING rows (each says why
    `.3` was not released), and DEVLOG entries;
  - no code change against `.3`.
- **The pilot set:**

  | Tool                | Release        | State (11-04, 10:50Z)                                                                     |
  |---------------------|----------------|-------------------------------------------------------------------------------------------|
  | page-classification | `v1.12.3-beta` | released                                                                                  |
  | ocr-postprocess     | `v1.15.3-beta` | released                                                                                  |
  | nlp-enrich          | `v1.3.3-beta`  | released                                                                                  |
  | digital-convert     | `v1.4.4-beta`  | prepared; `v1.4.3-beta` was tagged, its push created no run                               |
  | keyword-extract     | `v1.6.4-beta`  | prepared; `v1.6.3-beta` failed in the CVE gate on a registry error (run 41813324882)      |
  | translator          | `v1.7.4-beta`  | prepared; `v1.7.3-beta` failed on Trivy's own download (run 41809705322)                  |

- **After tags v2:** `docs_site/pilot.md` and `docs/k8s_acceptance_runbook.md` on this set, outside the tree. With
  them, `mkdocs build --strict`, `test_k8s_handover.py` and `docs_check` pass.
- **Checks:**
  - hub `tests/` 606 passed, 6 skipped; `workflow_lint.py --offline` OK (8 write-scoped pins);
  - digital-convert 980 passed, keyword-extract 1030, translator 1234;
  - `check_version.py --tag` agrees for the three.
- **Yours:**
  1. push the hub and move `v1`;
  2. in each of the three, the pin sweep with the copies, then push `test`;
  3. push each `.4` tag on its own;
  4. when the six are out: the release notes, after tags v2, both E2E lanes, ocr-postprocess `scheduled-smoke`,
     then the comments.

  The three `.3` tags stay unreleased. An admin may delete them and `v1.6.3.-beta` (a logged bypass).
- Not pushed: files delivered in chat.

## 2026-11-04 (afternoon) — The state after the pilot releases; records, pages and pins aligned

- **Read (11:20–13:10Z):** the seven repositories (heads, releases, runs, tags) and the tracked issues. A new
  snapshot, [`digests/project_state_0411.md`](digests/project_state_0411.md), replaces 3009, from before the split.
- **Live:**
  - all six pilot releases are out, immutable, with `images.json`;
  - translator shipped as `v1.7.5-beta` (`17e2832`): `v1.7.4-beta`'s tag push started no run, and the maintainer
    bumped instead of re-tagging;
  - all nine comment drafts are posted (11:22–12:38); ocr-postprocess#9 and page-classification#64 are closed;
  - K4TEL's heads-up on #22 (12:04): handwriting becomes a script attribute; scoring checked against OmniDocBench
    v1.7.
- **Found:**
  1. no E2E lane has run on the final set; the 10:29 pipeline smoke ran while translator's `:latest` was the
     unreleased `1.7.3-beta` image;
  2. page-classification, ocr-postprocess and nlp-enrich still called `14110d7`, without the gate's retry;
  3. `pilot.md` named translator `1.7.4-beta`, and `status.md` the `.1` set;
  4. the records predated the posts (draft, prepared, wrong counts); the #4 and #22 exports lagged by one comment
     each; page-classification's #58 export was never pushed;
  5. wording that called the calculated value an output licence was left in five tools;
  6. translator's `.5` CONTRIBUTING row gave v1.7.4 the cause of v1.7.3;
  7. tool DEVLOG headers named October SHAs and releases;
  8. #79's acknowledgement question did not @-mention stranak.
- **Prepared:**
  - **pins:** page-classification, ocr-postprocess and nlp-enrich to `51aad6c` (28 workflow files), with
    `workflow_lint --require-sha-pins` OK and `revendor_shared.sh --check` in parity;
  - **pages:** `pilot.md` (translator 1.7.5; the set is final), `status.md` (the six pilot releases),
    `release_trust.md` (§ State on 2026-11-04, the five tags without a release), the proposal's status (step 1
    shipped);
  - **tools:** translator's examples, CONTRIBUTING rows and a comment; the `.3` rows of digital-convert and
    keyword-extract; the licence wording in digital-convert (3 files), keyword-extract, ocr-postprocess and
    page-classification; the six DEVLOG headers, and an entry in each;
  - **records:** the #4 and #22 exports to live; the #58 export again; afternoon status and sections in the pairs
    of #4, #6, #22, #66, #72, #77, #79 and #81 (the morning status kept, marked "earlier").
- **Yours:**
  1. tick #6 box 1;
  2. dispatch both E2E lanes on hub `main` and check that `e2e-manifest.json` names the six;
  3. re-run translator CodeQL 41819773270;
  4. post the #79 line for stranak;
  5. optionally, as admin, delete the five unreleased tags.
- Not pushed: files delivered in chat.

## 2026-11-04 (evening) — #13: the v33 candidate of the CAA paper

- **Read:**
  - the v32 manuscript (the Overleaf zip and its PDF, 15 pages);
  - the seven repositories at their `test` heads of 11-04 (hub `aa404be`, the tools at the pilot releases);
  - the hub pages (`docs_site/`) and the agent logs;
  - the SSH OMP records as #4 and #17 track them.
- **Found** (changes since the paper was written, 10-26 – 10-28):
  1. #6 step 1 (hub `14110d7`): `provenance.license_basis: "calculated"` and the `#no-licence-asserted` crate root.
     The permission and output-rights records are agreed but not implemented, so §3.2 and the abstract were behind;
  2. no handwriting flag exists; handwriting is carried by the labels `TEXT_HW` and `LINE_HW`;
  3. the keyword method counts lemmas without KER's tf-idf. The translator protects terms only when a vocabulary is
     configured;
  4. the scanned E2E lane:
     - runs the synthetic page by default;
     - skips line classification, which needs a GPU.

     The born-digital lane covers a garbled text layer, a two-column PDF and DOCX layout;
  5. the archaeological NER model is deferred until after the pilot. The page models are CC BY-NC 4.0, but their
     Hugging Face card still says MIT;
  6. Figure 1 was never referenced in the text, and v31 had dropped the 5,449-page limitation that motyc asked to
     keep. The bibliography's title for `0xSpVP` differs from the record's.

  Table 2 recomputes. "About 29,850 documents per fold" agrees with the previous generation's fold files
  (29,855–29,863).
- **Prepared** (delivered in chat):
  - v33 as full `PCJ-sample.tex` and `PCJ-sample.bib`;
  - the compiled PDF: 17 pages, 4,804 words by texcount (abstract, captions and tables included);
  - a latexdiff PDF;
  - a change log of 26 items, each with its source, and six checks for the co-authors;
  - an outline of a JCAA article of about 9,000 words.

  Built with TeX Live 2023, latexmk and biber: no warnings.
- **Posted (K4TEL, 18:49):** the v33 notice on #13.
- **Records:** evening sections in the #13 digest and plan; the earlier status is kept. The #13 export is not
  refreshed here and lacks the 18:49 comment.
- **Yours:**
  1. refresh the #13 export;
  2. apply v33 in Overleaf as tracked changes and check them by hand;
  3. re-label Figure 3's lines with ocr-postprocess `v1.15.3-beta`;
  4. set the Hugging Face card of `ufal/vit-historical-page` to CC BY-NC 4.0.
- Not pushed: files delivered in chat.

## 2026-11-05 — #13: work after the conference, the versions to cite, PCI's rules

- **Read:**
  - #13's comments 43–46 (stranak 10:16 and 10:31, K4TEL 10:22 and 10:34);
  - PCI Archaeology's guide for authors and submission page (Kate's saved copies, then the live pages);
  - the CAA 2026 proceedings page;
  - JCAA's submission guidelines and editorial policies;
  - the talk's record and slides (Zenodo 19500212, 44 pages) and the CAA paper booklet;
  - the tools' releases up to the talk, including `atrium-alto-postprocess` (read through the git proxy);
  - the AMČR OAI-PMH record of C-TX-192100040, and the Hugging Face card of `ufal/vit-historical-page`.

  The external sites became reachable in the afternoon, once the session's network was opened.
- **Found:**
  1. CAA invites presenters to submit a written paper and names the session chairs as recommenders; it says nothing
     on post-conference content. PCI ties no preprint to a talk. Both require open code and data; PCI wants a
     versioned deposit with a DOI or SWHID ("Git URLs are not permanent"), its own conflict-of-interest sentence, no
     AI-generated illustrations, a stated research question and 5–10 suggested recommenders;
  2. the talk was on Friday 3 April 2026 in S11 (booklet, p. 144), with four repositories at page-classification
     `v1.0.3-beta`, alto-postprocess `v0.13.0`, nlp-enrich `v0.7.0` and translator `v0.4.0`;
  3. the record, RO-Crate, digital-convert, keyword-extract, the services, the Qwen2.5 scorer, the 12 October
     snapshot and Table 2 came later, and v31 already reported them;
  4. the abstract calls NameTag3 fine-tuning "promising", while nlp-enrich has run no training;
  5. C-TX-192100040 is the correspondence of Josef Choc and Josef Antonín Jíra (1921): DOI
     `10.60585/C-TX-192100040` (resolves to the Digital Archive), CC BY-NC 4.0, access level "badatel";
  6. the Hugging Face card still says `license: mit`.
- **Prepared** (delivered in chat):
  - the #13 digest and plan for 11-05, with Decision D: cut to the talk, or the current state with the talk date;
  - a #13 comment draft.
- **Yours:**
  1. post the comment;
  2. Decision D with Pavel and motyc;
  3. the deposits for the versions cited;
  4. the Hugging Face card.
- Not pushed: files delivered in chat.

## 2026-11-05 (afternoon) — #66: Galaxy wrappers and workflows for the page classifier and the translator

- **Read:** #66's 10 comments; DARIAH's test Galaxy at <https://galaxy.acdh-dev.oeaw.ac.at/galaxy/> through its
  public API: Galaxy 26.1.1; its ATRIUM section (DARIAH's own tools, no ATRIUM-UFAL tool yet); IUC Tesseract
  5.5.3+galaxy0 (ALTO as `xml`); `__FILTER_FROM_FILE__`; datatypes (`xml`, `pdf`, `png`, `jpg`, `tiff`, `csv`,
  `json`; no `conllu`); Mark's six published workflows (format 0.1).
- **K4TEL (11-05):** has an account there and can push to `DARIAH-ERIC/atrium-galaxy-tools`. This round: the page
  classifier and the translator; sources in the hub's `galaxy/`; the page-classification wrapper rebuilt from
  `v1.12.3-beta` (the 10-28 zip answers 403 here).
- **Built:**
  1. `galaxy/tools/atrium_page_classification/` (`1.12.3-beta+galaxy0`): page images or a PDF; one model or the
     ensemble; weights downloaded in the job or staged; outputs Top-N, all scores, votes, paradata, record(s), and the
     element identifiers of the pages to route (for `__FILTER_FROM_FILE__`). Three tests, with the `CATEGORY` header.
  2. `galaxy/data_managers/data_manager_atrium_page_models/`: stages the models into the `atrium_page_models` table.
  3. `galaxy/tools/atrium_translator/` (`1.7.6-beta+galaxy0`): one ALTO page or metadata record per job, LINDAT
     only, an empty `--config` with every setting on the command line. Three tests (cs→en record, ALTO append,
     the refused pair de→pl).
  4. `galaxy/workflows/`: page images; PDFs; XML records; and *classify → keep the text pages → Tesseract (ces,
     ALTO) → translate*. Each with a planemo `-tests.yml`; README, CHANGELOG, `.dockstore.yml`.
  5. `tests/test_galaxy_wrappers.py` (19 tests); the Galaxy sheets of `docs_site/workflows/page-classification.md`
     and `translator.md`; a row in `README.md`.
  6. atrium-translator `v1.7.6-beta` (prepared): `entrypoint.py`, so Galaxy's `/bin/sh tool_script.sh` runs.
- **Checked:** `planemo lint` (both tools, the data manager), `planemo workflow_lint --iwc` (the ToolShed lookup of
  Tesseract's latest version is unreachable from here); the hub's tests; the translator's suite (1235 passed). The
  rendered job scripts ran as Galaxy starts them (`docker run --user 1234 -w <job>/working IMAGE /bin/sh
  tool_script.sh`) against the real `entrypoint.py` files and stand-in programs: 9 classifier scenarios and the data
  manager, 4 translator scenarios, all passing. On the host, the same translator scripts ran the real `main.py`
  against the repository's stub LINDAT, and the routing script ran the real `utils.doc_id_and_page`.
  **Not run here:** `planemo test` and the real images (ghcr.io blobs, the Hub's weight CDN and LINDAT answer 403).
- **Yours:**
  1. push the translator's `test` and tag `v1.7.6-beta`;
  2. copy `galaxy/` into `DARIAH-ERIC/atrium-galaxy-tools`;
  3. `planemo test` there; import the workflows on the instance;
  4. ask Mark to run the data manager and mount its path.
- Not pushed: files delivered as per-repo zips.

## 2026-11-06 — #66: one shared entry point for every batch image; the translator's tag release

- **Read:** the 11-05 pushes (hub `28a22eb`, translator `cb68c39`, the callers re-pinned); Release Bundle 42103826703
  (translator, tag `v1.7.6-beta` at `5b25f83`: failed at the version gate) and Hub Self-Check 42103441461 (`28a22eb`:
  `test_galaxy_wrappers.py` read the translator before it was pushed); the earlier "no run" tags (`v1.7.4-beta`,
  digital-convert `v1.4.3-beta`, keyword-extract `v1.6.3.-beta`): every repo filters `tags: ['v*']` and the pinned hub
  commit was pushed first, so the cause stays unrecorded.
- **K4TEL (11-06):** a hub-shared module for the four tools and the translator; release the translator as `v1.7.7-beta`.
- **Prepared:**
  1. `docs/templates/shared/container_entrypoint.py` (+ `test_container_entrypoint_shared.py`, `--selftest`): the
     Dockerfile names the program by its absolute path; a first argument naming `sh`, `bash`, `dash`, `python` or
     `python3` runs as given; everything else goes to the program. MANIFEST (26 files), the ruff template, the
     template Dockerfile, `shared_components.md`. Vendored into all six by `revendor_shared.sh` (pins STALE, as
     expected until the sweep).
  2. ocr-postprocess `1.15.4-beta`, nlp-enrich `1.3.4-beta`, keyword-extract `1.6.5-beta`, digital-convert `1.4.5-beta`,
     translator `1.7.7-beta` (its own `entrypoint.py` removed): ENTRYPOINT, `tests/test_batch_entrypoint.py`,
     versions, `docs/usage.md`, CONTRIBUTING (a Tagging paragraph in all six), DEVLOG.
  3. `scripts/tag_release.py` + `tests/test_tag_release.py`; `release_trust.md` § Tagging a release; `ci_policy.md`.
  4. Galaxy sheets for the four; `galaxy/README.md` § Ready to wrap and the push order; translator wrapper and
     workflows on `1.7.7-beta`.
- **Yours:** push the hub, move `v1`; per tool, `python3 ../atrium-project/scripts/pin_hub_reusables.py --sha <v1>`
  committed with the zip's files, push `test`, `python3 ../atrium-project/scripts/tag_release.py <tag>`; then the
  #66 comment.
- Not pushed: files delivered as per-repo zips.

## 2026-11-06 (afternoon) — #66: three releases out; the translator's v1.7.7-beta tagged before its fix

- **Released (11-06):** nlp-enrich `v1.3.4-beta` (10:12Z), digital-convert `v1.4.5-beta` (10:15Z), keyword-extract
  `v1.6.5-beta` (10:33Z). ocr-postprocess `v1.15.4-beta`: tagged later the same day (the dry run on `6635a97` passed).
- **Translator:** `v1.7.7-beta` (10:08Z) is on `ec694d3`, where Docker Build & Push 42200410246 had failed at 10:05 on
  the leftover `tests/test_container_entrypoint.py`; Release Bundle 42200410454 stopped in `image / test`. The fix
  `5097da9` is green. `v1.7.8-beta` prepared on it.
- **Hub:**
  - `scripts/tag_release.py` refuses a commit whose push runs failed or are still going (`gh run list --commit`;
    `--no-ci-check`), and says a local-only tag is unused (`git tag -d`); 21 tests.
  - The Galaxy wrapper and the workflows (0.1.2) pin translator `1.7.8-beta`; `release_trust.md` updated.
- **Yours:** push the translator `test`; when its runs are green, `tag_release.py v1.7.8-beta`; push the hub.

## 2026-11-06 (evening) — triage of every open issue; docs aligned with the 11-06 state

- **Read:** all 24 open issues and PR page-classification#65 (live, with comments), the seven repositories at
  `test`, rulesets and branches (`gh api`), and the SSH Open Marketplace records (API).
- **Done since the afternoon entry:** the translator's `test` pushed, `v1.7.8-beta` released (11:06Z), the hub
  pushed (`6812903`) and the #66 comment posted (11:18Z). `main` and `v1` are still `da7a066`, so the published
  pages and `tree/main/galaxy` show the translator wrapper at `1.7.7-beta`.
- **Prepared (hub):** `release_trust.md` (no hub ruleset and no branch ruleset anywhere; a State on 2026-11-06;
  the third way a tag missed), `ci_policy.md` (only `needs:` blocks until #40), `docker_gha.md` (commit pins),
  the Tagging section of the CONTRIBUTING template, `galaxy/README.md`, the licence wording in the docs site (#6),
  `status.md` (#78), the LINDAT records linked.
- **Prepared (tools):** `python-multipart>=0.0.33` in the four services still at 0.0.32; `release.yml` headers
  (branch dispatch = dry run, tag dispatch = release, `tag_release.py`); CONTRIBUTING names each repo's release
  workflow; stale references in digital-convert, nlp-enrich and ocr-postprocess docs.
- **Yours:** merge `test` into `main` and move `v1` (force-push, not delete-and-recreate); re-run Cross-Repo
  Fast-Lane 42199323734; `@dependabot rebase` on page-classification#65; the comments drafted for the open
  issues; the SSHOMP corrections; the stale branches and malformed tags (admin).
- Not pushed: files delivered as per-repo zips.

## 2026-11-06 (late evening) — #83: the decision-model umbrella opened; the first code of its four children

- **Read:**
  - the five pushes of 16:49–16:55 (hub `f9ea18b`: `83.plan.md`, `83.digest.md`), all CI green;
  - #83 and its four sub-issues (page-classification#58, ocr-postprocess#10, digital-convert#8, keyword-extract#3),
    with their bodies and metadata;
  - the Clef model card and its `joint_schema_model.py` (the `/v1/systemone` wire format).
- **Found:**
  - the renamed plan and digest pairs still said "to be opened" and linked `decision_models.*`, which now 404s;
  - the children's bodies say `ufal/atrium-project#NN`;
  - all four bodies repeat the draft title as a first heading;
  - #58 and digital-convert#8 share one title (kept);
  - no assignees.
- **Prepared (hub):** `83.plan.md` (numbers, links, a "Prepared 11-06" section with what each child's code was
  checked against), `83.digest.md`, and the export `issues/2026-11-06.83.issue.open.md`.
- **Prepared (tools, not pushed):**
  - page-classification: `decision_client.py` and `decide_pages.py`;
  - ocr-postprocess: `tools/decide_lines.py`;
  - digital-convert: `tools/build_document_types.py` with `decisions/document_type.v0.json`;
  - keyword-extract: `dm_run.py --dump-tree`.

  The tests run here: 72, 31, 7 and 10 new ones.
- **Not run here:** the probe of the internal endpoint, which is not reachable from this container.
- **Delivered in chat:**
  - the four fixed bodies;
  - comment drafts for @DanaKriv (#10, #8), @david-spacil (#3, #58) and motyc (#83).
- **Yours:**
  - paste the bodies and post the comments;
  - push the five repositories;
  - a page-classification release before the three consumers pin the client;
  - the probe.
- Not pushed: files delivered as per-repo zips.

## 2026-11-07 — #66: the Galaxy hand-off completed for all six tools

- **Read:**
  - #66's 11 comments; K4TEL's last (11-06 11:18) asks Mark who uploads. K4TEL (11-07): Mark uploads, so the
    folder must be complete.
  - Every repository's commits since 11-04. The decision-model commits after the 11-06 releases (#83's children)
    touch no batch program, Dockerfile or entry point.
  - page-classification `v1.13.0-beta` (11-06 20:24Z): its batch program, flags and outputs are byte-identical to
    `1.12.3-beta`, and it is still on `entrypoint.py`. The wrapper keeps `1.12.3-beta`, the release Mark tested.
  - DARIAH-ERIC/atrium-galaxy-tools: `main` is `fbfd3b7` (10-08), with nothing of ours in it. The toolbox is
    `tools/atrium_tools.xml`; the instance runs on Kubernetes with TPV and a shared `atrium-runtime` image. Its
    `workflows/README.md` would have been overwritten by ours.
  - The instance's datatypes (live API): `markdown`, `tei`, `docx` and `xlsx` are there; `conllu` is not.
- **K4TEL (11-07):** wrap ocr-postprocess's GPU classifier as a tool of its own; offer KeyBERT, with a data manager.
- **Prepared (hub `galaxy/`):**
  1. `tools/atrium_ocr_postprocess/` (`1.15.4-beta+galaxy0`, `macros.xml`):
     - `atrium_ocr_postprocess` (CPU: split, statistics, extract; text lines, alto-tools, OCR JSON; the line table);
     - `atrium_ocr_line_quality` (GPU: plus classify and aggregate; Qwen2.5-0.5B downloaded or staged;
       `cuda_device_count_min`).
     - The job runs the pipeline from a folder of links to `/app` with its own `paradata/`, and from a copy of
       `setup/config.txt` with the job's paths, because the stages are started by bare name and write `paradata/`
       relative to the working directory.
  2. `tools/atrium_nlp_enrich/` (`1.3.4-beta+galaxy0`):
     - a line table (+ ALTO) → CoNLL-U, tokens, entities, TEITOK, record;
     - the config is written as the image's service writes it (`_derive_config`);
     - a document without entities gets an empty summary dataset.
  3. `tools/atrium_keyword_extract/` (`1.6.5-beta+galaxy0`):
     - YAKE (default), KeyBERT (downloaded or staged) and lemma frequency, many documents per job;
     - the job fails when no document was processed, because the tool exits 0.
  4. `tools/atrium_digital_convert/` (`1.4.5-beta+galaxy0`, the `-digital` image): PDF, DOCX, XLSX → record, Markdown.
     `--classify-pages` is dropped, since it does nothing without `--describe`.
  5. `data_managers/data_manager_atrium_hf_models/`: `atrium_hf_models` with MiniLM (`e8f8c21`) and Qwen2.5-0.5B
     (`060db64`), pinned. Each data manager now also ships `tool_data_table_conf.xml`, as DARIAH's spaCy one does.
  6. `workflows/` moved to `workflows/atrium_ufal/`; added `ATRIUM_ocr_nlp_keywords` and
     `ATRIUM_born_digital_keywords`; release `0.2.0`.
  7. `README.md` rewritten as the upload steps for Mark: the folders, the toolbox lines, the data-manager
     registration, the destinations (container over the TPV default, LINDAT and Hub egress, the data path, a GPU for
     line quality only), staging, import.
- **Prepared (hub, other):**
  - `tests/test_galaxy_wrappers.py`: the repository and image names are separate (for `-digital`); macro imports are
    read; checks per data manager; the toolbox list; the workflow CHANGELOG and Dockstore;
  - the four Galaxy sheets in `docs_site/workflows/`; `external-tools.md`; #66's digest and plan.
- **Prepared (DARIAH-ERIC/atrium-galaxy-tools):** the same folders, and `tools/atrium_tools.xml` with the seven
  tools added, as the archive for Mark.
- **Checked:**
  - `planemo lint` (7 tools, 2 data managers) and `planemo workflow_lint --iwc` pass; the only error left is the
    ToolShed lookup, which is unreachable from here;
  - workflow tool states against the wrappers' inputs (10 steps);
  - the hub's suite: 634 passed;
  - each test of the four new tools run as Galaxy runs it. The command and config files are rendered from the
    wrapper (Cheetah), the lines joined, and `/bin/sh tool_script.sh` run as uid 1234 in a job directory against
    the tools' code at a read-only `/app`, with Galaxy's assertion code. Results: digital-convert 5/5,
    ocr-postprocess 5/5, nlp-enrich 3/3 (a stand-in LINDAT), keyword-extract 3/3 (without pandas, as in the image);
  - the chain *line table → NLP → keywords*: one record carrying all three stages' blocks;
  - the data manager's entry logic, with its config files only.
- **Not run here:** the images (ghcr.io blobs), the Hub's weight CDN, KeyBERT, the GPU tool's classify stage (no
  CUDA). Their first run is Mark's `planemo test`.
- **Found, for the tools' next releases:**
  - ocr-postprocess: stages started by bare name, `paradata/` relative to the working directory, `text_split.py`
    skipping symlinks;
  - keyword-extract: exit 0 when no document was processed;
  - page-classification: the batch image still on `entrypoint.py`.
- **Yours:** push the hub; attach the DARIAH archive to #66 with the comment drafted in chat.
- Not pushed: files delivered as per-repo zips.

## 2026-11-08 — #83: the children's questions redefined; two shared-component rows

* **Asked (K4TEL, in session):**
  * page-classification, image only: which processors a page goes to (HTR, table/form extraction, graphics
    extraction, each separately), its defects, and a damage score;
  * ocr-postprocess, text only: the text's quality from the rules' degradation options, with a score;
  * digital-convert and keyword-extract: the document type from the archive system's list, still under question.
* **Decided in session:**
  * 4 processor tags (OCR, HTR, tables, graphics); a stamp goes with tables;
  * yes/no defects, plus paper, content and overall damage scores;
  * on ocr-postprocess, both the quality questions on every line and the category on S1–S5;
  * one shared type list.
* **Written here (not pushed):** `docs/shared_components.md`, rows for `decision_client.py` and
  `decisions/document_type.v1.json`; `plans/83.plan.md` and `digests/83.digest.md`.
* **In the four tools (not pushed):** page-classification B3 v2, B4, triage and `degrade_pages.py` (`v1.14.0-beta`);
  ocr-postprocess `--decide`; digital-convert's list v1; keyword-extract `--doc-type`. Each tool's suite passed.
* **Yours:** unpack the per-repo archives and push; tag page-classification `v1.14.0-beta`; the comments for #83 and
  the four children, delivered in chat.

## 2026-11-08 (round 2) — #83: CI on the pushed round; the inputs settled; two releases prepared

* **Read:** the `test` heads after K4TEL's pushes:
  * page-classification `db01c12` (tag `v1.14.0-beta`);
  * ocr-postprocess `1aa48f2`;
  * digital-convert `2bb3f3c`;
  * keyword-extract `810e7b7`;
  * the hub `fa420a3`.
* **CI:**
  * **API Meta-Contract (four tools) and page-classification's release:** red on one GitHub outage. Every
    `github.com/…/releases/download/…` answered 504, reproduced from here, while the API's asset endpoint answered
    200. The release could not install Trivy; the contract job could not fetch the baseline `openapi.json`. The
    decision (K4TEL): re-run after recovery, no tooling change.
  * **keyword-extract's Paradata Drift:** one pin file nested two owners, and `tools/ci/vendored_pins.py` reads one
    flat `ADOPTED` per file. It is now split, with the owners in `vendored-from`.
  * **ocr-postprocess's pre-commit and the hub's Self-Check:** fixed by K4TEL (`1aa48f2`, `fa420a3`).
* **Decided:** keyword-extract asks a text-only view (the written types); digital-convert reads the page image by
  default and gets an offline CLI; digital-convert `v1.4.6-beta` is prepared for keyword-extract's pin.
* **Written here (not pushed):**
  * `docs/shared_components.md`: the client row (three consumers, three CLIs); the list row (`v<N>`, the text view,
    the doctype pin file);
  * `plans/83.plan.md` and `digests/83.digest.md`.
* **In the tools (not pushed):**
  * digital-convert: the list v2, `tools/decide_documents.py`, the client pin, `v1.4.6-beta`;
  * keyword-extract: the two pin files and the text view;
  * ocr-postprocess: `vendored-from`;
  * page-classification: `v1.14.1-beta`.

  Each tool's suite passed. The drift job's steps passed locally in the three consumers, with no skips.
* **Yours:**
  1. push digital-convert first, then the others;
  2. re-run the red API Meta-Contract runs once GitHub's release downloads work;
  3. tag digital-convert `v1.4.6-beta` and page-classification `v1.14.1-beta`;
  4. then keyword-extract re-vendors the list v2.

## 2026-11-08 (round 3) — #83: CI independent of GitHub's release downloads; the pre-pilot review

* **Read:** CI on the round-2 heads. Every red run is the same outage: from about 09:10 UTC every
  `github.com/<owner>/<repo>/releases/download/…` URL answered 504.
  * API Meta-Contract in page-classification, ocr-postprocess, digital-convert and keyword-extract: the previous
    release's `openapi.json`.
  * ocr-postprocess CodeQL: the CodeQL bundle 2.27.4.
  * Trivy's binary install: the page-classification `v1.14.0-beta` and `v1.14.1-beta` releases, digital-convert
    `v1.4.6-beta`, and keyword-extract's Docker run on `test`. The three tags have no release.

  The API's asset endpoint and ghcr.io answered throughout. From here, the download routes answered again at 10:44.
* **Changed in the hub (not pushed):**
  * `atrium_openapi.py` fetches the baseline through the API asset endpoint first, with the token unredirected, and
    the download URL second. Each URL is retried twice after a 5xx or a network error. New tests and a self-test case.
    Live: both repositories' baselines fetched, and their digests match the releases' `.sha256` assets.
  * `docker-tool.reusable.yml` and `security.reusable.yml` install Trivy from its digest-pinned ghcr.io image. All six
    trivy-action steps skip the action's installer. `tests/test_trivy_db_retry.py` holds the shape.
  * CodeQL is unchanged, on purpose. codeql-action v4 ignores `tools: toolcache` outside GitHub's default setup, and
    CodeQL gates nothing, so a re-run is the remedy. Recorded in `docs/decisions/docker-tool-reusable.md`
    (`#release-download-outage`).
  * The pre-commit pins (the hub and its template) moved to the tools' versions: pre-commit-hooks v6.0.0 and ruff
    v0.15.18 (`ruff-check`).
  * Stale comments and page counts fixed (`ruff.toml`, `mkdocs.yml`, `PAGES_SETUP.md`), and two headings.
  * The Pages site's Trivy/CodeQL note updated.
* **The review (all six tools):**
  * The four new decision CLIs are offline only, by design, so there is no API path to diverge from.
  * Fixed:
    * an inverted or out-of-range `--accept-at`/`--review-below` failed mid-run, after a paid answer;
    * page-classification's `--topn` gave a traceback instead of exit 2;
    * digital-convert's paradata recorded an unclamped `--doc-pages`;
    * ocr-postprocess's `decide_lines --config` ignored `LANGID_CONFIG`;
    * keyword-extract's type-list pin claimed a release that never carried it. It now adopts the list v2 from
      `427b690`, with an unchanged text view.
  * The decision CLIs are now documented, with docstrings. Three usage tables were corrected (ocr-postprocess,
    translator, nlp-enrich).
* **Releases prepared:** page-classification `v1.14.2-beta`, digital-convert `v1.4.7-beta`. The tags are never moved.
* **Yours:**
  1. push the hub and move `v1`;
  2. unpack the six tool archives;
  3. from the hub, run `pin_hub_reusables.py --sha …`, then `revendor_shared.sh`, then `--check`;
  4. one commit per tool, then push;
  5. once green, `tag_release.py v1.14.2-beta` (page-classification) and `v1.4.7-beta` (digital-convert).

## 2026-11-09 — #78: LINDAT's terms on outputs; nlp-enrich#7 and keyword-extract#2

* **#78 (asked, K4TEL):** the output licence of Translation, UDPipe and NameTag; if only non-commercial, motyc
  might skip the letter. **Found:** LINDAT's Terms of Use forbid publishing or deriving from anything obtained from
  the services, unless a specific contract overrides that; Translation points to them, and UDPipe and NameTag are
  "freely available for testing" under the models' CC BY-NC-SA, with ÚFAL free to reuse the data sent. So the
  letter stays. `digests/78.digest.md`; a comment for motyc drafted, not posted.
* **nlp-enrich#7:** a comment drafted: keyword-extract's controlled keywords cover what the domain NameTag model was
  for. Detail in nlp-enrich's dev log.
* **keyword-extract#2:** David Spáčil's review (PR #4) adopted locally, with the four pinned tests moved. Detail in
  keyword-extract's dev log.
* Not pushed.

## 2026-11-09 — #83: form and content, by what each tool can see

* **Asked (K4TEL):** AMČR-TEATER terms split into those about a document's form and those about its content, never
  mixed. digital-convert gets images and may not get text; keyword-extract gets text only, so it works on content
  only; ocr-postprocess gets text only; page-classification images only. The digests, plans and question sets are to
  suit a historical documentary archive.
* **Found:**
  * AMČR's form lists (`dokument_typ` and the other `dokument_*`, `jazyk`) are already out of the keyword
    vocabulary; no TEATER facet is about form, but 22 TEATER terms in content facets name a kind of record and
    reached keyword-extract's decision tree;
  * digital-convert could send the text layer (`--with-text`); keyword-extract asked `dokument_typ` from OCR text;
    page-classification's Track 2 plan had a linked-text block and non-visual facets; two of ocr-postprocess's
    factors asked about the page.
* **Decided in session:** withhold the form-like terms from the decision tree; Track 2 keeps form and visibly
  depicted objects (Artefact, Material, Feature); the written genres are asked of a document from its first page
  images, a page gets its medium and picture type.
* **Written here (not pushed):**
  * `plans/83.plan.md`: the section "Form and content" (the table by tool, the form terms, the genres, the depicted
    objects, cross-checks never inputs, gold by the split); the children's rows; the client row; questions 3 and 4;
    out of scope and refresh conditions;
  * `digests/83.digest.md`;
  * `docs/shared_components.md`: the list's row removed (no consumer until Track 2 vendors it); the client's role
    names the three CLIs.
* **In the tools (not pushed):** digital-convert's list v3 and image-only CLI; keyword-extract without `--doc-type`
  and with `FORM_TERMS`; ocr-postprocess's quality set v2; page-classification's Track 2 plan. Each tool's suite
  passed: digital-convert 1,034, keyword-extract 1,062, ocr-postprocess 2,396.
* **Not posted:** the 11-08 comment on #83 still says keyword-extract asks the document type from text; a short
  correction can be drafted on request.
* Committed locally, not pushed; files delivered as per-repo archives.

## 2026-11-10 — The tools aligned with flexiconv v0.3.12 (ufal/flexiconv#1; #6)

* **Asked (K4TEL):** align the tools with the flexiconv maintainer's 11-09 answer on ufal/flexiconv#1.
* **Upstream, checked:** v0.3.12 (`5cfc483`) declares MIT in its package metadata and has a CITATION.cff;
  `load_teitok` reads `<dtok>`; v0.3.12 writes the same TEITOK as v0.3.11 on nine inputs. Relative boxes
  (`pct:x,y,w,h`) and the ALTO page size are on flexiconv's `main` (`ffee214`), not in a release.
* **In the tools (not pushed):**
  * **nlp-enrich:** the v0.3.12 pin; the GPL notes gone; the round-trip test reads the words of a multi-word token
    and checks flexiconv's CoNLL-U export; the projection gives each page's lists an id its `<pb>` points to
    (`teater`, `kwcs`, `kwen`, `kwstat`), with the XSD, the validator and a TEITOK settings example; the readers
    and the core gate accept `pct:` boxes, and the writer keeps pixels.
  * **digital-convert:** the pin re-vendored; `ADOPTED["commit"]` waits for the nlp-enrich commit.
  * **keyword-extract:** one line in `docs/how-it-works.md`.
* **Here:** `docs_site/external-tools.md` (v0.3.12); `docs/document_schema.md` (the page-list pointers, and the
  keyword owners since #73); #6's plan and digest (the flexiconv item has nothing left).
* **Not posted:** a reply on ufal/flexiconv#1, drafted in chat.
* Files delivered as per-repo archives.

## 2026-11-11 — The output contract of the meeting; doc-schema-v2 planned; #13's corrections

* **Asked (K4TEL):** align the digests and plans of all seven repositories with ARÚP's output contract, read at the
  meeting of 11 November (the .docx with David Novák's comments), and design the strategy; then suggest minimal
  edits for the CAA paper from the Overleaf zip of the day. Her points:
  * digital-convert reads any input (PDF, DOCX, images, CSV), records text and visual cues (JSON or Markdown,
    interchangeable), and calls no other tool;
  * page classification runs with the external ATR, which includes HTR for readable text; identifiers, technical
    notes and signatures come out as gibberish; ATR boxes are blocks, not words;
  * ocr-postprocess follows ATR and must read its JSON blocks in reading order; then nlp-enrich and keyword-extract;
    the translator stays outside, on the metadata;
  * SHA-512; the document's licence only in the RO-Crate, component terms in each step's paradata;
    digital-convert's quality verdicts aligned or renamed; one line representation across the tools;
  * the pilot is a phase, not the destination.
* **Decided in session:** plans only this round; the consolidated schema issue is not opened yet (placeholder
  `doc-schema-v2`); page classification runs on every PDF and image, bundled with the ATR call; digital-convert's
  verdicts become a separate marker set (`decode`), `categ` stays ocr-postprocess's.
* **Found:**
  * the record's `lines[]` has four writers, two numberings (0 and 1), two `categ` vocabularies and two
    `quality_score` meanings; only digital-convert writes boxes; nlp-enrich's line fields are never written;
  * every service identifies files by `ni:///sha-256` (`atrium_rocrate.file_entity`); results name unstored files;
  * no repository reads docproc; digital-convert reads no images or CSV and its `/describe` calls two services;
  * the translator service loads the AMČR field list at startup only;
  * 29 active scheduled workflows across the seven repositories (the two GPU lanes' schedules are commented out);
  * the manuscript of 11-11 already carries C1–C3, C5, C6, C8, C9; the stamps (C4, l.330 and Figure 2), "fixed"
    (C7) and the "no licence is asserted" sentence remain.
* **Written here (not pushed):**
  * **`digests/project_state_1111.md`** (new): the meeting, the order of the steps and variants A–E, the ATR
    answers, the three licence layers, the paradata per step, the issue map;
  * **`plans/doc-schema-v2.plan.md`, `digests/doc-schema-v2.digest.md`** (new): the consolidated issue — the v2
    record and its common line shape, paradata v3, tasks per repository, the proof gate, questions Q1–Q7, the issue
    body draft;
  * **`plans/13.corrections.md`** (new), `13.*`: C1–C9 against the source, items 1–10 with starting wordings,
    Figures 1 and 2 as draw.io lists;
  * **`6.*`** (D2, three layers), **`77.*`** (the pilot phase), **`78.*`** (postponed), **`83.*`** (parked),
    **`66.*`** (parked beyond 09-30), **`72.*`** (can close), **`67.*`**, **`81.*`** (the cron inventory and
    proposal), **`40.*`** (squash, no direct pushes, `doc-schema-v*` tags), **`79.*`** (requests via David Novák;
    the pages describing the old order), **`22.*`** (`forms` removed).
* **In the tools (not pushed):** each has `plans/doc-schema-v2.plan.md` (its slice) and a DEVLOG entry; the parked
  children (digital-convert#8, ocr-postprocess#10, keyword-extract#3, page-classification#58) and the issues with
  superseded statements (digital-convert#5, ocr-postprocess#4, keyword-extract#2) are refreshed.
* **Not posted:** the doc-schema-v2 issue body (in its plan); #72's closing line (in its plan). The questions wait
  for the next meeting.
* Plans only; no code changed. Files delivered as full files.

## 2026-11-12 — The output contract of 12 November; #84 opened; David's comments on #13, #16, #78

* **Asked (K4TEL):** align the logs with ARÚP's output contract of 12 November (the .docx of that day, replacing the
  meeting document of 10 November) and with David Novák's comments of 11-12 (atrium-project#84 opened, #13, #16,
  #78); `test` fetched first (all seven working branches = `test`).
  Anchor: contract digest · [hub plan of #84](https://github.com/ufal/atrium-project/blob/test/agent_dev_logs/plans/84.plan.md).
* **Decided in session:** the tool slices are named `plans/84.plan.md`; the translator keeps `amcr-fields.txt` as a
  documented example that nothing loads (no default list, D34); the hub's #84 plan carries a reply draft agreeing on
  points 1 and 2.
* **The contract of 12 November** (D1–D36; it replaces the 10 November document): digital-convert first, the whole
  document through the ATR when any page needs it, page-classification on those pages (H3, H4, H12); docproc the
  layout contract of both producers, one stored per document (D20, D22); ocr-postprocess builds every record from
  docproc and merges two outputs (H6, D21); no ALTO (D24); no run data in the record at all (D1); layout in docproc
  (D26); line quality rules 1–8 (D18); PCSS ALTO converted once (D31); the translator's list per request (D34);
  LINDAT outputs not published until #78 (D35).
* **On GitHub, 11-12 (motyc):** #84 opened from K4TEL's #67 draft, docproc schema in comment 1, Kate's answer on
  points 1–2 due 16 November; #13 R1–R16 (supersedes C1–C9; [GATED]/Fallback); #16 A answered (not approved in
  keyword-extract and digital-convert; Figure 3 approved; Galaxy images only from the published dataset); #78
  deferred (all of nlp-enrich and the translator; ARÚP prefers an agreement keeping the original's licence).
* **Found:**
  * the 11-11 round missed #13's comments 56–60 (Zenodo and draw.io, 11-09; the AI-illustration rule; C1–C9 and
    Kate's entry) and misread #67's closing (it closes with #77, motyc 11-10);
  * the Galaxy page-classification test images are copies of page-classification's `small_data_samples/` with no
    recorded source; digital-convert's test PDFs are synthetic;
  * the shared `atrium_service.py` carries the `ocr_text_layer` error code (185-246), which goes with H12.
* **Written here (not pushed):**
  * **`digests/project_state_1211.md`** (new): the contract of 12 November — the changes since 11-11, the route and
    H1–H15, docproc, the record, paradata, rules 1–8, licences, PCSS, D1–D36, the open items, the issue map;
  * **`plans/84.plan.md`, `digests/84.digest.md`** (were `doc-schema-v2.*`, rewritten): the changes, the v2 record,
    what ÚFAL relies on in docproc, paradata v3, hub tasks, the proof gate, Q1–Q7 answered or open, Q8–Q10, the
    docproc schema's facts, the reply draft for 16 November;
  * **#13** (`13.plan.md`, `13.digest.md`, `13.corrections.md`: R1–R16 mapped to what is entered), **#16** (actions
    1–7), **#78** (deferred; D35), **#24** (the three-format rule revised), **#6** (D35, D36), **#67** (the draft
    moved; closes with #77), **#79** (the new order), **#66** (the test-data condition), **#77** (the route, D13,
    D35), **#22** (layout in docproc).
* **Unchanged:** #83 and its children (parked), #81, #40, #72, #4, #10, #15, #17, #18, #56.
* **`issues/` exports to regenerate:** #84 (new), #13 (61 comments), #16 (12), #78 (8).
* **Not posted:** the reply on #84 (draft in its plan, for K4TEL); nothing else; questions batched for the meeting.
* Plans only; no code changed. Files delivered as full files.

## 2026-11-12 — #84: the hub side of doc-schema-v2 on a local branch

* **Asked (K4TEL):** the hub side of the schema changes on a new branch for a later PR; the tools adapt one by one,
  re-vendoring locally. No pushes: the files are delivered as one archive with the commands to run.
* **Decided in session:** branch `84-doc-schema-v2`; the agent_dev_logs edits stay out of it; read 1.x and write
  2.0 (migrate on read); #84's field names as written.
* **Done (local worktree, not pushed):** record 2.0 and its schema (content only; one writer of the positional
  blocks; `_migrate_1_to_2()`); paradata 3.0 (no licence, inputs and outputs by distribution name and SHA-512,
  `action_status`, `limits` sampled/split only); `ContentLimitError` (D13); the RO-Crate action and crates without
  licence or `ni:` ids; the E2E gate and the crate check read older records through the migration; the hub and
  shared tests; `docs/document_schema.md`, `paradata_schema.md`, `rocrate_export.md`, and pending notes on the
  docs-site pages. Detail and deviations: [hub plan of #84](https://github.com/ufal/atrium-project/blob/test/agent_dev_logs/plans/84.plan.md), "Status".
* **Checked:** hub tests 724 passed, 42 skipped; shared tests 207 passed, 8 skipped; `atrium_rocrate`,
  `atrium_limits`, `atrium_vocab` selftests; ruff. Not run: the RO-Crate validator (CI only).
* **Not posted; not pushed.** `doc-schema-v1` untouched; `doc-schema-v2` waits for the proof gate (D12).
* **Merged 11-14** as ufal/atrium-project#86 (`2f6c82f`).

## 2026-11-13 — #84: the six tools on record 2.0 and paradata 3.0, on local branches

* **Asked (K4TEL):** adapt the tool repositories on the re-vendored shared modules; deliver every new or edited
  file (the vendored ones excepted) as one archive per repository, with the commands to run.
* **Decided in session:** adapt plus the tasks that need no docproc answer from ARÚP; digital-convert writes docproc
  and ocr-postprocess builds the record from one producer (the mixed merge waits); a cut to a model window becomes
  windows recorded as `split`, a prompt budget `sampled`, every other cut fails (D13); the translator keeps its
  `document_json` input and writes nothing into the record.
* **Done (local branches `84-doc-schema-v2`, not pushed):** the six tools, per their slice plans; a hub addendum
  (`ContentLimitError` → 422, an action with no `result`, `e2e_assert.py` accepting nlp-enrich's entities on a 2.x
  born-digital record). Detail: [hub plan of #84](https://github.com/ufal/atrium-project/blob/test/agent_dev_logs/plans/84.plan.md),
  "Status — tools".
* **Checked:** each tool's full suite, ruff, its regenerated spec; hub tests 933 passed; a local chain (seed →
  digital-convert docproc → `build_record.py` → nlp-enrich → YAKE → `e2e_assert.py --require-current-major`) passed,
  with a stub classifier and LINDAT stood in.
* **New for the meeting (not posted):** Q11 (the original's distribution name), Q12 (the stored record's bytes),
  Q13 (page labels in docproc); Q6 still open.
* **Not posted; not pushed.** `doc-schema-v1` untouched; `doc-schema-v2` waits for the proof gate.
* **Merged 11-14** as ufal/atrium-project#86 (`2f6c82f`).

## 2026-11-13 — round 4: the push checked, the threads since 12 November, digital-convert#9

* **Asked (K4TEL):** fetch every branch head and the latest comments, and plan and make the next edits: the logs
  for the threads since 12 November, and digital-convert#9 points 1–3 in code.
* **Decided in session:** the #84 files keep the name `doc-schema-v2.*` (`84.*` removed, links follow); K4TEL
  regenerates the `issues/` exports; the reply on #84 is read as K4TEL's position (the stored docproc is the ATR's).
* **The push (11-13)** and its gaps, closed in round 4: [plan of #84](https://github.com/ufal/atrium-project/blob/test/agent_dev_logs/plans/84.plan.md),
  "Status — pushed". Each tool's pushed tree, with the fixes, passes its suite.
* **Written here (not pushed):** `plans/doc-schema-v2.plan.md`, `digests/doc-schema-v2.digest.md` (Kate's reply,
  the status sections, Q14–Q15, Q9 narrowed); `digests/78.digest.md`, `plans/78.plan.md` (Pavel's and motyc's
  comments of 11-12); `digests/13.digest.md`, `plans/13.plan.md`, `plans/13.corrections.md` (comment 62: R1–R16
  entered); `digests/project_state_1211.md` (§9a); links to the #84 files in every repository's logs;
  `docs/k8s_deployment.md` and `docs_site/operations.md` without `AMCR_FIELDS_PATH` and `OCR_LAYER_DOCUMENT_SHARE`,
  which the tools dropped (the hub's sibling test failed on them; translator's is already on `test`).
* **Checked:** hub tests 933 passed, 50 skipped, with the tools' round-4 trees as siblings.
* **`issues/` exports to regenerate:** #84 (none yet), #13 (54 of 62 comments), #78 (7 of 10), #16 (11 of 12),
  #6 (32 of 33); in the tools, digital-convert #9 (none yet) and keyword-extract #2 (57 of 59).
* **Not posted; not pushed.**
* **Merged 11-14** as ufal/atrium-project#86 (`2f6c82f`).

## 2026-11-14 — round 5: the seven doc-schema-v2 PRs and their checks

* **Asked (K4TEL):** check the PRs opened across the repositories and fix their problems with the doc schema
  update.
* **Decided in session:** the tools keep their versions until release (the record-major check stays red until
  then); after #86 merges, `v1` moves to the merge commit and the tools are pinned to it.
* **Found:** six causes, A–F ([plan of #84](https://github.com/ufal/atrium-project/blob/test/agent_dev_logs/plans/84.plan.md),
  "Status — PRs"). Also missed until now: motyc's #6 comment of 11-12 08:24 (`#no-licence-asserted` confirmed)
  and K4TEL's of 11-06 (the hub's licence and copyright holder).
* **Fixed here (not pushed):** `docs/templates/shared/atrium_rocrate.py` and its test: a root without an asserted
  licence names `#no-licence-asserted` again (RO-Crate 1.2 rule 13.3); `tests/test_rocrate_check.py`,
  `tools/ci/rocrate_check.py`, `docs/rocrate_export.md`; the branch `84-doc-schema-v2` named in seven docs pages
  is now the hub's `test`. Logs: `plans/doc-schema-v2.plan.md`, `digests/doc-schema-v2.digest.md`,
  `digests/6.digest.md`, `plans/6.plan.md`.
* **Checked:** hub tests 936 passed, 49 skipped, with the round-5 tools as siblings; the four sample crates pass
  roc-validator 0.12.0 at both gates; the pin sweep and `workflow_lint.py --require-sha-pins` on copies of the six
  tools.
* **`issues/` exports to regenerate:** #6 (31 of 33 comments).
* **Not posted; not pushed.**
* **Merged 11-14** as ufal/atrium-project#86 (`2f6c82f`).

## 2026-11-14 (afternoon) — round 6: doc-schema-v2 completed where no answer is pending

* **Asked (K4TEL):** fetch the commits and PR states (GHA problems on the hub), complete the doc-schema-v2 update
  in every repository, and give a markdown description per PR.
* **Decided in session:** v2.0.0-beta as the unreleased version in every tool (a minor bump would fail #32's
  release gate); no schedule on the two E2E lanes; this round covers the E2E lanes, rules 4 and 5, and no object
  sampling.
* **Found:** #86 merged, `v1` moved, the tools re-pinned. The E2E runs on `main` still followed the 1.x route.
  ocr-postprocess#11 again lacked its fixtures, and nlp-enrich its exec bit.
* **Written here (not pushed):**
  * the two E2E workflows, with `tools/e2e/docproc_assert.py`, `tools/e2e/alto_to_docproc.py`,
    `fixtures/e2e/docproc/` and their tests;
  * `lines[].unit` and `quality_summary.lines.block_units` in the shared record, with
    `docs/document_schema.md`;
  * `docs/decisions/e2e-lanes.md`, `docs/ci_policy.md`, `docs_site/ecosystem/architecture.md`,
    `fixtures/e2e/README.md`;
  * logs: `plans/doc-schema-v2.plan.md` (Status — round 6, Q16), `digests/doc-schema-v2.digest.md`.
* **Checked:**
  * hub tests;
  * workflow lint and shellcheck of every `run:` block in the two lanes;
  * both lanes' command sequences on the round-6 tool code, with stand-ins for the models, the classifier and
    LINDAT;
  * the scanned chain's record crate, through roc-validator.
* **Not posted; not pushed.**
* **Merged 11-14** as ufal/atrium-project#87 (`733f464`).

## 2026-11-14 (evening) — #87: Hub Self-Check against the tool PRs

* **Asked (K4TEL):** fix #87's failing check before the squash merge.
* **Found:** one test red, ocr-postprocess's image declaration. Hub Self-Check clones the tools' `test` heads, and the
  declaration is in ocr-postprocess#11, which needs #87 merged for its drift check.
* **Decided in session:** a PR label picks the tools' branch.
* **Written here (not pushed):** `.github/workflows/hub-self-check.yml` (a PR labelled `siblings:<branch>` has each
  tool cloned at that branch where it exists, else `test`; the labels are read at run time, so a re-run sees a new
  one), `docs/ci_policy.md`, the docstring of `tests/test_galaxy_wrappers.py`; `plans/doc-schema-v2.plan.md`.
* **Checked:** workflow lint, shellcheck, the label step on stubbed labels and the clone fallback; the hub tests
  with the six tools at their `doc-schema-v2` heads.
* **Not posted; not pushed.**
* **Merged 11-14** as ufal/atrium-project#87 (`733f464`).

## 2026-11-15 — atrium-digital-convert#9 in the hub: the E2E cases, the docs, Q9 answered

* **Asked (K4TEL):** adapt the other repositories to digital-convert#9 (office documents as native text on rendered
  pages; TXT, CSV, TSV and JSON extracted as they are).
* **Written here (not pushed):**
  * `.github/workflows/e2e-digital-smoke.yml`: four CLI cases:
    * `scan_page.docx` (page 2 alone to the ATR, no record alone);
    * `photo_text.docx` (no ATR, `--expect-layout`);
    * `sample.csv`, `sample.txt` (textual, `origin: digital`).

    A case's work name now carries the extension (`sample-csv`), since the textual fixtures share a stem.
  * `docs/k8s_deployment.md`: LibreOffice renders office documents; `RENDER_TEXT_COVERAGE` and `MAX_LINE_CHARS`.
  * `docs_site/workflows/digital-convert.md`: the inputs and the two workflows, step 1, LibreOffice listed.
  * `plans/doc-schema-v2.plan.md`: the status, Q9 answered, Q17–Q20 for the next meeting.
* **Checked:** the lane's CLI cases replayed without Docker on the local tools (digital-convert `a564646` and
  ocr-postprocess with the new formats), with a stand-in classifier: all eight pass. Also the hub tests.
* **Order:** ocr-postprocess, then digital-convert, then this hub change with `siblings:<branch>`.
* **Not posted; not pushed.**
* **Merged 11-15** as ufal/atrium-project#88 (`b49efcc`).

## 2026-11-15 — #88 round 2: the checks of the multiformat PRs

* **Asked (K4TEL):** read the checks of the `multiformat` PRs and make the next round.
* **Found:**
  * #88's shared-module tests were red. Table B names digital-convert's new limits, while the self-check cloned it
    at `test`; the cure is the label `siblings:multiformat`.
  * ocr-postprocess#12 lacked a fixture, since committed.
  * digital-convert#11's rendering test compared PDF bytes, which differ on the Ubuntu runner.
  * Not caught by any check: round 1 renamed the digital lane's work files to `<stem>-<ext>`, but its service step
    still read `minimal.seed.json`.
* **Written here (not pushed):**
  * `.github/workflows/e2e-digital-smoke.yml`: the seed path in the service step; `reformat()` takes the part's
    media type (`MEDIA`);
  * two service cases:
    * `scan_page.docx`: `rendered_pdf` hashes to its SHA-512, the paradata name it so and not stored, and
      `/build_record` answers 422;
    * `sample.csv`: built, `origin: digital`;
  * `plans/doc-schema-v2.plan.md`: the status and Q17's wording.
* **Checked:**
  * both steps of the lane replayed without Docker, on the round-2 tools: the CLI cases, then the services on
    uvicorn with a stand-in scorer;
  * actionlint and shellcheck;
  * the hub tests.
* **Not posted; not pushed.**
* **Merged 11-15** as ufal/atrium-project#88 (`b49efcc`).

## 2026-11-16 — #84 round 7: the mixed document, one coordinate space, the record joined to its docproc

* **Asked (K4TEL):** check the `test` heads and #84 against ARÚP's contract of 12 November, and close the gaps in
  per-repository archives.
* **Found:** the merge of a mixed document (H6) not built; digital-convert's boxes in pdfplumber's MediaBox frame
  (D28) and its blank PDF pages sent to the ATR (D29); the proposal without the forced echo (ask 5) or `pixelRatio`;
  no mixed E2E case, no record↔docproc check, the stand-ins with `pages[]` entries for empty pages (H5).
* **Written here (not pushed):** `tools/e2e/atr_standin.py`, `fixtures/e2e/mixed/`, `e2e_assert.py --docproc` and
  H3, `docproc_assert.py` H5 and `--expect-forced`, `alto_to_docproc.py` and its regenerated stand-ins, both lanes,
  `docs/document_schema.md`, `docs/decisions/e2e-lanes.md`, `fixtures/e2e/README.md`, two docs_site workflow pages;
  `plans/doc-schema-v2.plan.md` ("Status — round 7").
* **Checked:** hub tests 748 passed, shared 210; actionlint and the hub's workflow lint; the local chain.
* **Tools:** ocr-postprocess, digital-convert, nlp-enrich (their own logs).
* **Merged 11-16** as ufal/atrium-project#89 with the tools' PRs (ocr-postprocess#13, digital-convert#12,
  nlp-enrich#46). The mixed case of `e2e-digital-smoke.yml` (CLI and service) did not land with #89; it is
  restored by the follow-up below.

## 2026-11-16 (later) — #84 round 7b: what landed checked; the mixed E2E case restored

* **Asked (K4TEL):** fetch the `test` heads, confirm the round-7 PRs landed, draft the issue comments.
* **Found:** every delivered file is on `test` byte for byte, or differs only by table padding (four Markdown
  files), except in the hub: the mixed `scan_page.docx` case of `e2e-digital-smoke.yml`, this file's 11-16 entry
  and the plan's status line. CI green on all `test` heads; the E2E lanes not dispatched yet.
* **Written here (not pushed):** `e2e-digital-smoke.yml` (the mixed case, CLI and service, as delivered on 11-16);
  this entry; `plans/doc-schema-v2.plan.md` (status).
* **Checked:** actionlint and the hub's workflow lint; the hub tests with the tools at their `test` heads; the
  restored steps replayed without Docker on the merged tool code.
* **Not posted; not pushed.**
* **On `test` 11-16** as `9e932a3` (direct push, no PR).

## 2026-11-16 (evening) — the meeting's follow-ups; #84 subtask E: the translator's pages and the Galaxy wrapper

* **Asked (K4TEL):** sort the meeting's tasks into issues; then the hub side of translator#61 — the translator's
  pages and the Galaxy wrapper that still passed `/app/amcr-fields.txt`.
* **Opened by K4TEL:** ufal/atrium-ocr-postprocess#14 (the ATR's docproc), ufal/atrium-translator#61 (the field list
  a template). Comments posted on #84, #6, #22. The Docker test-runs issue was skipped.
* **Written here (not pushed):** `plans|digests/doc-schema-v2.*` (round 8, subtasks A–F; E prepared), `6.*`, `22.*`;
  the Galaxy wrapper and workflows (`1.7.8-beta+galaxy1`, workflows `0.3.0`: the XPath list a required input); the
  translator's workflow page, external tools, the acceptance runbook, the glossary.
* **Checked:** the hub's suite, 957 passed, 51 skipped; `mkdocs build --strict`; `tools/docs_check.py` (hub and
  translator); `planemo lint translator.xml` clean; `planemo workflow_lint --iwc` clean but for the ToolShed lookup
  of IUC Tesseract, which this sandbox cannot reach. The planemo tests need Docker and LINDAT: not run.
* **Not posted; not pushed.**
* **Merged 11-16** as ufal/atrium-project#90 (`68e8aad`).

## 2026-11-16 (night) — #84 round 8: the meeting's follow-ups A, B, D and E

* **Asked (K4TEL):** implement the follow-ups of comment 3's update that the meeting decided and that need no
  outside answer, after fetching the `test` heads; per-repository archives.
* **Fetched:** the hub at `68e8aad` (#90: the translator's pages and the Galaxy wrapper); the six tools unchanged.
* **Decided in session:** paradata per distribution (C) deferred to the next meeting with Q23; the chain pages keep
  #90's deferral to the route's redraw.
* **Written here (not pushed):** the record schema's `$defs/line_key` and `line_key_problems()`; `atrium_vocab`'s
  `decode-verdict` scheme; `tests/test_document_line_key.py`; `document_schema.md`, `skos_strategy.md`,
  `k8s_deployment.md`, `document-contract.md` (rewritten for 2.0), `skos.md`, five workflow and ecosystem pages,
  `all-repos-smoke.yml` (a comment); re-vendored into the six tools.
* **Checked:** hub 760 passed, shared 210; `mkdocs build --strict`; the docs and workflow lints; every tool's suite
  and spec; the local chain. Details: `plans/84.plan.md`, "Status — round 8 (implemented)".
* **Tools:** all six (their own logs).
* **Not posted; not pushed.**
* **Merged 11-16** as ufal/atrium-project#91 (`02cbd01`).

## 2026-11-16 (night, later) — #84 round 8b: the checks of the seven `doc-schema-v2-fix` PRs

* **Asked (K4TEL):** read the PRs opened from `doc-schema-v2-fix` (#91 here; digital-convert#13, ocr-postprocess#15,
  page-classification#74, nlp-enrich#47, keyword-extract#6, translator#63) and fix what fails.
* **Found:** pre-commit's end-of-file check on `agent_dev_logs/DEVLOG.md` (#91, ocr-postprocess#15,
  page-classification#74: round 8's entries ended with a blank line); digital-convert#13's CLI–`/describe` parity
  test comparing `reader.rendering.sha512`, which differs between two LibreOffice runs on the runner; the six tools'
  canonical drift check, red until #91 merges and the pins move. No review comments.
* **Written here (not pushed):** the DEVLOG endings in six repositories; digital-convert's parity test compares the
  reader without the per-run digest; these logs.
* **Next:** after #91 is squash-merged and `v1` moved, the six tools' pins (`scripts/pin_hub_reusables.py --sha`).
* **Not posted; not pushed.**
* **Merged 11-16** as ufal/atrium-project#91 (`02cbd01`).

## 2026-11-16 (late) — #84 round 9: what landed on `test`

* **Asked (K4TEL):** confirm that doc-schema-v2 landed in all seven repositories and its gaps are closed; the next
  #84 comment.
* **Found:** #91 and the six tools' PRs squash-merged, `v1` at `02cbd01`, every tool pinned there, no PR open;
  rounds 8 and 8b on `test` as delivered. Every `test` push check green except keyword-extract's live controlled
  lane: its opt-in test still sent a 1.0 record. The hub's E2E ran on #91's push, before nlp-enrich, translator and
  keyword-extract had published their merged `test` images.
* **Written here (not pushed):** keyword-extract's live test on record 2.0; these logs.
* **Checked on the `test` heads:** hub 970 passed (with the shared modules); digital-convert 1028,
  ocr-postprocess 2359, page-classification 878, nlp-enrich 1091, keyword-extract 1085, translator 1163;
  `revendor_shared.sh --check` (157 in parity); the local chain (every record valid, line keys resolving,
  `decode:garbled`).
* **Next (K4TEL):** after keyword-extract's fix merges, dispatch `e2e-pipeline-smoke.yml` and `e2e-digital-smoke.yml`
  with `image-tag: test`, and its `controlled-live.yml`; then the #84 comment.
* **Not posted; not pushed.**
* **On `test` 11-16** as `21e94e9` (direct push, no PR).

## 2026-11-19 — atrium-digital-convert#9: every cell of a sheet in the digital lane

* **Asked:** motyc on atrium-digital-convert#9 (11-18): a spreadsheet keeps every non-empty cell, numbers and dates
  as the sheet displays them. K4TEL (11-19): digital-convert has LibreOffice display an XLSX or XLS in cs-CZ and
  reads it as ODS; ocr-postprocess's shared reader keeps every ODS cell.
* **Written here (not pushed):** `e2e-digital-smoke.yml` gains a CLI case `sample.xlsx` (digital-convert's new
  fixture) and a check that the record's lines hold its cells as cs-CZ displays them (`1,50`, `12 345`, `25 %`,
  `15.3.2021`, `13:30`, `PRAVDA`, `-744123,45`); `docs/k8s_deployment.md` (LibreOffice row) and the digital-convert
  workflow page.
* **Checked:** actionlint with shellcheck; the lane's two steps replayed locally from the YAML with the tools'
  branches (every case green, `sample.xlsx` included); the hub tests with the siblings at those branches.
* **Order:** ocr-postprocess, then digital-convert (it pins ocr-postprocess's merge commit), then this repository;
  then dispatch the lane with `image-tag: test`.
* **Not posted; not pushed.**
* **Merged 11-19** as ufal/atrium-project#92 (`a7e440b`).

## 2026-11-19 (round) — the threads since 16 November, Ronald's answers, the pilot dates

* **Asked (K4TEL):** fetch the `test` heads, every open issue's thread and the ARÚP resources they link; refine the
  digests, plans and DEVLOGs of all seven repositories; check the CAA manuscript of 11-19 against the code (#13,
  11-19); the contract of 12 November (docx) as context.
* **Fetched:** hub `a7e440b` (`test` = `main`); digital-convert `88137dd`, ocr-postprocess `fac15d4`,
  page-classification `340be2d`, nlp-enrich `c5c9525`, keyword-extract `8508e2f`, translator `3b966c5`. No `test`
  moved after the merges of 11-19. Both E2E lanes green on the `:test` images (11-19).
* **Found since 11-16:**
  * 11-16: the #84 files renamed `84.*` (`814bb00`); #72 and #81 closed; rounds 7–9 on `test` (#89–#91), `v1` at
    `02cbd01`.
  * 11-17: Ronald's answers to asks 1–13 (aiscr-docs-pipeline#17), accepted by motyc: D20, D24, D28, D30 confirmed;
    D33 resolved (no page categories to the ATR); no handwriting type; the ATR's text-layer fast path still measures
    the MediaBox without `/Rotate`, so a rotated or cropped mixed document fails the merge until the open variant.
    aiscr-atr PR #5's draft schema diverges from the docproc on `test` (motyc, 11-18: align on #17 first).
    aiscr-docs-pipeline#15 dated: compose 11-30, all steps 12-18, the cluster 2/2027.
  * 11-18/19: #13 (the gated texts entered, Figure 2 replaced, Figure 1 to redo); #16 (the samples replaced, the git
    history stays); #22 (research only); #92 merged (every cell of a sheet); AMČR's storage contract (record 2.0
    released after the cluster run).
  * Gaps: scheduled CI beyond security in all seven repositories (→ #40); `licences.md:44-75` still on the
    calculated field (→ #6).
* **Written here:** the exports of #13, #16, #22; `84.*` (Status — round 10, Q24, Q25), `13.*`, `13.corrections.md`
  (a note) and the new `digests/13.findings.md`; `16.*`, `22.*`, `6.*`, `40.*`, `77.*`, `78.*`, `66.*`; the catch-up
  of `4`, `10`, `79`, `83` and the counts in `24`, `67`, `17`; the new `digests/project_state_1911.md`; the links to
  `doc-schema-v2.*` → `84.*`; `Merged` lines on the entries of 11-12 to 11-19; this header. Removed: the pairs of
  #51, #72, #81, #82 (two links rewritten to the issues).
* **Next:** the meeting's questions (`project_state_1911.md` §6); one PR each, later: #6 (`licences.md`), #40 (CI
  triggers), #84 (the routing wording in two tool READMEs); the release batch (#77); the CAA findings, entered by
  hand (#13).
* Logs only; no code changed. Files delivered as full files.

## 2026-11-19 (evening) — #13: the manuscript of 19 November (14:41) against the code

* **Asked (K4TEL):** check the Overleaf export of 14:41 against the repositories, list what is still inconsistent,
  draft the reply on #13, refresh the #13 logs.
* **Fetched:** hub `b1170a1`; digital-convert `590ecdc`, ocr-postprocess `bec30a3`, page-classification `d968fc6`,
  nlp-enrich `90b7977`, keyword-extract `122a516`, translator `d4576de` (log commits only since the morning; the
  code checked then still holds). #13: no comment after K4TEL's of 11:48.
* **Found:** the export takes in M1–M4, S1, S3–S7, O1, O2, O5, O6 and adds the evaluation reference (`f14bc4b`,
  checked). Open: the six software references without versions (M5), l.267 (S2/O4), Q1, and the figures, whose PDFs
  are unchanged (Figure 2's `translations` block and reading-view box now contradict l.228 and l.256). New: l.422
  (a sentence without its subject, ending in ".."; "ROR-named affiliations", none in any `CITATION.cff`), l.311 (all
  of Section 3 "implemented", against l.202 and l.235), the Table 1 caption (l.190), l.316 (six parity harnesses,
  not five), l.318 (the `doc-schema-v1` lanes), `\draftcopytrue` (l.85).
* **Written here:** `digests/13.findings.md` (a first section for the 14:41 export; the register kept),
  `digests/13.digest.md`, `plans/13.plan.md` (Status and "Where it stands — 2026-11-19 (evening)"), this entry and the
  header. The reply on #13 drafted in the session, not posted. In page-classification and nlp-enrich: the last
  four links to files deleted earlier, unlinked.
* Logs only; no code changed. Files delivered as full files.

## 2026-11-22 — #79 and #40: the seven PRs merged, and what landed

* **Asked (K4TEL):** 11-21: descriptions for the seven `docs-GHA-edits` PRs, the hub's remaining pages and a sweep of
  the PRs' CI logs. 11-22: confirm what landed; a closing comment for #79; these logs.
* **Merged 11-22** (squash; the branches deleted): hub #93 `fbffe25`; ocr-postprocess #17 `a0509c1`; digital-convert
  #16 `9e336f7`; page-classification #76 `e6a5761`; nlp-enrich #48 `11cad2a`; keyword-extract #8 `dcfd190`; translator
  #65 `a064ac4`. Each merge's tree equals its PR's last head (`refs/pull/N/head`). `main` = `test` = `v1` = `fbffe25`;
  the six tools call the hub at `fbffe25` (ten refs each, `uses:` and `hub-ref`); `doc-schema-v1` = `544298b`, unchanged.
* **Checked after the merges:**
  * the site deployed `fbffe25` (pages.yml on the push to `main`, then the gh-pages build);
  * each tool's `docker.yml` ran green on the merged pull request's `closed` event, on the new reusable. The
    translator's run published `atrium-translator-api:test` from the merge commit (`sha256:f84d2ed4…`, revision
    `a064ac4`): the `:test` channel works;
  * every last PR run was green, the hub's two E2E lanes and keyword-extract's live controlled check included;
  * `docs_check.py` passes in the six tools and `runbook_check.py` in the six runbooks; the hub has the four errors below;
  * the acknowledgement agreed on #79 (11-10) is in all six READMEs, the README template and the style guide.
* **Found:**
  * #93 indexes three decision records it does not contain: `decisions/site-history.md`, `decisions/pages-publishing.md`
    and `decisions/repo-review-2026-07.md`. `INDEX.md` and `PAGES_SETUP.md` lost their dated parts in the tree (they
    are in `8f5171b`), `docs/plan_repo_review.md` was not moved and `docs/skills_catalog.md` not deleted.
    `docs_check.py` reports the four links; its step in Workflow Policy Lint is advisory, so #93's last run logged
    the error and passed.
  * Schedules and Dependabot are read from the default branch: `master` in four tools, `main` in digital-convert,
    `vit` in page-classification. Those still hold the old workflows, so the smoke, LINDAT, controlled-live and
    vocab-refresh schedules keep running (the translator's `master` ran two on 11-22) until `test` is merged there
    with the 2.0.0-beta release batch (#77). The hub is clean.
  * The CI log sweep: hub and translator read in full; the other five by conclusion, after the sweep stopped at the
    usage limit. Open (→ #40): CodeQL asks for an `on.push` hook; `pages.yml` gives pull-request builds
    `contents: write`; the pipeline lane does not mount page-classification's paradata, so the crate check misses
    that action; each pull request saves a 1.3 GB Hugging Face cache no other pull request reads; `runbook_check.py`
    runs in no workflow; `HF_TOKEN` and `CODECOV_TOKEN` are not set; Material for MkDocs reaches end of life on
    5 May 2027.
* **Written here (not pushed):** `hub-self-check.yml` (a dispatched run clones `test`), `pages.yml` (the review's new
  path), `e2e-pipeline-smoke.yml` ("first merge into test"), the Links paragraph of `documentation-style.md`; the
  digests and plans of #79, #40, #6, #84, #77, #66 and #78; this entry and the header. The three records come from
  K4TEL's own copies, with `git rm docs/plan_repo_review.md docs/skills_catalog.md`.
* **Next:** the follow-up hub PR (the three records and the fixes above); the readability review, at the next meeting
  (requests to ARÚP and ARÚB staff go through David Novák); the 2.0.0-beta release batch (#77).
* **Not posted; not pushed.** The #79 comment is drafted in the session.

## 2026-11-24 → 2026-11-25 — v2.0.0-beta release prep (#94), the chain sample, the route question

* **PR #94** (`v2-beta-prep` → `test`, head `814cb7e`): the release date (26 November) on three pages; the
  born-digital lane follows atrium-digital-convert#9 (an office document never goes to the ATR, `scan_page.pdf` is
  the mixed case, `docproc_assert.py --expect-graphics-pages`); the route pages; the k8s pages without the stage
  settings; `fixtures/chain/CTX000000003/`, one document through ocr-postprocess, page-classification, nlp-enrich
  and keyword-extract at the release commits (8 paradata `completed`, the crate).
* **CI:** `digital-branch` is red until digital-convert #17 is merged and `:test` republished: the published image
  predates `graphics`. Replayed here on digital-convert `3737cb2`, every case passes.
* **#84:** K4TEL's comment of 11-24 (batch `config` paths) was updated on 11-25: the samples are regenerated, the
  chain sample is in, and two questions go to ARÚP: page-classification also on the pages with graphics, and
  whether AMČR stores the rendered PDF (`rendered-pdf`, unstored today). Until then the agreed route.
* **Samples, 11-25:** ocr-postprocess 9/9, page-classification 2/2, translator 2/2 and the chain 8/8 pass the gate
  (`completed`, the release commits, every SHA-512 resolves, no licence fields); nlp-enrich's run needs a rerun (its
  summarize step failed on an untracked document).
* **Written here (not pushed):** `docs/k8s_deployment.md` without `RENDER_TEXT_COVERAGE` (`test_env_doc_contract`
  failed with the tools at their heads); the #84 digest, plan and export.
* **Addendum (11-25, evening):**
  * nlp-enrich's rerun is in (`e6f0788`): three documents, five paradata `completed`. Every sample is now clean
    (ocr-postprocess 9/9, page-classification 2/2, nlp-enrich 5/5, translator 2/2, the chain 8/8).
  * Two transient CI failures, re-run: keyword-extract #9 `docker-build-smoke (api)` (the container was still
    loading KeyBERT from the Hub, without `HF_TOKEN`, when the step gave up) and this PR's CodeQL `analyze` (the
    SARIF was made; the upload failed).
  * Merge order: digital-convert #17, then `:test` republished and `digital-branch` re-run here; then
    keyword-extract, nlp-enrich, ocr-postprocess, page-classification and translator; the pre-tag checks; the tags
    on 26 November; this PR after the six releases.
* Logs only; not pushed.

## 2026-11-27 — #84: the six decisions to ARÚP, the non-A options prepared

* **#84:** comment 6 (K4TEL, 11-25 17:11) puts six decisions to ARÚP before the `v2.0.0-beta` tags; its UPD
  (11-26 17:51): the release-prep PRs merged, PRs for the B options being prepared, 6(c) for the docproc. No answer
  from ARÚP yet (checked 11-27). The issue export, digest and plan are refreshed; the plan's "Status — 11-27" and Q26.
* **Prepared in all seven repositories, one PR each, not pushed** (K4TEL's choices of 11-26, refined R2–R9 against
  the code): 1(b) names only (`name_only`, `start --config-name`); 2(b) SHA-512 for the translator's vocabulary and
  keyword-extract's prompt; 3(b) an office page with no running text that shows an object goes to the ATR, the
  record keeping its own lines (keep-native); 4(b) the forced pages and `graphics_pages`; 5(b) the rendered PDF
  stored when read; 6(c) `graphics`/`tables` out of the docproc. The shared record schema's H3 text follows 4(b).
* **Hub side:** the shared modules; `docproc_assert.py`, `e2e_assert.py` (R9), new `keep_native_assert.py`;
  `e2e-digital-smoke.yml` (both mixed documents, the rendered PDF named exactly when written or returned);
  `pipelines.md` and the route pages, `paradata_schema.md`, `rocrate_export.md`, a decision entry in
  `docs/decisions/e2e-lanes.md`.
* **Checked here:** the seven suites against their pristine `test` heads (hub 799/776, digital-convert 1038/1032,
  ocr-postprocess 2367/2360, page-classification 893/882, nlp-enrich 1093/1090, translator 1182/1180,
  keyword-extract 980/977); vendored copies byte-identical; the digital lane's CLI and service steps replayed
  locally, scoring off; workflow lint.
* **Merge order:** this PR first (`siblings:<branch>`; its digital lane red until the tools' `:test`), then `v1` to
  its squash commit and the six tools pinned; digital-convert and ocr-postprocess; the other four; both lanes at
  `test`; the samples regenerated; the tags.
* Logs only; not pushed.

## 2026-11-27 (evening) — #84: ARÚP's answers, #95 and the six tool PRs adjusted

* **#84:** comment 7 (motyc, 16:25) answers the six decisions: 1(c) `config` holds only settings and models, files go
  to `inputs`/`outputs` by name and SHA-512; 2(b) SHA-512 everywhere; 3(b) a page holding only a picture is forced,
  the PDF rule; 4(b) forced ∪ pages with graphics, the rule stated in `parameters`; 5(a) with a change: the rendered
  PDF named for every office document, not stored; 6(c) pictures as `figure` blocks, no `imageRef`. The tags follow
  once #95 and the six tool PRs are adjusted and merged. Issue export (comment 7; the trailing space pre-commit
  flagged is gone), digest and plan ("Status — 11-27 (evening)", Q26 answered) refreshed.
* **PRs:** hub #95 and the six tools' (digital-convert #18, ocr-postprocess #19, page-classification #79, nlp-enrich
  #50, translator #67, keyword-extract #10) open from `non-a-option`, no review. The adjustment starts from their
  heads; K4TEL's choices: keep-native reverted, the caller selects the pages (shared `atrium_page_selection`),
  non-distribution files as `inputs` entries, header and footer lines not readable text, drawings boxed.
* **Found:** page-classification's adapter hashes an in-place baseline after overwriting it; the ATR stand-in turns
  figure blocks into text; the digital lane never calls page-classification.
* **The container was reset** before the gaps of 11-27 were delivered: G1 (ocr-postprocess model ids in
  `parameters`) and G3 (the export's trailing space) are redone here, G2 is replaced by 1(c), the light samples are
  regenerated from this round's code.
* **Hub lane:** `docproc_assert.py --expect-figure-pages`; `e2e_assert.py --text-layer-docproc` (page categories on
  the union of the pages the docprocs select; a forced page holds the ATR's lines only); `atr_standin.py` keeps
  boxed figures; `keep_native_assert.py` removed; the digital lane's office cases name `rendered-pdf`
  `stored: false`; a new 11-27 entry in `docs/decisions/e2e-lanes.md`; the user docs follow the answers.
* **Verified:** hub 810 passed, 43 skipped; shared 210/8; pre-commit (ShellCheck needs Docker, so it ran directly on
  nlp-enrich's changed scripts); workflow lint; vendored copies byte-equal; image closure of all six tools; the
  digital lane replayed locally (digital-convert CLI and `/reformat`, the stand-in, `build_record.py --no-score`, both
  asserts) on its 13 CLI fixtures and both mixed documents; the paradata gate on every run and regenerated sample.
* Not pushed.

## 2026-11-28 — #84: merged, v2.0.0-beta released

* **Merged:** #95 (`ff0a8ea`, 10:31) and `v1` moved to it; the six tool PRs re-pinned, with their cluster samples,
  squash-merged 11:34–11:45 (digital-convert #18, ocr-postprocess #19, page-classification #79, nlp-enrich #50,
  translator #67, keyword-extract #10), then a CITATION date commit each.
* **Released:** `v2.0.0-beta` in all six (11:44–12:03) on the `test` heads; immutable releases with curated notes
  above the generated part, release runs green, certified images; default branches = `test` = the tag.
* **Samples:** regenerated on ÚFAL's cluster from the synced heads and gated (schema 3.0, `completed`,
  settings-only `config`, no SHA-256, no licence field, stored SHA-512s resolving); the chain sample `CTX000000003`
  through four tools (`becdaeb`), its paradata naming the PR heads (the tags' code).
* **Checked here:** no issue comment, closure or PR since the exports (11-28 11:11); every release run's jobs; the
  version strings at the tags; the pins (`ff0a8ea`, 10 refs per tool).
* **Not yet:** neither E2E lane has run on the merged or released images; Hub Self-Check not run on `becdaeb`.
* **Next (K4TEL):** both lanes on `test` (digital `image-tag=latest`, which is the 2.0.0-beta images since its input
  offers only `latest`/`test`; pipeline `image-tag=2.0.0-beta`); the chain sample re-run at the tags; then the
  #84 summary with the `doc-schema-v2` question to motyc, and the digital-convert#9 close (drafted, not posted).
  Snapshot: `digests/project_state_2811.md`.
* Logs only; not pushed.

## 2026-11-29 — #10 / #84: the check after v2.0.0-beta (`v2-beta-post`)

* **Since 11-28:** both E2E lanes and Hub Self-Check green on the release images (`c8901b8`); the chain sample re-run
  at the tags; #84 comment 8 (the tag question to motyc, 14:16) and digital-convert#9's decisions (14:09) posted. No
  reply since; the issue exports are current.
* **Asked (K4TEL, 11-28):** no crucial code or doc problem left in the hub and the tools; the pages checked; the
  command lines aligned with the services on record 2.0 and paradata 3.0 (page-classification: the ensemble by
  default); the `agent-skill` branches aligned with `test`; the Galaxy wrappers refreshed. Delivered as one zip per
  branch: `v2-beta-post` (the hub and the six tools, into `test`), `agent-skill-v2-beta` (six, into `agent-skill`),
  `gh-pages` (six).
* **Hub:**
  * Skill tooling: `skill_ify.py` trims `requirements-test.txt` at any depth and `decisions/`, keeps
    `service/frontend/` as a skill-only overlay only where `test` has none, seeds the closure from the Dockerfile's
    `ENTRYPOINT`/`CMD`, and lists the skill-only files that are no overlay as deletions; `skill_drift_check.py` no
    longer allowlists the `Dockerfile`, drops the translator's `service/api.py` divergence and re-dates the runbook
    entries. Tests for each rule.
  * Cards: `_generators/` draws the contract's route (digital-convert, the ATR beside page-classification,
    ocr-postprocess, nlp-enrich, keyword-extract; the translator apart, record-level), a release chip and 2.0
    taglines, and points the footer at each tool's `README.md`; `PAGES_SETUP.md` follows.
  * Docs: `status.md` and `pilot.md` with 2.0.0-beta released; `agent-skills.md`, the decision entry and strategy
    §12.2 after the sync; the caller template pinned by commit, with digital-convert's row; `external-tools.md`,
    `repository-map.md`, `rocrate_export.md`, `INDEX.md`.
  * Galaxy: wrappers, macros and data managers on `2.0.0-beta+galaxy0`; digital-convert's wrapper writes the docproc;
    the translator's needs the XPath list and returns a record only when sent one; the born-digital workflow builds
    its records through ocr-postprocess (workflows 0.4.0). Four test assertions that named record-1.x content or a
    stand-in's output corrected (ocr-postprocess, nlp-enrich, keyword-extract's record sample, now a 2.0 record);
    keyword extraction's job fails with a failed document, and its per-page switch passes `--no-per-page`.
* **Tools:** the per-tool entries; in short, one fail-fast per document on both entry points, `config` settings only,
  `parameters` under the same keys, every parity test comparing paradata. page-classification's command line runs the
  ensemble by default; digital-convert's README gives the office rule of 3(b).
* **Skill branches:** derived from the `v2-beta-post` trees with the fixed `skill_ify.py`; the translator's client
  fixed (the `limits_applied.json` part overwrote the record; the record's bytes kept as returned; `--paradata-out`),
  page-classification's client and description no longer call it a first or routing stage. 6/6 aligned, steps 1–4b of
  `skill-validate` replayed on each.
* **Verified:** hub 819 passed, 42 skipped; `docs_check`, `runbook_check` (6/6), workflow lint, `mkdocs build
  --strict`; `planemo lint` clean, `workflow_lint --iwc` but the ToolShed lookup (blocked here); the wrapper tests of
  five tools replayed against their command lines (translator and nlp-enrich on live LINDAT), page-classification's
  and line quality's checked statically (weights, GPU). Tools as CI runs them (`-m "not slow" --cov`):
  digital-convert 1051 passed, 74.1 %; ocr-postprocess 2375, 78.7 %; page-classification 1038, 72.9 %; nlp-enrich
  1095, 83.6 %; translator 1182, 85.7 %; keyword-extract 1089, 77.0 %; every floor met; ruff 0.15.18 check and format
  clean in all six. Cards rendered with Playwright (desktop and phone: no console error, no horizontal scroll).
* **Open:** motyc's answer on the tag. Left, documented: the translator's run counters in `config` (needs a shared
  `atrium_paradata.py` change), its image's ALTO default command, nlp-enrich's `--strict-empty` off on the command
  line, ocr-postprocess's request limits service-only, the parked `/describe`, the tag-push triggers (#40), LINDAT's
  terms (#78). No release; a `v2.0.1-beta` to be proposed after the merges.
* **Pushed (11-29):** #96 here; into `test` ufal/atrium-digital-convert#19, ufal/atrium-ocr-postprocess#20,
  ufal/atrium-page-classification#80, ufal/atrium-nlp-enrich#51, ufal/atrium-keyword-extract#11,
  ufal/atrium-translator#68; into `agent-skill` ufal/atrium-digital-convert#20, ufal/atrium-ocr-postprocess#21,
  ufal/atrium-page-classification#81, ufal/atrium-nlp-enrich#52, ufal/atrium-keyword-extract#12,
  ufal/atrium-translator#69, each with a follow-up commit for the deletions the first one missed (ocr-postprocess's
  also restores 12 sample files); the six cards deployed (09:37–09:41). CI on the first commits: green, but
  ufal/atrium-digital-convert#19's `build / test`, which failed on an Ubuntu mirror outage (`python3-uno`) before any
  test ran and was re-run. Merge order: the six tool PRs, the six skill PRs, then #96; then both E2E lanes on the
  `:test` images.

## 2026-11-29 — #83: the DM issues and command lines re-based on record 2.0

* **Asked (K4TEL):** adapt the decision-model issues to the v2.0.0-beta record and paradata, with better JSON schemas
  for DM use in the tools; then align the designs with #84's decisions (motyc,
  [comment 7](https://github.com/ufal/atrium-project/issues/84#issuecomment-7223237348)). Still parked: no asks,
  nothing run.
* **Changed (tools, prepared locally):** one skeleton, per-tool schemas in each `decisions/`
  (`atrium-decision-set/1`, `atrium-decisions/1`), examples and schema tests; page-classification `decide_pages.py`
  (B3 → `page_processors.v1`, research only), digital-convert `tools/decide_documents.py` (`document_type.v4`, office
  files, images, figure crops from the docproc), ocr-postprocess `tools/decide_lines.py` (`--records`), keyword-extract
  `dm_run.py --dump-tree` (the tree as a question set). Their paradata as decisions 1, 2, 4, 5 and 6 set them.
* **Changed (here):** `plans/83.plan.md`, section "Re-based on record 2.0 (2026-11-29)"; `digests/83.digest.md`
  refreshed. The tools' plans, digests and logs carry their parts.
* **Issue texts:** the five bodies and one comment on #83, as Markdown in chat; nothing posted.
* **Tests (tools, `-m "not slow" --cov`, here without torch):** page-classification 930 passed (68.8 %),
  digital-convert 1073 (74.7 %), ocr-postprocess 2393 (79.0 %), keyword-extract 997 (67.2 %); every floor met; ruff
  0.15.18 check and format clean; the sets regenerate unchanged; `decision_client.py` byte-identical in the four
  (SHA-256 `7031b3f5…`); `tools/docs_check.py` OK for the four.
* **Left as is:** `decision_client.py` (its `schema_digest` is SHA-256, but no command line calls it any more; the
  fake server's SHA-256 seeds are test-only); page-classification's Track 2 specified, not coded; keyword-extract's
  line mode unwritten.
* **Not pushed;** no release, no issue edit.
* **Addendum, after the four tool PRs merged into `test`** (page-classification#82, digital-convert#21,
  ocr-postprocess#22, keyword-extract#13): the hub documents the formats.
  * `docs_site/contracts/schemas.md`: new section "Decision-model formats". It opens with the parked notice and has
    a table per tool (question sets, answer keys, the tool's reference section on `test`). It then says what the
    shared layout fixes and that nothing reaches the record or the docproc, plus a Sources row.
  * `docs_site/status.md` links the parked bullet to that section.
  * `docs/shared_components.md` says the formats are per tool, not shared; only `decision_client.py` is vendored.
  * **Checks:** `mkdocs build --strict` clean; the four external anchors match the tools' headings on `test`;
    `tools/docs_check.py --repo atrium-project` OK; the hub suite 770 passed, 44 skipped. Not pushed.

## 2026-12-03 — #4 / #17: the SSHOMP records at v2.0.0-beta

* **Asked (K4TEL):** refresh the SSHOMP record texts for `v2.0.0-beta`, with each tool's current capabilities and its
  place in the document contract, and the dev logs that track the records.
* **Read:** SSHOMP's public API (the six tool records, `13eHAZ`, `0xSpVP`, TEITOK `RK2Kb3`; the format and TaDiRAH
  vocabularies). New versions of all six tool records were approved on 12-01 at 12:36 UTC:
  * four new texts at `v2.0.0-beta`: `RER7Fw`, `YParYU`, `EMhu3X`, `j9fqxo`;
  * `CizIUW` names `v2.0.0-beta` with its 11-04 text; `jGxgQI` names `v1.4.5-beta` with its 11-04 text, and its
    diagram is gone;
  * `j9fqxo`↔`EMhu3X` and `j9fqxo`↔`jGxgQI` removed.

  The tags: digital-convert `27f94a5` and translator `a2559aa` (README, `service/openapi.json`, `para_config.txt`);
  keyword-extract `e93cc67`, ocr-postprocess `6008e0c` and nlp-enrich `328da74` (README).
* **Decided (K4TEL):**
  * one "In the ATRIUM pipeline" paragraph per record, with the contract link;
  * keep the four 12-01 texts and list corrections only;
  * ALTO stays in `CizIUW`, outside the AMČR pipeline;
  * restore `j9fqxo`↔`EMhu3X`;
  * redraw the `jGxgQI` diagram.
* **Changed (here):**
  * `plans/4.plan.md`: status 12-03; § 1 rules; § 2 at the v2 tags; § 3 new C (`jGxgQI`) and F (`CizIUW`), corrections
    to A, B, D, E; § 4 G and H at v2; § 5 → #17; § 6 order; § 7; § 9 pointer.
  * `digests/4.digest.md`.
  * `plans/17.plan.md` and `digests/17.digest.md`: table B gains a v2 wording column, plus done-criteria 4 and 5.
  * `plans/4.diagram.md`: section "v2".
* **Found:** `0xSpVP` links no ATRIUM tool record at step level, and lists every tool record but `jGxgQI` at workflow
  level. The Hugging Face card of `ufal/vit-historical-page` now declares `cc-by-nc-4.0`.
* **Comments:** drafts for #4 and #17 in chat. Nothing posted, nothing changed on SSHOMP. Not pushed.

## 2026-12-04 — every open issue audited (#67 as the umbrella); the gaps closed, one PR per repository

* **Asked (the user, 12-03):** review all the open issues of the seven repositories (the tools' too) and leave no gap
  in code, tests, docs or other files against what they request or state; #67 named.
* **Read:** the 28 open issues with every comment, the hub and tool digests and plans, and the code at the seven
  `test` heads, in three read-only sweeps; the hub's `docs_check.py` (7/7) and `runbook_check.py` (6/6) passed before.
* **Decided (the user, 12-03):** refresh the hub dev logs; a cross-tool licence summary (#6); comment drafts, not
  posted; keyword-extract#2's research setup now; `lines[].lang` ISO 639-1 with none for a language without a
  two-letter code; `sampled` reworded in the shared module; squash-only merges, the release pull request included.
  On 12-03 the user also asked for the deliverables as one archive per repository, its PR description inside.
* **Changed (here):**
  * `docs/templates/shared/atrium_limits.py`: `sampled` is an explicit, documented selection of what a decision or a
    prompt sees (a language-id window, a prompt's vocabulary or glossary budget, parts of an upload left out by
    design); `trimmed` is a cut of the document's content or result. `docs/paradata_schema.md` says so, and that
    nlp-enrich's one action belongs to both distributions' paradata. `v1` moves before the tools re-pin.
  * #40: `scripts/release_trust.py` squash-only on the default branch, merge commits off; new
    `scripts/release_pr.py` (`release/<tag>`: the tag's tree on the default branch by `git commit-tree`;
    `--verify`); `tests/test_release_pr.py`; `release_trust.md`, `ci_policy.md` (also tier 3, `max-skips`,
    `security.yml`, `llm-image.yml`), the CONTRIBUTING template, the site's contributing page.
  * #66: `tests/test_galaxy_wrappers.py` § 7, the kinds of DARIAH's failures of 12-02; two help texts.
  * #6: `docs_site/ecosystem/licences.md` § "Components with restrictive terms".
  * #77: `docs_site/pilot.md` and `status.md` follow aiscr-docs-pipeline#15 (cluster 2/2027); the k8s docs read
    `images.json`; example tags `2.0.1-beta`.
  * #84, #79: the workflow pages mark the 3 December behaviour "from 2.0.2-beta"; the ocr-postprocess page states
    `lang` as ISO 639-1 in the record.
  * Logs: digests #6, #16, #40, #66, #67, #77, #79, #84; the #84 export (comment of 12-03).
* **Changed (tools; their DEVLOGs):** ocr-postprocess (ISO 639-1 `lang`, two fail-fast gaps, #14's example and
  fixture), translator (detection without its model fails), keyword-extract (#2's setup), digital-convert,
  nlp-enrich and page-classification (docs and one test); the six copies of `atrium_limits.py`.
* **Left as is:** the translator's run counters in paradata `config` (shared change; the David block); two
  calibration lines with fragments of the originals and the Galaxy images' source (#16, ARÚP's list);
  ocr-postprocess#14 tasks 1–2 (Q24); the samples' `lang` until the next regeneration.
* **Not pushed;** no tag, no issue edit; seven comment drafts in chat.

## 2026-12-04 — keyword-extract#2, #84: several vocabulary terms a line in the record

* **Asked (the user, 12-04):** one term per text line was the wrong requirement; several terms a line become the
  standard of the LLM-based controlled kind (3 by default, at most 5), in the record too; the hub's part prepared now.
  motyc on #2 the same day: experiments and their flags stay off the main branches.
* **Changed:**
  * `atrium_document.schema.json`: `enrichment.items[].additional_categories` (≤ 4, unique) and
    `additional_category_ids` (one `{source, id}` list per term), both optional; `teater_category` is "the most
    relevant term", `confidence_score` is about it. Schema 2.0 is not frozen, so nothing is registered.
  * `atrium_rocrate._source_concepts`: the further terms' concepts too; `test_atrium_rocrate.py` +1.
  * `tools/e2e/e2e_assert.py`: the two keys are controlled fields; further terms paired with their ids, never
    `teater_category` again; the log counts them. `tests/test_e2e_assert.py` +1.
  * `tests/test_document_required.py`: the keyword-extract shape with further terms; five further terms and a
    repeated one are refused.
  * Docs: `document_schema.md` (read-out, changelog), `decisions/document-schema-history.md`, `skos_strategy.md`
    (V-5), `rocrate_export.md`, the site's document contract and keyword-extract workflow page.
* **Next:** `v1` moves to the merge; keyword-extract re-pins and re-vendors in its #2 pull request; the other five
  re-vendor at their next pull request (pinned by SHA, nothing breaks). Whether AMČR stores the further terms is
  ARÚP's decision, for #84.
* **Not pushed.**

## 2026-12-06 — the research split: research branches, the Galaxy translator, the pages that named moved parts

* **Asked (the user, 12-04):** every tool's `test` carries the production tool only; experiments, research tools,
  data and docs go to a `research` branch (motyc on atrium-keyword-extract#2, `7411504181`). Four tools are split
  (nlp-enrich, page-classification, translator, digital-convert merged; ocr-postprocess and keyword-extract
  prepared); this is the hub's part.
* **The branch model:** `docs/release_trust.md` § Research branches: no ruleset, CI, tags, images or releases
  (`release_trust.py` `BRANCHES` stays the default and `test`); never merged into `test`; never merge or rebase
  `test` into `research`, because either replays the split commit and deletes the experimental files (found 12-06);
  creating `research`, the first sync by file name with its `--diff-filter=D` check, and the later-sync script.
  Also `docs/templates/CONTRIBUTING.md` (the `research` row, diagram and section), the site's contributing
  standards, `docs/ci_policy.md` (nothing runs on `research`), `docs/documentation-style.md` rule 10 and
  `docs/shared_components.md` (`decision_client.py` on the research branches).
* **Galaxy:** `atrium_translator` `2.0.1-beta+galaxy1` translates metadata records only (the image is unchanged;
  the `mode` choice and `test-data/sample.alto.xml` go). Its flag check had failed against the translator's split
  `test` (`--alto`, `--fast-align`). `ATRIUM_classify_ocr_translate` becomes `ATRIUM_classify_ocr` without its
  translation step; every workflow moves to release 0.6.0 (CHANGELOG, `.dockstore.yml`, the READMEs).
* **Pages:** the six workflow pages say what is on each tool's `research` branch from 2.1.0-beta; the translator's
  Galaxy sheet follows `+galaxy1`. Pipelines W7–W9 and W12, status, schemas (decision-model links to `research`),
  licences, glossary, index, operations, external tools, the repository map; `docker_gha.md`,
  `k8s_deployment.md`, the acceptance runbook (the translator's smoke request is a metadata record), the
  decision-model note.
* **Tests:** `test_pin_hub_reusables.py` counts keyword-extract's `llm-image.yml` caller only where a checkout still
  has it. The suite passes with the tools at their split heads; `test_galaxy_wrappers.py` also against the
  `v2.0.1-beta` heads the wrappers pin, and the caller test against keyword-extract's pre-split `test`.
* **Not pushed.**

## 2026-12-06 — before 2.1.0-beta: the research sync at each tag, the site at 2.1.0-beta

* **Asked (the user, 12-06):** fetch every head; review the default and `research` branches of the tools; close the
  gaps before tagging 2.1.0-beta. `research` never tracks `test`: it takes the updated files by name at each tag
  release. Agent-skill branches aligned this round; comments at the end of the round, on every affected issue.
* **Found:** hub #105 merged (`main` = `test` = `012021d`; Hub Self-Check green once the `git rm` of the old Galaxy
  files landed, `2a4c8a6`). ocr-postprocess #29 and keyword-extract #21 merged: all six split. `research` synced
  file by file in five tools, with no merge commit and no file lost. keyword-extract's `research` (`19b7799`) lacked
  #20 and #21, so its `llm_run.py` failed 10 of 23 tests; the user syncs it by file from `6ee6576` and `e1467ed`
  (rehearsed: 1170 passed). digital-convert's `test` = `main` = `ed89a87` merges an older, unrelated history, which
  brought back a test that #10 removed and that now fails; its prep PR removes it. nlp-enrich's `master` and
  page-classification's `vit` lack their `test`'s last docs commit (the release PR closes that).
* **The branch model:** `docs/release_trust.md` § Research branches: the sync at each tag release, from the tag;
  upstream `origin/research` (`--track`), never `origin/test`; the script keyed on `research: sync from <sha|tag>`
  (rehearsed on digital-convert: the resurrected test comes out "merge by hand"). The hub keeps no `research`: the
  Galaxy parts its split removed are at `0ba471d` (the user's decision). The template CONTRIBUTING and the site's
  contributing standards say the same.
* **Site at 2.1.0-beta:** the six workflow pages describe 2.1.0-beta, each with an "On the `research` branch" box that
  names what moved, with links; pipelines W7 and W8, external tools, operations (no `ct2` settings), licences (the
  YOLO, GLM-4v and NLLB rows out), status (current release 2.1.0-beta), agent skills (the aligned skills; the
  translator's metadata-only), schemas, for archives. Dead links into moved files point to `research`: the
  decision-model note, the DU-benchmark note; `docs/ci_policy.md` loses keyword-extract's GPU workflows. Every hub
  link into a tool's `test` or `research` resolves, anchors included (a scratch checker over the 67 Markdown files of
  `docs_site/`, `docs/`, `galaxy/` and the README).
* **Skills:** the acceptance runbook's translator call is a metadata record with its field list;
  `agent_skill_strategy.md`'s flag list has no `--alto`.
* **Cards:** `_generators/repos.py` `RELEASE = "v2.1.0-beta"`, the translator's tagline and role without ALTO, an
  "experiments" chip linking each tool's `research`; pushed to the six `gh-pages` by hand after the tags.
* **Logs:** `digests/project_state_0612.md`; Status lines in plans and digests 4, 6, 16, 22, 40, 66, 77, 79, 83 and
  84; a refresh note in 15.
* **Not pushed.**

## 2026-12-07 — every head checked before the comments; the deleted snapshot's references

* **Merged:**
  * the hub: #106 (`73c35d9`; `main` = `test`).
  * the tools' prep PRs: translator #77, digital-convert #30, nlp-enrich #60, page-classification #90,
    ocr-postprocess #30 and keyword-extract #22. Each default branch equals its `test`.
  * the agent-skill PRs: translator #78, digital-convert #31, nlp-enrich #61, page-classification #91,
    ocr-postprocess #31 and keyword-extract #23.
  * keyword-extract's `research` catch-up (`71919e0`, `research: sync from test e1467ed`), with nothing deleted and no
    merge commit.
* **Checked against what was prepared:** every tree equals the local commit checked on 12-06, except one.
  keyword-extract's #2 export is still that of 12-04; the user takes it again with their exporter. The other five
  `research` branches sync at the tag.
* **Changed here:** #106 deleted the cross-repo snapshot of 12-04 (intended). Its four mentions are gone:
  * the header's list of prior snapshots;
  * the 12-04 entry;
  * `digests/67.digest.md`;
  * `project_state_0612.md`, whose previous snapshot is now `project_state_2811.md`.
* **Not pushed.**

## 2026-12-07 — the user's answers on the comment drafts for motyc, Dana and @stranak

* **Asked (the user, 12-07):** comment drafts with every open question: motyc's decisions on #84, the questions for
  the meeting with Dana on born-digital documents (12-08, digital-convert#5) and the admin asks for @stranak on #40,
  each with why it is asked and its options.
* **Decided (the user, 12-07):**
  * **Direct pushes (#40):** any maintainer (Maintain or Admin) pushes to `test` directly; nobody, admins included,
    pushes to a default branch, which changes only through the release pull request. `release_trust.py`, its doc
    and its tests follow before @stranak applies the rules (40.plan.md, "Where it stands — 2026-12-07").
  * **Zenodo (#40, #13):** the tool repositories may be connected; asked of @stranak, with nothing said about a DOI
    per version for now.
  * **The pilot's digests (#77):** the 2.1.0-beta `-api` digests; AMČR's approval is asked once the tags exist.
  * **The open ATR's list (#84 Q24, ocr-postprocess#14):** wait for it; motyc is not asked to chase it.
  * **#17:** the `0xSpVP` edit is not chased for now.
  * **The `doc-schema-v2` tag (#84):** not asked again; it waits for the cluster run, and motyc is told that no
    answer is needed.
  * **Q23, paradata per distribution (#84):** ours to decide. Decided: each tool writes only its own run, and one
    merge step, the job's last, writes each `paradata/<distribution>` (84.plan.md, "Status — 12-07"); to build
    in one PR here.
  * **Q8, the PCSS converter (#84):** skipped for now.
  * **Office documents, file limits and Dana's questions:** in digital-convert's log (#5, #9).
* **The drafts (not posted):** the questions asked before, as one list of links; the AMČR-side technical questions
  apart from the decisions; two born-digital questions put to motyc (plans drawn as vectors, also to Dana; PDFs
  OCR'd before upload).
* **Logs:** Status lines in plans 13, 17, 40, 77 and 84; "Where it stands — 2026-12-07" in 40; "Status — 12-07"
  in 84.
* **Not posted, not pushed.**

## 2026-12-07 — #40: maintainers push to `test` directly (prepared)

* **Asked (the user, 12-07):** the #40 change for the decision above, before @stranak applies the rules.
* **Prepared for one hub PR, on `test` `1126c4c`:**
  * `scripts/release_trust.py`: `test`'s pull-request ruleset and a checks ruleset of its own let the maintainers
    bypass `always`; the default branch keeps its checks with no bypass and its release pull request with the
    `pull_request` bypass. Five branch rulesets instead of four; the single checks ruleset of 11-30, never
    applied, is updated in place.
  * `tests/test_release_trust.py`: 43 pass; 9 of them fail on the old script.
  * The docs that follow: `docs/release_trust.md`, `docs/ci_policy.md`, `docs/templates/CONTRIBUTING.md`,
    `docs_site/contributing-standards.md` and `docs_site/operations.md`.
* **Found:** no workflow in the seven runs on a push to `test` (the one branch-push trigger is the hub's Pages, on
  `main`), so a direct push runs no check and builds no `:test` image. The docs say so, and the release pull
  request stays a pull request: the tagged commit must be one whose checks passed.
* **Left:** the six tools' own `CONTRIBUTING.md` still say that nobody pushes directly to `test`.
* **Logs:** 40.plan.md, "Where it stands — 2026-12-07".
* **Not pushed.**

## 2026-12-07 — #84, digital-convert#5 and #40 posted; the day's merges

* **Posted (the user, 12-07, UTC):** the questions for Dana on digital-convert#5 (19:36) and the list for motyc on
  #84 (19:44), with the user's edits: the #6 question left out of the list; on its item 3 (Q25) the user assumes
  (c), waiting for Ronald's fix. The requests for @stranak on #40 (20:07): three asks, four commands, no options
  on the last two.
* **Decided (the user, 12-07):** #40's bypass stays on the Maintain and Admin roles; the comment says so, which
  closes question 2 of 11-06.
* **Checked:** `release_trust.py checks` on all seven: every required check ran and passed on the last merged pull
  request. Dependabot alerts are off in nlp-enrich and translator; secret scanning cannot be read from here.
* **Pushed (the user, 12-07):** the #40 change with the logs, directly to `test` (hub `6688498`, digital-convert
  `01b4651`).
* **Merged (the user, 12-07, UTC):** into the hub's `main`, #108 (12:26) and #109 (19:44): the regenerated chain
  fixtures, three `docs_site` pages, the #40 change and the logs. Into digital-convert's `main`, #32 (14:31): the
  re-vendored TEITOK sample and the paradata samples.
* **Logs:** "Where it stands — 2026-12-07" in 40; the Status line, Q25 and "Status — 12-07" in 84;
  digital-convert's log for #5.
* **Not pushed.**

## 2026-12-07 — #40: stranak's reply; admins push to a default branch directly (prepared)

* **stranak, 20:22 UTC:** the rules overprotect; *"the bother of not being able to even correct a readme with a
  quick edit on the web is very real"*. K4TEL (20:24): the guard will be lowered for the first ask; the other two
  stand.
* **Decided (the user, 12-07, evening):** the Admin role bypasses `always` on the default branch, so an admin's
  quick fix (a README web edit) is a direct push, logged as a bypass. Unchanged: Maintain (direct pushes to `test`;
  the default branch by the release pull request, green checks, no approval), Write (a pull request, 1 approval,
  green checks), the bypass on roles (no team), the history and tag rulesets. A change made on the default branch
  only must not be undone by the next release: the scripts refuse until `test` holds it. The six tools'
  `CONTRIBUTING.md` follow only after stranak applies the rules.
* **Prepared (not pushed):**
  * `scripts/release_trust.py`: the default branch's checks ruleset bypassed by Admin `always`; its release
    pull-request ruleset by Maintain `pull_request` and Admin `always`. `tests/test_release_trust.py`: 43 pass, 3 of
    them fail on the old script.
  * `scripts/release_pr.py`: `default_only_changes()` refuses a release that undoes a file whose version on the
    default branch never was in the release's history; `--allow-revert` releases without it and lists it in the pull
    request; a shallow clone is refused. `scripts/tag_release.py` makes the same check before the tag. New tests: 4
    in `tests/test_release_pr.py`, 2 in `tests/test_tag_release.py`; 85 pass in the three files.
  * The docs: `docs/release_trust.md` (the tables, the roles, the two scripts, §Order step 5 with nlp-enrich and
    digital-convert first), `docs/ci_policy.md`, `docs/templates/CONTRIBUTING.md`,
    `docs_site/contributing-standards.md`, `docs_site/operations.md`.
* **Checked:** the guard against `origin/test` in all seven full clones flags nothing; against `v2.0.2-beta` it
  flags the content each default branch has gained since that tag, as it should.
* **stranak, 20:49 UTC:** the rules are left to us and David; secret scanning, push protection and Dependabot
  security updates "sure" (he does not see why push protection matters); Zenodo is fine if a DOI is needed in a
  hurry, but LINDAT is preparing a software-preservation policy and most software in the field is just on GitHub.
* **Decided (the user):** Zenodo waits for the paper's PCI reviews and David's comments (#13).
* **Drafted, not posted:** the reply to stranak: the lowered rule, the commands with nlp-enrich and digital-convert
  first, one line on push protection, Zenodo on hold. To be posted once this change is on the hub's `test`.
* **Logs:** "Where it stands — 2026-12-07 (evening)" in 40; the Status line of 13.
* **Not pushed.**

## 2026-12-09 — #84 Q23: the job crate, per-service blocks, and the merge
* **Asked (the user, 12-08/09):** one file per document with a block per service, each written only by its tool, the
  union verifiably intact; built first and edited by each tool (command line or service), merged at the end, or both,
  with the same result; services edit it too. David's frame (§6/§8) kept; released with 2.1.0-beta, no tag, no
  version bump in the PRs.
* **Built (not pushed):**
  * `atrium_rocrate.py`: the job crate (`job_crate`, `put_block`, `check_update`, `verify_job_crate`) and the merge
    (`merge_job`, `write_job`, with the CLI modes `--job-*` and `--merge`). A block is a service's paradata records;
    every action is rebuilt from its record, and the rest of the file is derived from the blocks.
  * `atrium_paradata.py`: the `ATRIUM_PARADATA_JOB` hook, and `pipeline_io()` for a pipeline run's own inputs and
    outputs.
  * `atrium_service.py`: `paradata_job` (`parse_job_part`, `job_with_action`, `JobCrate`) and the reason
    `invalid_paradata_job` (422, and 409 for a re-run under `fail`).
  * The hub: `scripts/merge_paradata.py`, and `rocrate_check.py`'s samples and stage folding.
  * The chain sample: `merged/` is new, and `crate/` has 4 actions instead of 8.
* **Checked:** the selftest is clean, the hub tests give 919 passed and 45 skipped, and the shared tests 243
  passed and 8 skipped. The three routes give the same bytes on the chain sample. The validator was blocked by the
  session's network (w3id.org); CI runs it.
* **Logs:** "Status — 12-09" in 84.
* **Not pushed.**

## 2026-12-09 — #84 Q23 follow-up: what the tools' PRs showed
* **Asked (the user, 12-09):** finish the tools' adaptation, mind the data contracts and the CLI–API alignment, and
  look into the shared files' pre-commit formatting.
* **Fixed in the shared files (not pushed):**
  * **A re-run** is keyed on the record type and the inputs (name and SHA-512), no longer on `config.script` or the
    config's keys. So a command-line run and a service call on the same inputs are one step; before, they failed
    the merge as a version written twice.
  * **`ATRIUM_PARADATA_JOB`** is read only by a run that writes its paradata file. A service call
    (`paradata_dir=None`) joins only a job crate it is given, so the variable set on a service cannot gather every
    request's runs into one file.
  * **The shared OpenAPI test** asks an operation that takes `paradata_job` to declare its 409.
  * **The `typing` import of `atrium_rocrate.py`** is written one name per line. Ruff's isort rewrapped it in the
    three repos with `line-length = 100`, which made their pre-commit fail.
  * Also in this PR: the two earlier commits (microsecond order, the GET rule).
* **Docs:** `rocrate_export.md` §5.2 and §5.4, `paradata_schema.md`, and the site's `contracts/rocrate.md` and
  `workflows/digital-convert.md`.
* **Checked:** the selftest is clean, and the hub tests give 1165 passed, 53 skipped. The vendored Python files
  pass `ruff check` in all six repos with their own configs.
* **Logs:** "Status — 12-09 (later)" in 84.
* **Not pushed.**

## 2026-12-13 — #77: two research-split exclusions reversed before the 2.1.0-beta tags

* **Asked:** motyc, reviewing K4TEL's list of 12-07, whether the pilot can still run controlled keyword extraction and
  metadata translation with the options left; K4TEL: keyword-extract's LLM option and the translator's local option
  return to the default branches. The other four tools stay as split.
* **Tools (one PR each, not pushed):**
  * keyword-extract: `llm_run.py`, `llm_utils.py`, the `llm` target (local only), `llm-image.yml` (dispatch); records
    in and out through `llm_client_shared` (the clients' reader and writer); `--vocab`, the model runs and
    `gpu-inference.yml` stay on `research`;
  * translator: `ct2` with its settings, limits and components, a `ct2` image target and compose `translator-ct2`
    (local only); an Opus-MT run found replies decoded with the source-side SentencePiece model, fixed; ALTO and the
    bake-off stay on `research`.
* **Hub (this PR):** the keyword-extract and translator workflow pages, `external-tools.md`, `operations.md`,
  `k8s_deployment.md`, `pilot.md`, `status.md`, `ecosystem/licences.md`, `docker_gha.md`, `ci_policy.md`; the comment in
  `tests/test_pin_hub_reusables.py` (its count already follows `llm-image.yml`). No workflow change: `v1` stays.
* **Not pushed.**

## 2026-12-14 — #84: ARÚP's answers to the 7 December list (13 December)

* **Answered (motyc, 12-13 17:48 UTC, [comment](https://github.com/ufal/atrium-project/issues/84#issuecomment-7677181580)):**
  1 (a), 2 (a), 3 (c), 4 (a), 5 (a), 6 (a), 7 (a), 8 (b) proposed, 9 (a), 10 (b) from January. The research split
  is answered on #77 (handled 12-13), and the closure of digital-convert#9 there (K4TEL: none of the five points
  needs a fix).
* **Decided (the user, 12-14):**
  * answer 1 is enforced in code, not only in the docs: at most three terms a line, and every term with its IDs;
  * answer 6: the original's distribution name comes from the workflow (`original_name`), not a constant;
  * digital-convert#5's two new asks of 12-13 are logged only, for a later #5 round;
  * no GitHub text drafted this round.
* **Mapped and built (not pushed), one PR per repository:**
  * **1, terms:** the schema takes at most two further terms, and `additional_categories` requires its IDs
    (`term_problems()`); keyword-extract takes `TERMS_PER_LINE` 1 to 3 and always writes the IDs into a record,
    `EMIT_CATEGORY_IDS=false` dropping them from a batch's own result file only.
  * **2, real ids:** page-classification's `result/README.md` labels the tables as predictions and test results;
    ocr-postprocess's invented gold rows use `TST<year><seq>`; digital-convert's fixtures and samples page are
    labelled; the rule is in `contributing-standards.md` and the CONTRIBUTING template.
  * **3, the displayed page:** digital-convert's `scan_page_rotated.pdf` and `scan_page_cropped.pdf`, measured as
    displayed, for the check once the open ATR is connected (`pilot.md`, ocr-postprocess's README).
  * **4, the stored bytes:** `atrium_document.record_bytes()` (which `finalize()` writes) and
    `scripts/record_from_answer.py`, which rebuilds the record from a service's answer and checks its SHA-512;
    both E2E lanes save their records with it.
  * **5, physical pages:** the schema says so, and `page_problems()` refuses a printed label or an unknown page; a
    1.x record's labels become the physical numbers when it migrates. The tools' test records are renumbered.
  * **6, names:** confirmed in the schema; `original_name` on every operation that names the original (five
    tools), `--original-name` on digital-convert's command line and `merge_paradata.py`, reason
    `invalid_original_name` (422).
  * **7, translator:** docs only; **8, drawings:** already so since 12-09, now tested (ocr-postprocess fixture,
    digital lane case `vector_plan.pdf`); **9, 10:** digital-convert's and the site's known limits.
* **Checked:** the hub tests (1183 passed, 53 skipped), the selftest, ruff; the six tools' suites (digital-convert
  1106, ocr-postprocess all, page-classification 656, nlp-enrich 1193, keyword-extract 920, translator 1143 on
  Python 3.11); the services' JSON answers give the stored bytes back (ocr-postprocess `/build_record` and
  `/score_record`, page-classification `/predict_document`, nlp-enrich `/enrich`, keyword-extract's controlled
  kind; its statistical kind needs `yake`, absent here, and is covered by the pipeline lane).
* **Left:** the `original_name` E2E case waits for the tools' rebuilt `:test` images; the rotated and cropped pages
  wait for the open ATR; the real office reports for January; the gold sidecars' note on the `research` branches at
  their next sync; `rendered-pdf` stays a stand-in name.
* **Logs:** "Status — 12-14" in 84; the digest of 84; 16's digest.
* **Not pushed.**

## 2026-12-14 — #84: the born-digital lane follows digital-convert's full-page rule

* **Found (the 2.1.0-beta release check, #77):** `e2e-digital-smoke.yml` has been red on `:test` since digital-convert's
  rules of 12-08 (`FIGURE_MAX_PAGE_SHARE`, atrium-digital-convert#5; last green run 12-04). `ocr_layer.pdf`
  expected figure pages 1 and 2, but its scans fill the page and are dropped as background, so the lane stopped
  before the services step.
* **Changed:** no `figure` block expected on the scanned pages of `ocr_layer.pdf` and `scan_page.pdf`, in the
  command-line cases and in the services' `scan_page.pdf` check. A comment in the step and a dated entry in
  `docs/decisions/e2e-lanes.md`. page-classification still reads those pages as forced pages.
* **Checked locally**, from the `test` checkouts of digital-convert and ocr-postprocess (the code of their `:test`
  images): all 14 cases' docprocs, the mixed stand-ins, `build_record.py` and `e2e_assert.py` on every case, and the
  `vector_plan.pdf` and `sample.xlsx` checks. The services step needs the images: run by dispatch.
* **Not pushed.**

## 2026-12-14 — docproc 1.1 in the shared modules, the E2E harness, the lanes and the site (ARUP-CAS/aiscr-docs-pipeline#21, #22)

* **Asked (motyc, 12-13, aiscr-docs-pipeline#17, #13, #22):** can the pipeline build the docproc 1.1 draft from our
  outputs and can ocr-postprocess read it; can a page warning be recovered after delivery; how to name the temporary
  docprocs so the stored one's paradata keep both histories. **The user (12-14):** move the hub docs, GHP, GHA,
  tests and code to 1.1; the PRs merge before the cluster checks run.
* **Built (not pushed):**
  * Shared: `atrium_page_selection.py` reads 1.1 (`forced_pages` = `forced: true`, `atr_pages`,
    `select_pages(..., assembled=)`); `docproc-atr`, a stand-in distribution for the ATR's docproc of the forced
    pages, not stored, so the ATR's run joins `paradata/atr/docproc-json` (a shared test merges such a job); the
    record schema's and the service's `needs_atr` wording. Re-vendored into the six tools.
  * `tools/e2e/docproc_assemble.py`: the pipeline's assemble step as the lanes and the cluster checks run it (one
    source per page, the ATR's current output normalised, the caption check adding `possible_caption_loss`, every
    gap an error, its run in paradata). `atr_standin.py` writes the open ATR's current shape; `alto_to_docproc.py`
    writes 1.1 stored docprocs (points at 200 DPI, every page forced; fixtures regenerated); `docproc_assert.py`
    checks 1.1 (`--unassembled` for digital-convert's own); `e2e_assert.py` takes one assembled docproc.
  * Lanes: both validate against digital-convert's vendored draft (the scanned lane validated against nothing);
    the mixed cases go through the stand-in and the assembler. The site and the docs say 1.1, pending #22.
* **Flagged, not changed (one PR per issue):** `pages.yml` deploys on `push: main` (the documented exception), and
  its comment still mentions a cron.
* **Tests:** `pytest tests/` 944 passed; the shared modules' own 254 passed; `mkdocs build --strict` clean. A
  local run of the born-digital lane's CLI cases on the repos' code (no images) passes, the mixed one assembled.

## 2026-12-14 (second round) — #117: the digital lane's red run, and the office documents' schema

* **The run of 20:49 (run 49383386120, attempt 4)** pulled `atrium-digital-convert-digital:test` at 20:50:12, the
  image from before #46 (`sha256:a5c08362…`); #46's merge published the 1.1 image (`sha256:d9264f4f…`, revision
  `cf28aaf`) at 20:51:48, and ocr-postprocess's (#36) was still building. A race: the lanes run `:test`, so they
  are re-run only once both publish runs are green.
* **What the fresh images would hit next** (every lane case run locally on `test` of digital-convert and
  ocr-postprocess): `rich.docx`'s framed note cannot be placed on the rendering, so its block has no box and
  digital-convert validates the docproc against the flow profile; the lane held every `.docx` to the draft.
  `docproc_assert.py --flow-schema` takes the flow profile for a docproc without full geometry, and the lane passes
  it for office documents only (`schema_args()`); a PDF stays held to the draft. The rest passes, the mixed
  `scan_page.pdf` and `scan_page.docx` assembled and built.
* **No shared file changed**, so the tools' pins at `f5c75be` stay valid.
* **Tests:** `tests/test_e2e_docproc.py` (the unplaced block, with and without `--flow-schema`).

## 2026-12-15 — the cluster run's follow-ups: tool ids (aiscr-docs-pipeline#13) and the caption check (#22)

* **Found (the run of 15 December, CTX202200566 assembled, recorded and merged):**
  * the stored docproc's paradata named the ATR's dev build and the assemble step by release pages that do not
    exist (`…/aiscr-atr/releases/tag/v0.1.0.dev0+91214a1d1783`, `…/atrium-project/releases/tag/vgit-fbba1c3b91bc`):
    `_tool_id` made a release page of any version;
  * `possible_caption_loss` warned on 18 of 44 forced pages, every caption read: the check was an exact match.
* **Built (not pushed):**
  * `atrium_rocrate._tool_id`: a released version is its release page; a version naming its commit (`git-<sha>`,
    a PEP 440 local part `+<sha>` / `+g<sha>`) is `<repository>/tree/<sha>`; any other development version is the
    repository. `rocrate_export.md` and the site's contract say so. Re-vendored to the six tools.
  * `docproc_assemble.caption_found` (the decision record's entry of 2026-12-15); `caption_match` in the run's
    parameters; the site's pipelines page.
* **Tests:** the shared tests (one per kind of version; the assembled docproc's instruments are `/tree/` URLs);
  `tests/test_docproc_assemble.py` (OCR slips, another line break, a sibling caption with another number). On the
  run's three assembled documents the new check warns on no page; with a caption taken out, on every one.

## 2026-12-15 (second round) — before v2.1.0-beta: the ATR's run in the job crate (aiscr-docs-pipeline#13)

* **Found (the cluster run of 15 December, and the open ATR at `91214a1`):** the ATR writes its run as an RO-Crate
  of its own (`atr/paradata.py`), not as a paradata record. The cluster script converted it inline, and the
  stored docproc's paradata showed "aiscr-atr run (unidentified)" (its run is always `#atr-run`). Its command line
  names the original without a SHA-512; its service takes one from the caller.
* **Built (not pushed):**
  * `atrium_paradata.atr_run_record()`:
    * the ATR's crate becomes a paradata 3.0 record: `atr`, its version, each component with its version and
      own licence;
    * the run is dated (`run_id` from its start, `run_uuid` a UUID 5 of the output and the start);
    * it read the original by name and SHA-512 (the crate's or the caller's; both must agree);
    * it wrote the exact bytes it hashed: `atr/docproc-json` stored, or `docproc-atr` not stored;
    * `max_page_pixels` becomes a `sampled` limit note; any other limit is refused (D13).
  * `atrium_rocrate.py --job-add-atr CRATE --atr-output FILE [--atr-stored] [--original-sha512 HEX]`.
  * `rocrate_export.md` (§5.5 and the job crate's commands), the site's RO-Crate contract and the ATR section of
    the external-tools page.
* **Tests:** `TestAtrRun` in the shared tests:
  * a mixed and a scanned document;
  * a sampled limit, and an unknown one refused;
  * other bytes, or another or an unknown original, refused;
  * the CLI, then the merge naming a dated `aiscr-atr run`.

  Crates written by the open ATR's own code (fake adapters, the dry runs) convert as well.

## 2026-12-16 — the chain run's fixes merged; the five specs re-exported

* **Merged into `test` (and the default branches):** #121 (the job check for the November route: an unstored end set
  aside when one stored end remains; a `pt` is a point with the UserUnit applied once), digital-convert#50, nlp-
  enrich#70, ocr-postprocess#41, and the specs re-exported for the re-vendored record schema
  (page-classification#101, keyword-extract#35, translator#89). Every check green at the merges; `v1` = `4b1c8f8`.
* **Direct to `test`:** `4bdf4a5` and `94b01ff`, docs only (`docs/release_trust.md`: the hand merge of a research sync).
* **Research syncs** by pull request (#120's procedure): ocr-postprocess#40, digital-convert#49, page-classification#100,
  keyword-extract#34 and #36, translator#88. keyword-extract#36's Docker smoke failed on Docker Hub's rate limit
  (HTTP 429 pulling `moby/buildkit`), before any build.
* **Cluster run 7678818** started at 19:03 on the heads before these merges; read on 12-17 (below).

## 2026-12-17 — ARÚP's answers of 17 December and run 7678818: the round `test-schema-adapt`

* **The answers** (motyc, 00:06–00:07): #84 (UserUnit kept; the ATR's word order to its pull requests; positions to
  aiscr-docs-pipeline#20; the chain after the next releases), #77 (v1b statistical keywords; the translator's backend
  later, with #78), digital-convert#5 (the document rule stays off), aiscr-docs-pipeline#21 (`7ce06fc`: missing
  geometry declared), #22 (Q3 not forced, Q4 confirmed, Q5 answered; figure text; four ATR changes as K4TEL's pull
  requests), #13 (`docproc-atr` kept; the assemble step as a module). Mapped in
  [`plans/84.plan.md`](plans/84.plan.md) and [`plans/docproc-1.1.plan.md`](plans/docproc-1.1.plan.md).
* **Run 7678818** against the merged fixes: [`digests/84.digest.md`](digests/84.digest.md), section
  "2026-12-15 → 12-17".
* **Built (one `test-schema-adapt` pull request per repository, not pushed):**
  * the digital lane holds every docproc to digital-convert's copy of the draft at `7ce06fc`; `docproc_assert.py`
    loses `--flow-schema`; the e2e-lanes decision of 12-17;
  * `docs/templates/shared/atrium_assemble.py`, the assemble step the worker imports (stdlib; the caller names the
    version; `write_paradata()` returns the record and writes nothing without a directory), with
    `test_atrium_assemble.py`; MANIFEST rows (29 files), `docs/templates/ruff.toml`; `tools/e2e/docproc_assemble.py`
    its command line, the lanes' commands unchanged;
  * the site: status (12-16, 12-17, the ATR's route, figure text, the `doc-schema-v2` gate), pilot (the ATR's word
    order, figure text, `max_page_pixels`, `recognition_incomplete`, the cut-out), pipelines, schemas, architecture,
    rocrate export, skos, the nlp-enrich, ocr-postprocess, keyword-extract and translator workflow pages;
  * the logs: 84, 77, the new docproc-1.1 digest and plan, `project_state_1712.md`, the #84 and #77 exports.
* **Checked:** `tests/` 953 passed, 44 skipped; `docs/templates/shared` 273 passed, 8 skipped (the new test without a
  skip where no schema); the manifest test against page-classification's `ruff.toml`; `mkdocs build --strict`; the
  digital lane's ten born-digital cases run locally on `7ce06fc`, and ocr-postprocess read every output.
* **The tools:** each re-vendors `atrium_assemble.py` and its test, with the `ruff.toml` lines, in its own
  `test-schema-adapt`; the pins move with `scripts/pin_hub_reusables.py` once this pull request merges and `v1`
  moves.

## 2026-12-17 (second round) — #122's checks: a race with the tools' `:test`, and a flow schema left behind

* **Run 50066198916 (`digital-branch`, `8e3341d`):** `rich.docx`'s block 8 failed `'bbox' is a required property`.
  A race, not a defect: the lane pulled `:test` at 13:40:18; digital-convert#51 promoted its image at 13:40:34 and
  ocr-postprocess#42 at 13:43, so the lane ran both pre-merge images against the `7ce06fc` schema it read from
  digital-convert's `test`. On `140a45a` the step passed.
* **Run 50066198921 (Hub Self-Check, `8e3341d`):** `test_ruff_toml_prose_count_matches_the_manifest` read
  page-classification's `test` (27 files) before page-classification#102 merged (29); green on `140a45a`. A
  `siblings:<branch>` label lets a hub pull request read its siblings' branch instead of `test`.
* **Run 50078486214 (`digital-branch`, `140a45a`):** the services step died at `sample.csv` on `FLOW_SCHEMA: unbound
  variable`, the one use of the dropped variable that `fc8b2b8` missed. Fixed: `--schema "$SCHEMA"`.
* **Guard:** `tests/test_workflow_shell_vars.py`: every upper-case variable a hub workflow's `run:` body expands is
  set by an `env:`, by the body or by an earlier step's `$GITHUB_ENV` line. actionlint and ShellCheck take such a
  name for the runner's and say nothing. It fails on `140a45a` with exactly `$FLOW_SCHEMA`.
* **Checked:** both lane steps replayed locally, the two tools' merged `test` standing in for their `:test` images:
  the born-digital cases (141 checks) and the services step (84 checks, `sample.csv` and the wrong digest included)
  pass; on `140a45a` the replay stops where the run did (`FLOW_SCHEMA: unbound variable`). `tests/` 925 passed;
  ruff clean. **Not pushed.**

## 2026-12-18 — #84: the merged round through the chain; the ATR's pull requests; heads-up comments drafted

* **Merged since 12-17's entry:** #122 (`9fafeb1`) and the six tools' `test-schema-adapt` (12-17); digital-convert's
  `research` synced (#52); ocr-postprocess#43, #44 (12-18). `v1` is still `4b1c8f8`. K4TEL opened
  ARUP-CAS/aiscr-atr#7 (the 1.1 writer, `pages`), #8 (boxes clipped), #9 (rotated word order) on 12-17; none reviewed.
* **Cluster runs 7696912 and 7700792** (12-18): R1 takes 13 of 15 AMČR reports through the record contract, R5 12, R4
  10 of 13 mixed, the samples all; 44 records pass paradata and the contract. The stops: the ATR (one page fails a
  report: recognition loops, `forced_page_empty`) and ocr-postprocess#44's guard (the ATR's control characters on
  CTX202000362). T4, T5 and Q1 measured. [`digests/84.digest.md`](digests/84.digest.md) and
  [`digests/docproc-1.1.digest.md`](digests/docproc-1.1.digest.md), sections "2026-12-18".
* **Found for the hub:** the crates of a run from `test` name each tool's last release (`para_config.txt`); the rule
  "an unreleased build: its commit" in the RO-Crate docs said otherwise. RECOMMENDED `ro-crate-1.2_57.1` on the job
  crate's one-item `result` lists (the shared writer; next round). A `pages` answer fails H5 alone (T6, after
  aiscr-atr#7). No fixture changes: the ATR stand-in and H5 follow the ATR as merged (`91214a1`).
* **Docs** (one pull request into `test`): `docs_site/pilot.md` (the 16 December cut-out claimed the same text; the
  figure-text counts; `pages`; the control-character guard; aiscr-atr#9), `docs_site/status.md` (the 18 December row,
  three rows without "Who", figure text measured, the ATR's pull requests), `docs_site/contracts/rocrate.md` and
  `docs/rocrate_export.md` (a build between releases is named as the last release).
* **Logs:** 84 digest and plan (Q27–Q29 for the meeting), docproc-1.1 digest and plan (T6), `project_state_1812.md`.
* **The user's decisions (12-18):** the ATR changes only through pull requests, nothing new before #7–#9 merge;
  results archives only when needed, the comments carry the findings; logs-only archives need no PR description.
* **Not pushed.**

## 2026-12-18 (evening) — #84: v2.1.1-beta prepared; Q30; the designs after aiscr-atr#7–#9

* **The user's decisions:** v2.1.1-beta on 21 December; the gate runs at its tags, first with the ATR's `main`, again
  after aiscr-atr#7; `ro-crate-1.2_57.1` asked of ARÚP (Q30), lists kept; no development version on `test`.
* **Prepared, one pull request per tool (not pushed):** the version (CITATION, `para_config.txt`, the exported
  OpenAPI spec), the release row, the hub's reusables pinned to `a3b45c2`, keyword-extract's vocabulary metadata
  (offline rebuild). Every suite, `check_version.py`, `workflow_lint.py` and `revendor_shared.sh --check` pass.
* **Here (merged after the tags):** `docs_site/status.md` (2.1.1-beta, the 21 December row); `docs_site/pilot.md`
  corrected: the ATR names the first page that fails (its `all_engines_failed` carries `pages`, on `main` and `test`),
  the job's probe found the others; the 84 digest says so; Q30 in `plans/84.plan.md`; designs D1–D3 in
  `plans/docproc-1.1.plan.md`.
* **Not pushed.**
