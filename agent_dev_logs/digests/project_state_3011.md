# ATRIUM cross-repo state — 30 November 2026: preparing v2.0.1-beta

> _Written 2026-11-30 against the seven `test` heads (hub `9ffd42a`, digital-convert `a3c619f`, ocr-postprocess
> `c6a47e2`, page-classification `f5168cd`, nlp-enrich `75f6239`, keyword-extract `ec87286`, translator `e5e1b21`)
> and the local changes of this round, which are not pushed. Previous snapshot:
> [`project_state_2811.md`](project_state_2811.md)._

## §0 In short

- The six tools were released as `v2.0.0-beta` on 11-28. The post-release fixes (`v2-beta-post`) and the
  decision-model alignment merged on 11-29.
- This round prepares `v2.0.1-beta`: 31 pull requests across the seven repositories, one per issue, each delivered
  as files plus a description (§8). Most are a file or two. Nothing is pushed or posted.
- `doc-schema-v2` is still untagged. Comment 8 on #84 (whether to tag now or after the cluster run) has no answer.
- Every decided item of the contract is documented in the hub (§5). The gaps that remain are questions for ARÚP,
  drafted as one block for David Novák.

## §1 Must-handle items, in order

1. **Branch rules and repository settings (#40).** Pavel Straňák applies `release_trust.py`: required checks,
   pull requests only, the merge methods, the settings and the About texts. Today nothing stops a direct push to
   `test` or to a default branch.
2. **Real data (#16).** Two attachments remain, on atrium-digital-convert#5 and atrium-keyword-extract#2: their
   author unlinks them, and GitHub Support purges the cached copies. The files that hold only real ids
   (page-classification's `result/tables`, ocr-postprocess's gold keys) go on David Novák's list.
3. **The contract's open questions (#84).** One block to David Novák (in chat): the open ATR's emit list, rotated
   mixed PDFs, distribution names, the stored record's bytes, labels and the line key, paradata assembly, the names
   implemented as proposed, and comment 8.
4. **LINDAT (#78).** CU's letter and the output terms are needed before production (AMČR's storage contract). D35
   holds in the pilot: outputs made through LINDAT are not published.
5. **The hub pin after the shared-module change.** The paradata file names change the canonical
   `atrium_paradata.py`. The hub PR merges first; then `v1` moves, and the six tools' copies and pins follow, or
   para-drift fails.
6. **#67's residue.** R2: the translator's default response and nlp-enrich's zip and rescale paths carry no
   `CreateAction`. R7: keyword-extract's `-llm` research image is still built on the release line.
7. **Coverage.** The five floors move to 70 %, the rule #14 states. page-classification has the smallest margin
   (73.05 % in CI). Locally, without torch, it measures 68.82 %.

## §2 Every open issue, and its next step

| Issue                    | State (11-30)                                                                        | Next step                                                  | Waits on                                     |
|--------------------------|--------------------------------------------------------------------------------------|------------------------------------------------------------|----------------------------------------------|
| hub #4 SSHOMP records    | tool records approved 11-10; the v2 texts are in `plans/4.plan.md`                   | update the records after v2.0.1-beta                       | workflow records: a server problem on SSHOMP |
| hub #6 licences          | hub `LICENSE` prepared (MIT © UFAL); digital-convert's holder aligned                | merge, then close                                          | —                                            |
| hub #10 LLM validation   | the post-release check is done (11-29)                                               | close with a pointer to #84's list once v2.0.1-beta is out | the user                                     |
| hub #15 IJDL             | —                                                                                    | mentioned only                                             | the journal                                  |
| hub #16 ARÚP/B data      | real fixtures, the contact list and the translator's real records removed (prepared) | the two attachments; the id-only list                      | David Novák                                  |
| hub #17 SSHOMP workflows | motyc to update `0xSpVP` (asked 10-25); the v2 table in `plans/17.plan.md`           | post the v2 table after the release                        | motyc                                        |
| hub #22 DU evaluation    | the note holds the four closed issues (prepared)                                     | after the pilot                                            | pilot acceptance                             |
| hub #24 LLM applications | deferred; its TODO (JSON and TEITOK to Markdown) done in digital-convert             | close, or fold into #22                                    | the user                                     |
| hub #40 branch rules     | the runbook is ready                                                                 | Pavel applies it; the GPU runner stays deferred            | Pavel Straňák                                |
| hub #56 DOG, Switchboard | skipped while development runs                                                       | mentioned only                                             | —                                            |
| hub #66 Galaxy           | the wrappers run 2.0.0-beta (11-29); parked beyond the 30 September agreement        | nothing                                                    | DARIAH                                       |
| hub #67 baseline         | R1, R4–R6 met; R2 and R7 partial                                                     | closes with #77                                            | #77                                          |
| hub #77 pilot handover   | the v2.0.0-beta tags posted 11-28                                                    | the cluster acceptance; v2.0.1-beta                        | AMČR, the cluster in 2/2027                  |
| hub #78 LINDAT           | D35 holds; written terms needed for production                                       | mentioned only                                             | a colleague's letter                         |
| hub #79 documentation    | rounds merged; the workflow narratives done (11-30)                                  | the About texts through Pavel (`release_trust.py about`)   | Pavel Straňák                                |
| hub #83 decision models  | parked; the hub note written (prepared)                                              | the meeting after the pilot                                | pilot acceptance                             |
| hub #84 doc-schema-v2    | released as v2.0.0-beta; v2.0.1-beta fixes prepared; the audit done                  | David's answers; comment 8; then the proof gate            | motyc                                        |
| digital-convert#5        | three text repairs prepared                                                          | re-run the 15 PDFs after the merge; close                  | Dana Křivánková's check                      |
| digital-convert#8        | decision models, parked                                                              | —                                                          | #83                                          |
| digital-convert#9        | points 2 and 5 released 11-28 and posted                                             | close after motyc's acknowledgement                        | motyc                                        |
| ocr-postprocess#4        | paused                                                                               | after #14's two-way line check                             | the user                                     |
| ocr-postprocess#10       | decision models, parked                                                              | —                                                          | #83                                          |
| ocr-postprocess#14       | part 1 prepared                                                                      | tasks 1–2 after the open ATR's emit list                   | Ronald Harasim's code and samples            |
| page-classification#58   | decision models, parked                                                              | —                                                          | #83                                          |
| nlp-enrich#7, #18        | postponed, probably dropped                                                          | mentioned only                                             | spring 2027 (D5.2)                           |
| keyword-extract#2        | three vocabulary variants to compare (David Spáčil, 11-13)                           | mentioned only                                             | the annotated set                            |
| keyword-extract#3        | decision models, parked                                                              | —                                                          | #83                                          |

The translator has no open issue. The "Background" items (the older hub issues still open) are #4, #6, #10, #15,
#16, #17, #22, #24, #56 and #66. Of these, #6 closes with this round; #10 and #24 are candidates to close.

## §3 What waits on others (not acted on)

#15 (the journal), #78 (the LINDAT letter), keyword-extract#2 (David Spáčil's annotated set), digital-convert#5
(Dana's check), #56 (skipped during development), #4 (records in moderation; the workflow records blocked by a server
problem), nlp-enrich#7 and #18 (postponed), the decision models (#83 and its four children, parked) and Galaxy beyond
the 30 September agreement.

## §4 Architecture: what holds, and what to watch

- **Shared code by copy.** Each tool vendors the hub's modules byte for byte, and para-drift compares them at the
  pinned commit. The images stay self-contained and a tool can be audited alone. The cost: one shared change means
  seven PRs and a pin move (this round's paradata file names). Batch shared changes per release, and let
  `scripts/pin_hub_reusables.py` open the pin PRs.
- **Two entry points per tool.** The command line and the service drift apart, and each round finds another case.
  This round: keyword-extract's extraction errors and ocr-postprocess's run that exited 0 without its record. The
  pattern that works is one function both entry points call (`keywords.extract_from_texts`), plus parity tests that
  compare the paradata as well.
- **Warnings that hide failures.** `except Exception` followed by a `[Warning]` and an empty return is where partial
  output comes from. A review rule, or a CI grep over the pipeline paths, would catch new cases. The ones found here
  are fixed.
- **Fail-fast on the mixed route.** A rotated or cropped text-layer page in a mixed PDF fails the job
  (`coordinate_mismatch`), as D13 wants. It is a pilot risk until the open ATR measures the displayed page (Q25).
- **The builder's dependence on the open ATR.** The record builder links lines to block ids, and #14's ordering rules
  need block links. The open ATR's draft schema has neither (Q24). Settle that list before the builder gains more
  rules.
- **Paradata layout.** The tools write one file per step; AMČR's crate is organised per distribution (Q23). Someone
  assembles them, and that should be decided before the cluster run.
- **Research beside the product.** Decision models, evaluation harnesses and review tools live in the tool
  repositories. `.dockerignore`, the skill branch's trim and `image_closure.py` keep them out of the images. For a
  GLAM reader, the README's first screen has to route past them, and it does.
- **CI evidence.** The coverage floors are now 70 %, but skips are counted, not limited (`max-skips` unset). A suite
  that skips most of its tests can still pass, so set `max-skips` per repository.
- **Model licences.** fastText LID (ocr-postprocess, translator) and the page models are CC BY-NC 4.0, listed per
  run in the paradata. The cards and READMEs say "non-commercial" first, which a GLAM user needs.

## §5 The doc-schema-v2 contract: where each decision is documented

| Decided                                                                   | Where (hub, unless named)                                                                        | State                      |
|---------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|----------------------------|
| D1, D9: no run data in content; routing stays as data                     | `docs/document_schema.md`, `docs/paradata_schema.md`, `docs_site/ecosystem/document-contract.md` | documented                 |
| D2: no calculated licence                                                 | `docs_site/ecosystem/licences.md`, the workflow pages, `docs/paradata_schema.md`                 | documented                 |
| D3, H1: the original and the seed only                                    | `docs_site/pipelines.md` (the route, inputs), the glossary                                       | documented                 |
| D5, D31: own ATR first; PCSS converted once                               | `docs/document_schema.md`                                                                        | documented                 |
| D7: `atr/docproc-json`                                                    | `docs_site/pipelines.md`, `docs/rocrate_export.md`, the glossary                                 | documented                 |
| D12: `doc-schema-v2` after the proof gate                                 | `docs/document_schema.md`, `docs_site/contracts/schemas.md`, `docs_site/status.md`               | documented; comment 8 open |
| D13: a failed step writes nothing                                         | `docs_site/pipelines.md`, `docs/paradata_schema.md`, each `service/README.md`                    | documented                 |
| D16, D25: box precision, text source                                      | `docs/document_schema.md`                                                                        | documented                 |
| D17, D18: every line scored; one owner of `categ`                         | `docs_site/pipelines.md`, `docs/document_schema.md`                                              | documented                 |
| D19: `forms` removed                                                      | `docs/document_schema.md`, `docs_site/status.md` (fixed this round: it said "parked")            | fixed                      |
| D20, D22, H14: one stored docproc, written by its producer                | `docs_site/pipelines.md`                                                                         | documented                 |
| D21, H6: the merge keeps exact lines                                      | `docs_site/pipelines.md`, ocr-postprocess `service/README.md`                                    | documented                 |
| D23: unstored inputs named, `stored: false`                               | `docs/paradata_schema.md`, `docs/rocrate_export.md`                                              | documented                 |
| D24: no stored ALTO                                                       | `docs_site/pipelines.md`                                                                         | documented                 |
| D26: lines link to blocks                                                 | `docs/document_schema.md`, `docs_site/pipelines.md`                                              | documented                 |
| D27: the verdict in routing (now `forced`)                                | `docs_site/pipelines.md`                                                                         | documented                 |
| D28: one coordinate space, the displayed page                             | `docs/document_schema.md` ("References and coordinates")                                         | documented                 |
| D29, H15: every page in routing                                           | `docs/document_schema.md`, the workflow pages                                                    | documented                 |
| D30: the docproc schema is ARÚP's                                         | `docs_site/contracts/schemas.md`                                                                 | documented                 |
| D32: cloud fallback off                                                   | `docs_site/pipelines.md`                                                                         | documented                 |
| D33: page categories not sent to the ATR (ask 6)                          | `docs_site/pipelines.md`                                                                         | documented                 |
| D34: the field list with each request                                     | `docs_site/workflows/translator.md`, translator README and `service/README.md`                   | documented                 |
| D35: LINDAT outputs not published                                         | `docs_site/status.md`, `docs_site/pilot.md`, `docs_site/ecosystem/licences.md`                   | documented                 |
| D36: `metadata-en` under the same protection                              | `docs_site/pipelines.md`, `docs_site/workflows/translator.md`                                    | documented                 |
| 11-27 decision 1(c): settings in `config`, files as entries               | `docs/paradata_schema.md`                                                                        | documented                 |
| decision 2(b): SHA-512, the name beside the hash                          | `docs/paradata_schema.md`, `docs/rocrate_export.md`                                              | documented                 |
| decision 3(b): a picture-only page sends the document to the ATR          | `docs_site/pipelines.md`, digital-convert README                                                 | documented                 |
| decision 4(b): forced pages and pages with figures to page-classification | `docs_site/pipelines.md`, `docs_site/ecosystem/document-contract.md`                             | documented                 |
| decision 5: `rendered-pdf` named, not stored                              | `docs_site/pipelines.md`, `docs/paradata_schema.md`                                              | documented                 |
| decision 6(c): `figure` blocks with a box, no `imageRef`                  | `docs_site/pipelines.md`; digital-convert `docs/reference/formats.md`                            | documented                 |
| Ronald 7: a line break per visual line                                    | `docs/document_schema.md`, ocr-postprocess docs                                                  | documented                 |
| Ronald 8: no handwriting type                                             | `docs_site/glossary.md` (fixed this round)                                                       | fixed                      |
| Ronald 9–13                                                               | as D13, D28, D32, decision 6 and the additive rule                                               | documented                 |
| Storage contract: v2 after the cluster run; KeyBERT the default           | `docs_site/status.md` ("once the pilot has proven it"); `docs_site/workflows/keyword-extract.md` | documented                 |
| Q25 risk: rotated or cropped mixed PDFs fail                              | `docs_site/pilot.md` (added this round), ocr-postprocess `service/README.md`                     | fixed                      |

## §6 #67 readiness

| Requirement                                         | State                                                                                                                                 |
|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| R1 seeded baseline, R4 RO-Crate, R6 quality summary | met                                                                                                                                   |
| R5 `keywords`                                       | met; keyword-extract owns it since the split                                                                                          |
| R2 paradata                                         | partial: the translator's default response and nlp-enrich's zip and rescale paths carry no `CreateAction`                             |
| R3 record-only                                      | dropped                                                                                                                               |
| R7 architecture cleanup                             | partial: the decision-model files leave the four images (prepared); keyword-extract's `-llm` image is still built on the release line |

It closes with #77, as decided on 11-12.

## §7 v2.0.1-beta for GLAM users: a checklist

| Item                                                                                      | State                                                                       |
|-------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| Each README's first screen: what it does, inputs and outputs, one example with its result | met (#79 rounds)                                                            |
| Samples are synthetic or public                                                           | met with this round (hub fixtures, translator samples)                      |
| Licences: MIT code; non-commercial models named first                                     | met; the hub gets its `LICENSE` this round                                  |
| `CITATION.cff` with a licence in all seven                                                | met with this round                                                         |
| Images start safely: the batch images print help or need explicit inputs                  | the translator's fixed this round                                           |
| Errors are named, with what to do                                                         | met in each `service/README.md`; keyword-extract's extraction failure added |
| No silent partial output                                                                  | fixed where found this round                                                |
| Release archives without working notes                                                    | `.gitattributes` this round                                                 |
| About texts and topics for discovery                                                      | prepared (`release_trust.py about`); Pavel applies them                     |
| Branch protection, so a release is what was reviewed                                      | prepared; Pavel applies it                                                  |
| Curated release notes                                                                     | drafts in §8                                                                |

## §8 The pull requests of this round, and release-note drafts

| Repository          | PRs (merge order)                                                                                                                          |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| hub                 | #40 release rules · #16 data · #6 licence · #22 DU note · #83 DM note (with #67's logs) · #84 file names, audit, report (last: the DEVLOG) |
| digital-convert     | #5 text repairs · #6 licence holder · #16 · #67 R7 · #22 link · #14 floor · #84 file names (last: the DEVLOG)                              |
| ocr-postprocess     | #84 fail-fast and file names · #14 tables and passages · atrium-project#16 · #67 R7 · atrium-project#14 floor (last: the DEVLOG)           |
| page-classification | #84 · #16 · #67 R7 · #14 (last: the DEVLOG)                                                                                                |
| nlp-enrich          | #84 · #16 · #14 (last: the DEVLOG)                                                                                                         |
| keyword-extract     | #84 fail-fast and file names · #16 · #67 R7 · #14 (last: the DEVLOG)                                                                       |
| translator          | #16 samples · #84 defaults, XPaths, file names (last: the DEVLOG)                                                                          |

The hub's #84 PR merges before the tools' #84 PRs, followed by `v1` moving and the tools re-pinning.

Release-note drafts (each above the generated part):

- **digital-convert v2.0.1-beta.** Born-digital text reads cleaner: a letter painted twice (text shadows, fake bold)
  is read once, letter-spaced captions are joined into words, and tables without rules are read row by row. Paradata
  file names cannot collide. The licence holder is UFAL. The decision-model files are no longer in the image.
- **ocr-postprocess v2.0.1-beta.** A table that arrives without a cell grid is read from its HTML or pipe-table
  markup, one line per row. The record's `content.text` keeps passages apart (a blank line between blocks and pages).
  A block without a reading order fails the build by name. `/build_record` answers 422, not 500, for a content limit
  or a seed the schema refuses. The batch run fails when a record it was asked for was not written. Paradata file
  names cannot collide.
- **page-classification v2.0.1-beta.** Paradata file names cannot collide; the decision-model files are no longer in
  the image.
- **nlp-enrich v2.0.1-beta.** Paradata file names cannot collide, for the stages' files and their state file alike.
- **keyword-extract v2.0.1-beta.** A YAKE or KeyBERT error now fails the request (500) or the batch documents,
  instead of returning an empty keyword list. Paradata file names cannot collide. The decision-model files are no
  longer in the image.
- **translator v2.0.1-beta.** The samples are invented records and a synthetic ALTO page, translated through LINDAT.
  An XPath that cannot be evaluated is refused before anything is translated (exit 2; 422 `invalid_xpaths`). The
  image prints its help unless it is given a run. Paradata file names cannot collide.

## §9 Checks run for this round

| Repository          | Suite (`-m "not slow"`) | Coverage (floor)                                          | Also                                                                             |
|---------------------|-------------------------|-----------------------------------------------------------|----------------------------------------------------------------------------------|
| hub                 | 1010 passed, 52 skipped | —                                                         | `mkdocs build --strict`; `docs_check.py` (all seven)                             |
| digital-convert     | 1105 passed, 7 skipped  | 75.09 % (70)                                              | `image_closure.py`                                                               |
| ocr-postprocess     | 2419 passed, 16 skipped | 78.69 % (70)                                              | `image_closure.py`; the rebuilt `CTX000000001`–`3` records pass the hub's checks |
| page-classification | 928 passed, 18 skipped  | 68.82 % here without torch; 73.05 % in CI (70)            | `image_closure.py`                                                               |
| nlp-enrich          | 1095 passed, 17 skipped | 83.56 % (70)                                              |                                                                                  |
| keyword-extract     | 1044 passed, 8 skipped  | 70.50 % here without KeyBERT's models; 77.04 % in CI (70) | `image_closure.py`                                                               |
| translator          | 1191 passed, 4 skipped  | 85.74 % (81)                                              | the regenerated records valid against AMČR 2.2                                   |

ruff check and format are clean on every changed file. Not run here: Docker builds and the E2E lanes (no Docker
daemon); they run on the PRs.
