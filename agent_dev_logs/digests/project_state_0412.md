# ATRIUM cross-repo state — 4 December 2026: the open issues audited

> _Written 2026-12-04 against the seven `test` heads after the `v2-beta-d13` round and the skill sync of 12-03 (hub
> `86849ce`, digital-convert `ef54706`, ocr-postprocess `28aadac`, page-classification `b70c583`, nlp-enrich `cb79db4`,
> keyword-extract `655ad7c`, translator `433537a`) and the local changes of this round, which are not pushed.
> Previous snapshot: [`project_state_3011.md`](project_state_3011.md)._

## §0 In short

- Every open issue of the seven repositories (16 in the hub, 12 in the tools) and its comments was read on 12-03
  against the code, the tests and the docs, with #67 as the umbrella. No comment has come since (12-04).
- The gaps found are closed locally, one pull request per repository, for `v2.0.2-beta` (§3). Nothing is pushed,
  tagged or posted. Seven comment drafts wait for the user.
- Decided by the user on 12-03: the hub dev logs refreshed; a cross-tool licence summary (#6); keyword-extract#2's
  research setup built now; `lines[].lang` as ISO 639-1, none without a two-letter code; `sampled` reworded in the
  shared module; squash-only merges, the release pull request included.
- `doc-schema-v2` is still untagged (#84 comment 8). `doc-schema-v1` is untouched.

## §1 Must-handle items, in order

1. **Merge order.** The hub's pull request first: it changes the canonical `atrium_limits.py` (a docstring), so `v1`
   moves and each tool's pull request re-pins before its para-drift check passes.
2. **Branch rules (#40).** Pavel applies `release_trust.py branch-rules` and `settings`, now squash-only on both
   branches; the release pull request comes from `scripts/release_pr.py`.
3. **The contract's open questions (#84).** The block for David Novák, plus the translator's run counters in
   paradata `config` (known, deferred: a shared `atrium_paradata.py` change).
4. **Samples at the next tag.** The ocr-postprocess records and `fixtures/chain/` carry fastText labels in
   `lines[].lang` until they are regenerated; the release checklist regenerates them.
5. **#16.** Two calibration lines keep fragments of the originals (`tests/calibration_fixtures.py:83,90`); the
   Galaxy test images' source in LINDAT `1-6184` is not recorded (action 5).

## §2 Every open issue, and its next step

| Issue                         | State (12-04)                                                                 | Next step                                     | Waits on                    |
|-------------------------------|-------------------------------------------------------------------------------|-----------------------------------------------|-----------------------------|
| hub #4, #17 SSHOMP            | v2 texts prepared (12-03)                                                      | update the records                            | SSHOMP moderation; motyc    |
| hub #6 licences               | the restrictive-components table prepared                                     | merge; comment; close                         | —                           |
| hub #10 LLM validation        | the CI check deferred                                                         | close with a pointer to #84                   | the user                    |
| hub #15 IJDL                  | —                                                                             | mentioned only                                | the journal                 |
| hub #16 ARÚP/B data           | samples clean; two calibration lines and action 5 for ARÚP's list             | ARÚP's list                                   | David Novák                 |
| hub #22, #24, #56             | deferred; #24's TODO done                                                     | after the pilot                               | pilot acceptance            |
| hub #40 CI/CD                 | squash-only and `release_pr.py` prepared; the CI policy corrected             | Pavel applies the rules                       | Pavel Straňák               |
| hub #66 Galaxy                | `2.0.1-beta+galaxy0`; the planemo failure kinds tested (prepared)             | Mark re-runs `planemo test`                   | greenwoodma                 |
| hub #67 baseline              | R1–R7 met (R3 dropped); sub-issues closed                                     | closes with #77                               | #77                         |
| hub #77 pilot handover        | v2.0.1-beta out; the site's pilot dates and k8s docs fixed (prepared)         | acceptance on the cluster, 2/2027             | AMČR                        |
| hub #78 LINDAT                | D35 holds                                                                     | mentioned only                                | CU's letter                 |
| hub #79 documentation         | the audit's doc fixes prepared in all seven                                   | the readability review; About texts           | a reviewer; Pavel           |
| hub #83 and its four children | parked                                                                        | —                                             | pilot acceptance            |
| hub #84 doc-schema-v2         | ISO 639-1 lines, two fail-fast gaps, `sampled` reworded (prepared)            | comment 8; the David block                    | motyc                       |
| digital-convert#5             | `amcr-samples.md` and `paradata.md` follow v2 (prepared)                      | re-run the 15 PDFs; close                     | Dana Křivánková             |
| digital-convert#9             | the locale is tested (prepared)                                               | close                                         | motyc                       |
| ocr-postprocess#4             | paused                                                                        | after #14's line check                        | the user                    |
| ocr-postprocess#14            | task 8 and the two-column/running-header fixtures (prepared); tasks 1–2 wait  | the open ATR's emit list                      | Ronald Harasim              |
| keyword-extract#2             | the research setup built (prepared)                                           | the three runs, ranked, against the gold set  | a GPU run; David Spáčil     |
| nlp-enrich#7, #18             | postponed (S4); the docs say so (prepared)                                    | mentioned only                                | spring 2027                 |

## §3 This round, per repository (one pull request each, into `test`)

| Repository          | Issues                                       | What                                                                                                                                         |
|---------------------|----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| hub                 | #84, #6, #40, #66, #67, #77, #79, #16        | `sampled` (canonical); squash-only, `release_pr.py`; Galaxy checks and help; licences table; pilot dates; k8s, CI, paradata, site docs; logs |
| ocr-postprocess     | atrium-project #84, #16; #14                 | ISO 639-1 `lang` (`lang_codes.py`); tokenizer and `pages_report.csv` fail-fast; `/build_record` example; `columns.atr.docproc.json`           |
| translator          | atrium-project #84                           | `auto` without the model: 501 / exit 1; a failed prediction fails; the ALTO-placement failure in the error, limit and exit tables          |
| keyword-extract     | #2; atrium-project #84, #6, #67              | `--vocab`, `TERMS_PER_LINE`, `score_categories.py --gold`, `vocab_review.py --dedup`; README, UTF-8, Dockerfile, licence comments         |
| digital-convert     | #5, #9; atrium-project #84                   | `amcr-samples.md` for v2; `overprint`, `overprinted_glyphs`, `blank_page`; the locale test; pypdfium2 in the docs; `/describe` parked       |
| nlp-enrich          | #7; atrium-project #84                       | `/rescale` row; docstring; one action, two distributions; the NER status                                                                   |
| page-classification | atrium-project #77, #83                      | a model that cannot load fails the request; `decide_pages.py` not in the images                                                            |

Each tool's pull request also carries the re-vendored `atrium_limits.py` and its CONTRIBUTING `v2.0.2-beta` row.

## §4 Checks run for this round

| Repository          | Suite (`-m "not slow"`), local | Also                                                                                               |
|---------------------|--------------------------------|----------------------------------------------------------------------------------------------------|
| hub                 | 1100 passed, 51 skipped        | `tests/test_release_pr.py` (9), `tests/test_galaxy_wrappers.py` (79), `test_release_trust.py` (39) |
| ocr-postprocess     | passed (exit 0)                | the release bundle's closure; `docs_check.py`, `runbook_check.py`                                  |
| translator          | 1213 passed, 4 skipped         | `service/openapi.json` re-exported (501 on `/translate`)                                           |
| digital-convert     | 1115 passed, 7 skipped         | the locale test runs LibreOffice                                                                   |
| nlp-enrich          | 1141 passed, 17 skipped        |                                                                                                    |
| page-classification | 933 passed, 18 skipped         |                                                                                                    |
| keyword-extract     | 1084 passed, 8 skipped         | `test_llm_run.py` 23 passed with torch stubbed locally (CI has torch)                              |

Also run: `mkdocs build --strict`; `tools/docs_check.py` (7/7) and `tools/runbook_check.py` (6/6); the six
`atrium_limits.py` copies byte-identical to the canonical one; ruff check and format on every changed Python file;
`git diff --check` in all seven. Not run here: Docker builds and the E2E lanes (no Docker daemon).
