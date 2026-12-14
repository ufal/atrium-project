---
title: page-classification workflow
nav_order: 15
status: published
round: 9
issue: 57
repo: atrium-page-classification
role: workflow
authored: true
---

# Sorting archive pages for content-specific processing

*The page-classification workflow.* Tool section: [page-classification](https://github.com/ufal/atrium-page-classification/blob/test/README.md).

## Purpose

Archival documents mix typed reports, handwritten notes, printed forms, tables, drawings, maps
and photographs. This workflow looks at every scanned page and assigns it one of eleven
categories that describe what the page holds, so that a collection can be reviewed, searched and
analysed by kind of page. In the AMČR pipeline it classifies the pages that go to the ATR, AIS CR's
text-recognition service, beside the ATR, and the pages with a picture, chart or drawing (`figure` blocks in the
docproc), of a PDF or of an office document (read from its rendered PDF); the caller selects the pages, the run
records them and the rule that selected them, and nothing routes on the category. It works on the page image alone, so the language of the page does not matter.

## At a glance

|                        |                                                                                                                                                                                                                                                                                                                                                       |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **In**                 | page images (PNG, JPEG, TIFF or any format Pillow reads), one file per page, named `<document>-<page>` or `<document>_<page>`; or a PDF, which the command line and the HTTP service both render page by page                                                                                                                                         |
| **Out**                | a table of the top-ranked categories and their scores per page (CSV); optionally a table of all eleven scores; a paradata log (JSON); optionally the ATRIUM document record (JSON). The HTTP service answers in JSON, with the call's provenance                                                                                                      |
| **Runs as**            | a command-line tool (`run.py`); a container image; an HTTP service image; an [Agent Skill](../agent-skills.md)                                                                                                                                                                                                                                        |
| **Compute**            | CPU is enough; a GPU makes large batches faster                                                                                                                                                                                                                                                                                                       |
| **Network**            | fetches the fine-tuned models from the Hugging Face Hub on first use, then works from its cache; or reads models staged once in a folder, offline (`--models-dir`)                                                                                                                                                                                    |
| **Code licence**       | MIT                                                                                                                                                                                                                                                                                                                                                   |
| **Component licences** | the fine-tuned models are CC BY-NC 4.0, like the LINDAT dataset they were trained on (which itself is used only for training and evaluation, on the `research` branch); the service renders PDFs with pypdfium2 (Apache-2.0). These do not by themselves set the rights in the output: [Licences and paradata](../ecosystem/licences.md)              |
| **Record**             | SSH Open Marketplace tool [`RER7Fw`](https://marketplace.sshopencloud.eu/tool-or-service/RER7Fw)                                                                                                                                                                                                                                                      |

## Steps

| #   | Step                    | What happens                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | In → out        | Activity    |
|-----|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|-------------|
| 1   | Prepare the page images | A PDF is rendered to one image per page with pypdfium2 at 300 dpi (`PDF_RENDER_DPI`), by the command line (`-f report.pdf`, or `-ff pdf` for a folder) and the HTTP service alike; `--pages` (`pages`) selects part of it. The bundled converters (`data_scripts/`: pdftoppm on Unix, ImageMagick with Ghostscript on Windows) remain for preparing training pages. Each image is named after its document and page number, `<document>-<page>.png`; the number after the last `-` or `_` becomes the page number in every result. | PDF → PNG, JPEG | Converting  |
| 2   | Choose the model        | One fine-tuned model — a named revision of `ufal/vit-historical-page` — or the five-model ensemble (the default of the command line and the service; `--best`, `version=all`), which averages the scores of revisions `v1.4`–`v5.4`: three Vision Transformers, a RegNetY and an EfficientNetV2. Naming a revision explicitly keeps results reproducible.                                                                                                                                                                          | —               | —           |
| 3   | Classify the pages      | Each image is resized to the model's input size, scored for all eleven categories, and the scores are turned into probabilities. The highest-ranked categories (three by default) are kept with their scores, best first. A single page, a folder or a whole tree can be processed.                                                                                                                                                                                                                                                | PNG, JPEG → CSV | Identifying |
| 4   | Review the results      | The result table gives each page's best category (`CLASS-1`) and its confidence (`SCORE-1`). A low top score with a close second marks a page worth a human look; the all-scores table and, with the ensemble, one vote per model make disagreement visible.                                                                                                                                                                                                                                                                       | CSV → CSV       | —           |
| 5   | Use the categories      | Each category suggests what a page needs to be read (table below). In the AMČR pipeline the category is recorded with the page, and nothing routes on it. Outside the pipeline, a person or a script reading the result table can choose pages for a later processing campaign.                                                                                                                                                                                                                                                    | —               | —           |
| 6   | Record provenance       | Every command-line run writes a paradata log with the tool version, run id, configuration, statistics, skipped files and the components it used; the HTTP service writes no file and returns the same record in its answer. On request the run also writes its block of the ATRIUM document record, which later pipeline stages build on.                                                                                                                                                                                          | → JSON          | —           |

**What each category suggests, for review or a later processing campaign:**

| Category            | Typical next step                                                           |
|---------------------|-----------------------------------------------------------------------------|
| `TEXT_P`, `TEXT_T`  | OCR for printed or typewritten text                                         |
| `TEXT_HW`           | handwritten text recognition (HTR)                                          |
| `TEXT`              | both — the page mixes printed, typed and handwritten text                   |
| `LINE_P`, `LINE_T`  | table or form extraction, with OCR for the cells                            |
| `LINE_HW`           | table or form extraction, with HTR for the cells                            |
| `DRAW`, `PHOTO`     | image extraction; captions, if any, through OCR                             |
| `DRAW_L`, `PHOTO_L` | image extraction plus table extraction for the surrounding layout or legend |

The labels themselves, and how the models were trained, are on the tool's
[Overview](https://github.com/ufal/atrium-page-classification/blob/test/docs/reference/categories.md#definitions).

**Two side workflows** run on the tool's `research` branch, not its releases: training and evaluating a model on
one's own labelled pages ([Pipelines → W8](../pipelines.md#w8--training-and-evaluation-page-classification)), and
turning PDFs into a labelled training set and corrections back into it
([Pipelines → W12](../pipelines.md#w12--annotation-round-trip-page-classifications-half)).

## What you get

* **A category per page** — the Top-N table (`FILE, PAGE, CLASS-1…N, SCORE-1…N`; at `-tn 1`
  also `CATEGORY`, a copy of `CLASS-1`), one row per page, best guess first. The HTTP service gives
  the same per page in JSON.
* **Evidence for review** — the all-scores table, and, with the command-line ensemble, each
  model's own vote.
* **A provenance record** — the paradata log of the run, or the `paradata` of a service answer,
  with each component's licence.
* **A document record** (on request) — `page_categories` maps each page to its label, and every
  page carries its category and confidence, ready for the next stage to build on. A page whose number
  is another page's label in the record is refused (422 `page_label_conflict`; the command line
  writes no record and exits 1), since its category would have no key.

Every column is described in
[Reference → Outputs](https://github.com/ufal/atrium-page-classification/blob/test/docs/reference/outputs.md#the-files-a-run-writes).

## Limits

* **One category per page.** A page that combines, say, a photograph and running text gets the
  category of what dominates; the categories with the `_L` suffix and `TEXT` exist for the
  common mixtures.
* **Neighbouring categories are the hard cases.** Most errors fall between categories that look
  alike, `TEXT` and `TEXT_T` above all.
* **The categories come from one kind of archive.** They were formed from archival documents of
  1920–2020; pages of a very different kind are forced into the nearest category.
* **PDFs are rendered with a different engine.** The training pages were made with pdftoppm; the
  service and the command line use pypdfium2, which is about as close to
  pdftoppm in pixels as PyMuPDF, the engine it replaced. On 2,514 pages of 15 born-digital AMČR
  reports, pypdfium2 and PyMuPDF gave the same top-1 label on 2,509 pages; the other five moved to a
  neighbouring category. The tool's `data_scripts/pdf_rasteriser_comparison.md` holds the
  measurements.
* **A PDF request classifies at most 50 pages.** That is the default of `MAX_PDF_PAGES`; a longer
  PDF is refused (413) before any page is rendered, and the `pages` field classifies part of it
  instead. An upload is at most 10 MB by default (`MAX_UPLOAD_MB`). The command line has no such
  cap.
* **Truncated images are unreadable pages.** The HTTP service refuses a truncated scan (422); the
  command line writes no record for its document and exits 1.
* **The ensemble is all five models or none.** If one of the five fails to load or run, the service
  answers 500 and the command line exits 1 with failed paradata; an average of fewer models
  is never returned. `models_used` lists the five revisions that answered (per page for a PDF).

## Provenance and licence

Each command-line run writes `<run_id>-<8 hex>_page-classification.json`, the paradata log. The HTTP
service writes no file: each answer carries the same record in `paradata`, the call's RO-Crate
`CreateAction`. The paradata lists the components the run actually used, each with its licence,
as declared in the tool's `setup/para_config.txt`:

| Component                   | Licence      | Used when                                                              |
|-----------------------------|--------------|------------------------------------------------------------------------|
| fine-tuned models           | CC BY-NC 4.0 | always                                                                 |
| pypdfium2 (PDFium)          | Apache-2.0   | a PDF is rendered, by the service or the command line                  |

pypdfium2 is licensed Apache-2.0 or BSD-3-Clause. Each run lists the components it used, each with
its own licence or terms. No licence of an output is computed: the rights in an output follow the
source document ([Licences and paradata](../ecosystem/licences.md)).

In the [document record](../ecosystem/document-contract.md) the tool owns the
`page_categories` block and each page's `category` and `category_confidence`, written on the page
rows ocr-postprocess builds.

## Where it sits

* **Beside the ATR** in the AMČR pipeline: it classifies the pages that go to the ATR and the pages with
  `figure` blocks in digital-convert's docproc (the pipeline's route step selects them with
  `atrium_page_selection.select_pages(..., assembled=False)`, and the run's paradata
  state the rule in `parameters.page_selection`), and its categories join the page rows of the record
  ocr-postprocess builds —
  [Pipelines → The route through the pipeline](../pipelines.md#the-route-through-the-pipeline) and
  [W1](../pipelines.md#w1--scanned--ocr-document-pipeline).
* **Page classification** step of the AMČR text workflow
  [`0xSpVP`](https://marketplace.sshopencloud.eu/workflow/0xSpVP).
* Also used in [W4](../pipelines.md#w4--containerised-service--api-workflow) (as a service),
  [W5](../pipelines.md#w5--agent-skill-workflow) (from a coding agent),
  [W6](../pipelines.md#w6--e2e-smoke-the-integration-contract) (the end-to-end test),
  [W8](../pipelines.md#w8--training-and-evaluation-page-classification) and
  [W12](../pipelines.md#w12--annotation-round-trip-page-classifications-half), both on the `research` branch.

!!! note "On the `research` branch from 2.1.0-beta"
    These parts left page-classification's releases and are on its
    [`research` branch](https://github.com/ufal/atrium-page-classification/tree/research), which has no CI, images or
    releases. Inference, the ensemble, the models and the service are unchanged.

    - **Training, evaluation and weight averaging:** `run.py --train`, `--eval`, `--folds*` and `--average` (in
      [`run.py`](https://github.com/ufal/atrium-page-classification/blob/research/run.py) and [`classifier.py`](https://github.com/ufal/atrium-page-classification/blob/research/classifier.py)), the [training page](https://github.com/ufal/atrium-page-classification/blob/research/docs/training.md), the
      [evaluation pages](https://github.com/ufal/atrium-page-classification/tree/research/docs/evaluation), [`result/stats/`](https://github.com/ufal/atrium-page-classification/tree/research/result/stats) and [`result/plots/`](https://github.com/ufal/atrium-page-classification/tree/research/result/plots),
      `result/ARUB_averaged_SHORT.csv`, `result/ARUP_averaged_SHORT.csv` and `model_accuracies_new.csv`. The
      `result/tables/` of the released models stay on `test`.
    - **The YOLO backend** (`--yolo`, Ultralytics, AGPL-3.0): [`yolo_classifier.py`](https://github.com/ufal/atrium-page-classification/blob/research/yolo_classifier.py).
    - **The data-preparation and analysis scripts:** [`data_scripts/`](https://github.com/ufal/atrium-page-classification/tree/research/data_scripts) (the `unix/` and `windows/`
      converters, `compare_pdf_rasterisers.py`, `eval_by_document_overlap.py`, `collect_evaluation.py`,
      `stage_fold_pages.py`), [`supplementary/scripts/`](https://github.com/ufal/atrium-page-classification/tree/research/supplementary/scripts) and the
      [data-preparation page](https://github.com/ufal/atrium-page-classification/blob/research/docs/data-preparation.md). The renderer measurements,
      `data_scripts/pdf_rasteriser_comparison.md`, stay on `test`.
    - **The decision-model experiment** (parked, atrium-project#83): [`decide_pages.py`](https://github.com/ufal/atrium-page-classification/blob/research/decide_pages.py),
      `decision_client.py`, [`decisions/`](https://github.com/ufal/atrium-page-classification/tree/research/decisions) and `data_scripts/degrade_pages.py`.

## On other platforms

**SSH Open Marketplace.** Tool record [`RER7Fw`](https://marketplace.sshopencloud.eu/tool-or-service/RER7Fw).
The model is published on the Hugging Face Hub as
[`ufal/vit-historical-page`](https://huggingface.co/ufal/vit-historical-page), the training data
at LINDAT as [`hdl:20.500.12800/1-6184`](http://hdl.handle.net/20.500.12800/1-6184), and the
method in [arXiv:2507.21114](https://arxiv.org/abs/2507.21114).

**Galaxy sheet.** The Galaxy wrappers were handed to DARIAH for testing; further Galaxy work is parked during the
AMČR pilot. The sheet describes the wrapper as the hub's `galaxy/` folder holds it, at `2.0.1-beta+galaxy0`.

|                               |                                                                                                                                                                                                                                                                                                                                                                   |
|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Workflow inputs**           | a collection of page images — `png`, `jpg`, `tiff` — or a PDF                                                                                                                                                                                                                                                                                                     |
| **Parameters**                | model revision (`v4.4` by default) or the five-model ensemble; how many categories to keep per page (3); for page images, the categories whose pages are routed onward; for a PDF, which pages to classify (empty: every page); whether the all-scores table and the record are written                                                                           |
| **Workflow outputs**          | Top-N table — `csv`; all-scores table — `csv`; votes per model — `csv` (ensemble); paradata — `json`; document record — `json` (a list of them for page images); the pages to route onward — `txt` (element identifiers for *Filter collection*)                                                                                                                  |
| **Container**                 | `ghcr.io/ufal/atrium-page-classification:<version>` — the batch image (`run.py`); it runs the job script Galaxy hands it                                                                                                                                                                                                                                          |
| **Galaxy tool**               | `atrium_page_classification` `2.0.1-beta+galaxy0` and the data manager *ATRIUM page-classification models*, in the hub's [`galaxy/`](https://github.com/ufal/atrium-project/tree/test/galaxy) folder with three workflows (page images; PDFs; classify, OCR and translate scanned pages); for DARIAH's test Galaxy (<https://galaxy.acdh-dev.oeaw.ac.at/galaxy/>) |
| **Compute**                   | CPU; a GPU destination speeds up large collections                                                                                                                                                                                                                                                                                                                |
| **Network or reference data** | the weights staged on the server once (`run.py --hf --models-dir DIR`, a data table) and read offline; the Hugging Face Hub only as a fallback                                                                                                                                                                                                                    |
| **Scanned PDFs**              | rendered by the tool itself with pypdfium2 at 300 dpi (`PDF_RENDER_DPI`); `--pages` selects part of a PDF                                                                                                                                                                                                                                                         |
| **Test data**                 | `small_data_samples/` in the tool repository — labelled page images, one folder per category, under CC BY-NC 4.0 (its `LICENSE`)                                                                                                                                                                                                                                  |
| **Credit**                    | the authors in the tool's `CITATION.cff`, with their ORCIDs; licence MIT                                                                                                                                                                                                                                                                                          |
| **Closest Galaxy tools**      | `image_learner` (image classification with the same model families, built for training); `doclayoutyolo` (a document-image model in its own container); Galaxy's shared `huggingface` data table, for staged model weights                                                                                                                                        |

## Sources

Read from `ufal/atrium-page-classification`'s `test` of 6 December 2026, after the research split (pull request #89),
which becomes release 2.1.0-beta (the default branch **`vit`** catches up through the release pull request); the
parts on `research` were read from that branch the same day. Before, it was read at release `v2.0.1-beta`
(2026-12-02). Earlier readings were of `test` carrying release 2.0.0-beta (2026-11-21), and at `v1.12.0-beta` (2026-10-29), `v1.10.5-beta`
(2026-10-27) and `v1.9.5-beta` (2026-10-19). This table records
**provenance**, not a build instruction.
The Galaxy sheet (2026-12-02) follows `2.0.1-beta+galaxy0` and the hub's `galaxy/` folder.

| Source                                                                                                                                                            | What was taken from it                                                                  |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| `README.md` §§ Inputs and outputs, Quick start, How it works, Where it fits in ATRIUM, Limits and maturity                                                        | purpose, the category criteria, the step order, the converters                          |
| `run.py`, `page_inputs.py`, `model_registry.py`, `utils.py`, `setup/config.txt`                                                                                   | the classification steps, file naming, the ensemble, truncated scans                    |
| `service/api.py`, `service/pdf_render.py`, `service/inference.py`, `service/requirements.txt`                                                                     | the PDF route, its rendering library and limits; a truncated upload; a reduced ensemble |
| `service/README.md` (at `v1.12.0-beta`) §§ API Usage, Limits, Errors                                                                                              | the `pages` field, the limits and their settings, the call's `paradata`                 |
| `classifier.py` (`load_from_hub`), `atrium_paradata.py`, `atrium_rocrate.py` (`create_action`)                                                                    | Hub-loaded models on the device; the paradata log and its service form                  |
| `setup/para_config.txt`, `para_licenses.py`                                                                                                                       | the licence components and how they rank                                                |
| `data_scripts/pdf_rasteriser_comparison.md`; on `research`: `data_scripts/unix/pdf2png.sh`, `data_scripts/windows/pdf2png.bat`                                    | the renderers and how far apart they are; the AMČR label run                            |
| `Dockerfile`, `entrypoint.py`, `.dockerignore`                                                                                                                    | the two images and their entry points; no model weights inside                          |
| `small_data_samples/`                                                                                                                                             | test data and its licence                                                               |
| `CITATION.cff`                                                                                                                                                    | credit; the release date                                                                |
| `CONTRIBUTING.md` § Release History (`v1.8.0-beta`–`v1.10.5-beta`), § Branches; the repository's timeline (header); `.github/workflows/release.yml`, `docker.yml` | what changed since the last reading; the release branch                                 |
| the tool's `README.md`, `docs/reference/categories.md`, `docs/reference/outputs.md` (until 2026-10-25 a section of this site)                                     | the category table, the outputs, the licence rule                                       |
| `DARIAH-ERIC/atrium-galaxy-tools`; `usegalaxy-eu/usegalaxy-eu-tools`; `goeckslab/gleam`; `bgruening/galaxytools`                                                  | the Galaxy analogues and conventions (read at `v1.8.0-beta`, not re-read)               |
