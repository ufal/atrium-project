# Decision models: the third track

> **Status:** parked during the AMČR pilot ([#83](https://github.com/ufal/atrium-project/issues/83); work
> resumes once the pilot is accepted, [#77](https://github.com/ufal/atrium-project/issues/77)). Nothing has been
> run on a model, and nothing reaches the pipeline, a service or an image. Written 2026-11-30 from the four
> tools' `decisions/` folders and command lines on `test`. Since 2.1.0-beta they, with `decision_client.py`, are on
> each tool's `research` branch ([research branches](../release_trust.md#research-branches)).
> **Scope:** what the decision-model track is, how its formats line up with record 2.0 and paradata 3.0, what each
> tool asks, how the answers would be scored, and what waits for the meeting after the pilot. The formats in brief
> are on the [Schemas page](../../docs_site/contracts/schemas.md#decision-model-formats).

## In short

- A decision model chooses among fixed answers and returns a probability for each. It writes no text.
- It is the project's third track, beside the low-resource pipeline and the high-resource route of models that
  write text. It is parked and hidden: run offline from a checkout, never from an image or a service.
- Four tools hold an offline command line each; one client, `decision_client.py`, talks to the model server.
- Each tool decides only what its input shows: a document's form from images, the text's quality and contents
  from text. No tool's answers feed another tool's model.
- Question sets and answers share one layout, keyed by record 2.0's keys. The run goes to paradata 3.0. Nothing
  reaches the record, the docproc or a default.
- A go-ahead, the data a model may read and any annotation are ARÚP's decisions, asked through David Novák
  after the pilot.

## What is a decision model?

A decision model reads a *state* (a text, a JSON object, and up to four images) and a set of questions whose
answers are fixed in advance, and returns a probability for every allowed answer in one forward pass. A question
is a choice (2 to 255 options), a score on a scale, or a yes/no. The model never answers off the list, though it
can choose wrongly. It is not trained on our data: it is told a short task, the question and one line per answer.
One request answers up to 64 questions, so it is cheap, and the probabilities show where it is unsure, so a person
or the existing tool can decide those cases.

| Candidate       | Size | Reads                                      | Served by                 |
|-----------------|------|--------------------------------------------|---------------------------|
| Clef            | 27B  | text and images                            | SGLang's `dev-clef` image |
| Clef-Flash      | 9B   | text and images                            | SGLang's `dev-clef` image |
| Strands Decider | 2B   | text; images through an experimental extra | `strands-decider serve`   |

All three are open weights under Apache-2.0 and answer at `POST /v1/systemone`. The plan tries Clef first, then
Clef-Flash, then Strands Decider. Clef needs an environment of its own (torch 2.11, transformers 5.10.2; one H200 in bf16), and
caps a request at 16k tokens and four images, so page scans are downscaled.

## Where does it sit beside the other two tracks?

| Track                       | Models                                                                                                                    | Output                           | Runs                                  | Status                                                            |
|-----------------------------|---------------------------------------------------------------------------------------------------------------------------|----------------------------------|---------------------------------------|-------------------------------------------------------------------|
| Low-resource NLP and vision | rules, the page classifier, FastText, the perplexity scorer, UDPipe, NameTag, KeyBERT and YAKE                            | the record, the docproc, TEITOK  | the six services and their batch CLIs | released; the AMČR pilot runs it                                  |
| High-resource VLM and LLM   | vision-language and language models that transcribe and extract ([#22](https://github.com/ufal/atrium-project/issues/22)) | text: Markdown, JSON             | GPU nodes                             | research after the pilot ([DU note](du-benchmarks-and-models.md)) |
| Decision models             | Clef, Clef-Flash, Strands Decider                                                                                         | probabilities over fixed answers | an offline server, from a checkout    | parked, hidden                                                    |

What the third track could give the other two: second opinions where the rules or the classifier are least sure,
and probabilities that flag a case for a person. It never routes a document, and none of its answers becomes a
record field unless the record schema adopts it with ARÚP's decision.

## What does each tool ask?

| Tool                                                                                   | Sees                                    | Question sets                                                                                                                                                                                                                                                                               | Answers keyed by                                                                                              | Command line                                                                                                                                                    |
|----------------------------------------------------------------------------------------|-----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [page-classification#58](https://github.com/ufal/atrium-page-classification/issues/58) | page images                             | `page_category.v1`: 1 of 11 categories, or 1 of the classifier's top 3 below its threshold. `page_processors.v1`: 7 page elements, yes/no each, and the further processor that matters most. `page_condition.v1`: 15 defects, yes/no each; the text's orientation; three damage scores, 0–4 | a dataset image by dataset, file name and SHA-512, or a document's page by `page_index`                       | [`decide_pages.py`](https://github.com/ufal/atrium-page-classification/blob/research/docs/reference/cli.md#decision-models-on-page-images-decide_pagespy)       |
| [digital-convert#8](https://github.com/ufal/atrium-digital-convert/issues/8)           | rendered pages and figure crops         | `document_type.v4`, generated from keyword-extract's vocabulary build: 32 of AMČR's 41 `dokument_typ` terms in 6 groups, with "unspecified" to abstain. Views: page (group; picture type), figure (picture type), document (group and all 32 types, from the first 4 pages)                 | the document; its pages by `page_index`; its figures by docproc block id                                      | [`tools/decide_documents.py`](https://github.com/ufal/atrium-digital-convert/blob/research/docs/reference/parked.md#document-types-for-decision-models-offline) |
| [ocr-postprocess#10](https://github.com/ufal/atrium-ocr-postprocess/issues/10)         | a line's text, with two lines around it | `line_quality.v2`, every line: a 0–4 score, 10 yes/no signs of damage, yes/no another language. `line_category.v1`, the lines the rules are least sure of (S1–S5): `Clear`, `Noisy`, `Trash` or `Non-text`, in shadow                                                                       | the document; its lines by `page` and `line`                                                                  | [`tools/decide_lines.py`](https://github.com/ufal/atrium-ocr-postprocess/blob/research/docs/usage.md#ask-a-decision-model-about-lines-toolsdecide_linespy)      |
| [keyword-extract#3](https://github.com/ufal/atrium-keyword-extract/issues/3)           | a line's text, with two lines around it | `vocabulary_descent.v1`, written by `dm_run.py --dump-tree`: two gates (is the line content; the geographic gate), then facet, group and terms, with "none of these" at every step. 22 terms that name a kind of record are withheld                                                        | the document; its lines by `page` and `line`; a term by the ids `enrichment.items[].teater_category_ids` uses | [`dm_run.py`](https://github.com/ufal/atrium-keyword-extract/blob/research/docs/reference/parked.md#decision-models-offline)                                    |

Two parts are specified and not coded: page-classification's track 2 (the AMČR picture type of an archive image
and the objects it shows, with Artefact, Material and Feature terms) and keyword-extract's line mode (a beam of 3
at p ≥ 0.2; the outcome is a term, meta-text or unresolved).

## How do the formats line up with record 2.0 and paradata 3.0?

Each tool keeps `decisions/question_set.schema.json` and `decisions/answers.schema.json` (JSON Schema 2020-12)
with examples; the four follow one layout by convention. The checklist below is what keeps the track aligned with
the main functionality:

| Rule                                    | How the four tools meet it                                                                                                                                                                                                                                                                                                                         |
|-----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Questions are reproducible              | a question set (`atrium-decision-set/1`) is generated by the tool's code, never edited by hand, and names its sources: a vocabulary by URI, a file by path, a pinned file also by SHA-512, and another repository's by commit. Each view keeps the questions as sent, with their SHA-512 digest                                                    |
| Answers use record 2.0's keys           | an answers document (`atrium-decisions/1`) names its document by `doc_id` and its original by file name and SHA-512, through `$ref`s into `atrium_document.schema.json` (`doc_id`, `source.filename`, `source.sha512`, `$defs/line_key`); pages by `page_index`, figures by docproc `BlockId`                                                      |
| Content holds no run data               | the answers hold the model's probabilities only; the schemas refuse run data                                                                                                                                                                                                                                                                       |
| Run data go to paradata 3.0             | the model and its revision, the settings and the selection rule in `parameters`; a specified sample in `limits` as `sampled`; every file read or written by name and SHA-512; an office file's rendering as `rendered-pdf` by SHA-512, not stored, as the converter names it (#84 decision 5). The server and the timing stay in the run's summary |
| Fail, never truncate                    | a subject whose requests do not all succeed gets no answers, and the run exits with an error; the client repairs nothing (an answer off the options is `invalid`)                                                                                                                                                                                  |
| Nothing reaches the record or a default | no record field, no docproc change, no default; adopting a result goes through the consolidated schema issue and ARÚP's decision                                                                                                                                                                                                                   |
| Out of the images                       | each tool's `.dockerignore` leaves out its decision files and command line (2026-11-30); the skill branch trims `decisions/` and `tools/`                                                                                                                                                                                                          |
| One client                              | `decision_client.py` lives in page-classification; the three other copies are pinned by SHA-256 (`tests/test_vendored_decision_parity.py`), all on `research`                                                                                                                                                                                      |

Checked on 2026-11-30: the DM tests pass in all four tools (page-classification 128, digital-convert 57,
ocr-postprocess and keyword-extract all), and the `$ref`s resolve against the vendored record schema 2.0. A change
to one of those keys in the record schema breaks these tests at the pin bump, so the answers schemas follow in the
same change.

## How would the answers be scored?

| Tool                | Gold                                                                                                                                                                                           | Reported                                                                                                                                                                        |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| page-classification | the published dataset's labels (fold 1, dev pages first, test pages once the questions are frozen); clean pages against their degraded copies (`data_scripts/degrade_pages.py`, on `research`) | accuracy and confusions; for the second opinion, pages fixed against pages broken; calibration; time per page                                                                   |
| digital-convert     | each sample document's catalogue type; labelled pages if ARÚP decides to annotate                                                                                                              | accuracy and macro-F1 per view, confusions by group, group–type contradictions (counted without gold), the share of abstentions, time per request                               |
| ocr-postprocess     | the 2,067 hand-labelled gold lines, test half                                                                                                                                                  | per selection tag: lines fixed and broken, `Trash` recall, calibration; the 0–4 score against the rules' score; the signs of damage as agreement with the rule detectors        |
| keyword-extract     | keyword-extract#2's workbook of 2,172 lines, none labelled yet                                                                                                                                 | with `score_categories.py` beside R3: the unresolved share, where the descent stops, requests and time per line, the beam and context ablations; scores per facet once labelled |

Calibration means that answers given at 90 % are right about 9 times in 10. Any adoption in ocr-postprocess is
measured first with `tools/corpus_change.py`.

## What has run, and what waits?

- **Run:** nothing. page-classification's first job (`supplementary/scripts/decide_brief_job.sh`: 20 fold-1
  development pages per category, the category asked both ways, content and condition in one request) is
  prepared and waits for the go-ahead.
- **For the meeting after the pilot**, from #83: the go-ahead and which data may go to which server; whether
  `dokument_typ` (32 of 41 terms) is the right list and catalogue types can serve as gold; whether to annotate and
  who does it; whether decision models join keyword-extract#2's gold comparison. The children add their wording
  questions (the picture types and facets of track 2; one sentence per line category; the facet and group
  descriptions).
- **Each child ends** with a recommendation: stop, keep as research, or open a follow-up issue.

## Keeping the track aligned

While the track is parked, it follows the main functionality instead of shaping it:

- When record 2.0 changes `doc_id`, `source.*`, `page_index` or the line key, or the docproc changes its block ids,
  the four answers schemas and command lines change in the same release.
- When the inputs change (the docproc's figure blocks, the record's lines), the command lines that read them
  follow, and their tests use the tools' own fixtures.
- A change to `decision_client.py` goes to page-classification first and is then re-vendored.
- The command lines log through the shared `atrium_paradata.py`, so paradata changes reach them with the pin bump.
- Nothing is extended into a service, an image or a default before the meeting after the pilot.
