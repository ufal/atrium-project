# ATRIUM cross-repo state — 30 November 2026: preparing v2.0.1-beta

> _Written 2026-11-30 against the seven `test` heads (hub `9ffd42a`, digital-convert `a3c619f`, ocr-postprocess
> `c6a47e2`, page-classification `f5168cd`, nlp-enrich `75f6239`, keyword-extract `ec87286`, translator `e5e1b21`)
> and the local changes of this round, which are not pushed. Previous snapshot:
> [`project_state_2811.md`](project_state_2811.md). §0 and §8 updated 2026-12-02 for round 5._

## §0 In short

- **Update 2 December.** Round 4 merged into `test` on 12-01 (hub #98, then the six tool PRs with the 2.0.1-beta
  bump). A fifth round folds in what was planned for 2.1.0: the fail-fast fixes (D13), the paradata and CI items
  and the GLAM docs (§8). The tag stayed `v2.0.1-beta`: all six tools were tagged and released on 2 December, after
  hub #99 merged. Items waiting on David Novák or on a paradata 3.x decision (#84) stay out.
- **Update 3 December.** What round 5 left open under D13, and the AMČR text left in two repositories (#16), is
  closed by a sixth round: one pull request per repository from `v2-beta-d13` into `test` (§8). No version bump;
  the next tag, `v2.0.2-beta`, comes with the next batch, each CONTRIBUTING carrying an unreleased row until then.
- **Update 3 December, later.** Round 6 merged. The six `agent-skill` branches are synced to the merged `test`
  heads (one `agent-skill-v2-beta-d13` pull request each; `docs/decisions/agent-skills.md` § The sync of
  3 December 2026); the hub records it with a `skill_ify.py` mode fix (§8).
- The six tools were released as `v2.0.0-beta` on 11-28. The post-release fixes (`v2-beta-post`) and the
  decision-model alignment merged on 11-29.
- Round 4 prepared `v2.0.1-beta`: one pull request per repository from `v2-beta-fix` into `test`, each naming
  every issue it touches (§8), merged on 12-01.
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
| hub #16 ARÚP/B data      | real fixtures and the translator's real records removed; the contact list kept       | the two attachments; the id-only list                      | David Novák                                  |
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

| Repository          | Pull request (into `test`)                                          | Issues                                                |
|---------------------|---------------------------------------------------------------------|-------------------------------------------------------|
| hub                 | [#98](https://github.com/ufal/atrium-project/pull/98)               | #40, #79, #16, #20, #6, #22, #83, #67, #84, #14       |
| digital-convert     | [#22](https://github.com/ufal/atrium-digital-convert/pull/22)       | #5; atrium-project #6, #16, #22, #67, #83, #84, #14   |
| ocr-postprocess     | [#23](https://github.com/ufal/atrium-ocr-postprocess/pull/23)       | #14, #4; atrium-project #84, #16, #67, #83, #14       |
| page-classification | [#83](https://github.com/ufal/atrium-page-classification/pull/83)   | atrium-project #84, #16, #67, #83, #14                |
| nlp-enrich          | [#53](https://github.com/ufal/atrium-nlp-enrich/pull/53)            | atrium-project #84, #16, #14                          |
| keyword-extract     | [#14](https://github.com/ufal/atrium-keyword-extract/pull/14)       | atrium-project #84, #16, #67, #83, #14                |
| translator          | [#70](https://github.com/ufal/atrium-translator/pull/70)            | atrium-project #16, #20, #84                          |

The hub's PR merges first, once green; then `v1` moves and each tool re-pins on its branch, so its drift check goes
green before it merges.

**Round 5 (2 December):** one pull request per repository into `test` (`v2-beta-next`; the translator's
`v2-next-beta`), and the translator skill's re-sync into `agent-skill`. The six tools merged first, then the hub's
#99, then the six tags the same day; both E2E lanes passed on `:test` after the tags.

| Repository               | Issues                                         |
|--------------------------|------------------------------------------------|
| hub                      | #40, #79, #6, #67, #66                         |
| digital-convert          | atrium-project #84, #6, #79, #14               |
| ocr-postprocess          | atrium-project #84, #6, #79, #14, #66          |
| page-classification      | atrium-project #84, #79, #14                   |
| nlp-enrich               | atrium-project #84, #67, #14                   |
| keyword-extract          | atrium-project #84, #67, #6, #79, #14          |
| translator               | atrium-project #84, #16, #14                   |
| translator `agent-skill` | atrium-project #16                             |

**Round 6 (3 December, `v2-beta-d13`):** the gaps round 5's pull requests listed as open, decided with the user on
12-02. Nothing canonical changes, so `v1` does not move.

| Repository          | What fails now instead of passing                                                   | Issues                  |
|---------------------|-------------------------------------------------------------------------------------|-------------------------|
| hub                 | the site follows the six (translator, nlp-enrich, digital-convert, ocr-postprocess) | #84, #16                |
| digital-convert     | the OCR-layer census: no pypdfium2, a PDF it cannot open; an unchecked page → ATR   | atrium-project #84      |
| ocr-postprocess     | a crashed stage, an extractor without pages; the run summary of an aborted run      | atrium-project #84, #16 |
| page-classification | `--chunk` writes the records once, after the last chunk                             | atrium-project #84      |
| nlp-enrich          | a box more than 1 unit off its page; text below 90 % aligned to the layout          | atrium-project #84      |
| keyword-extract     | a `.txt` or `.csv` that is not UTF-8                                                | atrium-project #84      |
| translator          | an ALTO line placed by word count without `--fast-align`; an OAI-PMH error answer   | atrium-project #84, #16 |

ocr-postprocess's calibration lines and the translator's URL list are invented (#16); the id-only gold sidecars stay
on David Novák's list.

**The skill sync (3 December, after round 6):** one `agent-skill-v2-beta-d13` → `agent-skill` pull request per tool,
derived from the merged `test` with `skill_ify.py`, and a hub pull request (`agent-skill-d13`) with the record, the
site's skill table and `skill_ify.py apply` keeping each path's own mode. Checked: `skill_drift_check.py` 6/6,
`skill_ify.py plan` empty, the reusable workflow's steps 1–4b replayed live.

Release-note drafts for both rounds (each above the generated part):

- **digital-convert v2.0.1-beta.** Born-digital text reads cleaner: a letter painted twice (text shadows, fake bold)
  is read once, letter-spaced captions are joined into words, and tables without rules are read row by row. A DOCX
  table that cannot be read fails the conversion (`corrupt`) instead of passing as empty, and tables in headers,
  footers and notes are read. A PDF page whose only text is its running header or footer, and whose images cannot be
  measured, goes to the ATR. Paradata file names cannot collide. The licence holder is UFAL, and
  `docs/reference/licences.md` lists the components' licences. The decision-model files are no longer in the image.
- **ocr-postprocess v2.0.1-beta.** A table that arrives without a cell grid is read from its HTML or pipe-table
  markup, one line per row. The record's `content.text` keeps passages apart. A block without a reading order fails
  the build by name, and `/build_record` answers 422, not 500, for a content limit or a seed the schema refuses. The
  batch now fails as the service does: a file, page or line that cannot be read or scored whole fails its stage, and
  so does a read that recovered broken XML or dropped characters, on `/process` too. Strict reading is the only
  behaviour (`--strict` and `--no-strict` are gone). Paradata files and run summaries cannot collide.
- **page-classification v2.0.1-beta.** A page whose number is another page's label in the record is refused (422
  `page_label_conflict`; exit 1) instead of losing its category. A run that exits non-zero records `failed` in its
  paradata. Paradata file names cannot collide; the decision-model files are no longer in the image.
- **nlp-enrich v2.0.1-beta.** A failed or incomplete step fails the document: an empty UDPipe answer, NameTag tags
  that do not match the words, a TEITOK that cannot be written, a layout that cannot be carried in full (exit 5;
  422). An upload that is not UTF-8 is refused. The TEITOK tools record what they did: the ZIP answer, `/rescale`,
  `/project_record` and `fix_teitok_bboxes.py` carry a CreateAction. Paradata files and run summaries cannot collide.
- **keyword-extract v2.0.1-beta.** The default kind is `statistical` (KeyBERT), and `kind=both` answers 501 while the
  controlled kind is not ready, so no record is written with a block missing. A YAKE or KeyBERT error, a repaired
  language-model answer that dropped items and a configured vocabulary that cannot be consulted fail the document.
  The `-llm` image is no longer released; compose builds it locally. `data_samples/README.md` gives each part's
  licence (the vocabularies are CC0 1.0). Paradata file names cannot collide; the decision-model files are no longer
  in the image.
- **translator v2.0.1-beta.** The samples are invented records and a synthetic ALTO page, translated through LINDAT
  and the ct2 backend, and every output matches its paradata SHA-512. An XPath that cannot be evaluated is refused
  before anything is translated (exit 1; 422 `invalid_xpaths`). A URL that cannot be downloaded fails the run (exit
  3), and a vocabulary that cannot be read in full is refused. The image prints its help unless it is given a run.
  Paradata file names cannot collide.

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
