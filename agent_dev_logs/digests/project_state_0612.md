# ATRIUM cross-repo state — 6 December 2026: the research split merged, the round before 2.1.0-beta

> _Written 2026-12-06 (evening) against the heads fetched that evening (below) and the local changes of this round,
> which are not pushed. Previous snapshot: [`project_state_0412.md`](project_state_0412.md)._

## §0 In short

- The research split (motyc on atrium-keyword-extract#2, 4 December) is merged in all seven repositories: each
  tool's `test` and default branch carry the production tool, and its experiments are on its `research` branch,
  which has no CI, images or releases. The hub has no `research`; the Galaxy parts its split removed are at
  `0ba471d`.
- `research` never tracks `test`: no merge, no rebase, upstream `origin/research`. It takes the files `test`
  updated by name at each tag release, from the tag ([release trust](../../docs/release_trust.md#research-branches)).
- 2.1.0-beta is tagged only once David Novák approves each tool's split; a version-bump PR per tool follows the
  approval. Comment drafts for every affected issue come at the end of this round.
- Decided by the user on 12-06: no bump in the prep PRs; the hub's removed Galaxy parts cited by permalink; comments
  on the open affected issues and on the closed ones whose links broke; the agent-skill PRs prepared now and merged
  after the tags.

## §1 The heads (fetched 12-06 evening)

| Repository          | `test`                                      | default                        | `research`                                 |
|---------------------|---------------------------------------------|--------------------------------|--------------------------------------------|
| hub                 | `012021d` (#105)                            | `main` = `test`                | —                                          |
| translator          | `9e2de84` (#76)                             | `master` = `test`              | `4571345`, synced from `9e2de84`           |
| digital-convert     | `ed89a87` (a merge of an older history)     | `main` = `test`                | `e2953a4`, synced from `6dcca4c`           |
| nlp-enrich          | `3aa093d` (#59 and a docs commit)           | `master` `5b67e3a` (#59)       | `c767c1f`, synced from `3aa093d`           |
| page-classification | `f8bf6ff` (#89 and a docs commit)           | `vit` `fa3d408` (#89)          | `7076c1d`, synced from `f8bf6ff`           |
| ocr-postprocess     | `997230f` (#29)                             | `master` = `test`              | `0adc132`, synced from `997230f`           |
| keyword-extract     | `e1467ed` (#21)                             | `master` = `test`              | `19b7799` (`v2.0.2-beta` and `llm_run.py`) |

Hub workflows are pinned to `0ba471d` (`v1`) in all six tools. No `research` has a merge commit or the old pin; none
lost a file in its sync.

## §2 Must-handle items before 2.1.0-beta, in order

1. **keyword-extract's `research`.** It lacks #20 and #21, so its `llm_run.py` fails 10 of 23 tests. The user syncs it
   by file from `6ee6576` (#20, except #2's tooling and its own `llm_run.py`) and `e1467ed` (`CONTRIBUTING.md`,
   `agent_dev_logs`); rehearsed, 1170 passed.
2. **digital-convert's `test`.** `ed89a87` brought back `test_a_strict_run_accepts_an_amcr_seed_and_stamps_the_run`,
   which #10 removed and which fails (`convert()` has no `strict`). It was pushed without a pull request, so it has
   no checks and `tag_release.py` would refuse it. The prep PR removes the test.
3. **The hub's PR** (this round): the per-tag sync rule, the site at 2.1.0-beta, the skill docs, the cards. Its
   release to `main`, which deploys the site, waits for the tool tags.
4. **One prep PR per tool:** the dev logs, README pointers to `research`, the moved samples named, the v2.1.0-beta
   row complete; each with its research-sync script, rehearsed against the prep head.
5. **David Novák's approval** of each tool's split (the comments), then the bump PRs, the tags, the release PRs
   (`release_pr.py`), the research syncs from the tags, the cards on `gh-pages`, the agent-skill merges.

## §3 What moved, per tool

Each tool's CONTRIBUTING has the full list in its v2.1.0-beta row; the hub's workflow pages show it in a box.

| Tool                | On `research` from 2.1.0-beta                                                                                                                                    |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| translator          | ALTO translation (`--alto`, `--fast-align`, `is_alto`), the `ct2` backend, the bake-off and `langid_report.py`                                                   |
| digital-convert     | Docling, the direct Markdown converters with Tesseract, the document-type and decision-model tools, the benchmark tools, `digital_born/`; `/describe` deprecated |
| nlp-enrich          | the NER annotation kit (`annotation/`)                                                                                                                           |
| page-classification | training, evaluation and averaging, YOLO, the data scripts, `result/stats` and plots, the decision-model experiment                                              |
| ocr-postprocess     | GLM-4v, the quality model, the optimisation, the dataset tools and gold sets, #30's switches and reports, the decision-model line tool                           |
| keyword-extract     | the GPU run (`llm_run.py`) and its 22 runs, the vocabulary review, #2's comparison tools, the prompt alternatives, the decision models, `ker_data/`              |

## §4 Comments at the end of the round

Open: hub #83, #22, #66, #15; keyword-extract #2, #3; ocr-postprocess #4, #10; digital-convert #5, #8; nlp-enrich #7,
#18; page-classification #58. Closed, where a link broke or the issue is a moved part's only record: translator #4,
#46; ocr-postprocess #2, #3, #8; digital-convert #2, #3, #4; page-classification #2, #15; hub #79.
