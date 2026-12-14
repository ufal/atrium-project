---
title: digital-convert workflow
nav_order: 19
status: published
round: 9
issue: 57
repo: atrium-digital-convert
role: workflow
authored: true
---

# Reading born-digital documents into their layout, without OCR

*The digital-convert workflow.* Tool: [atrium-digital-convert](https://github.com/ufal/atrium-digital-convert).
The tool was part of **llm-enrich** until 1 October 2026; it continues in a new repository under its own name, and
the keyword extraction that llm-enrich also did moved to [keyword-extract](keyword-extract.md).

## Purpose

A PDF, a word-processor file or a spreadsheet that was never printed and scanned already carries its text; running
OCR on it would only add errors. This workflow reads such a file directly and writes its layout as docproc
(`atr/docproc-json`), the format the ATR, AIS CR's text-recognition service, writes for scanned pages: the pages,
the blocks in reading order with their lines (with their boxes, in a PDF or an office document), the headings,
running headers and footers, footnotes and tables. It also checks the text layer of every page. A page whose layer
is missing, does not decode to readable text or comes from an earlier OCR run is routed `atr`, with a reason; so is
an office document's page with no text of its own (none outside its header and footer) that shows a picture, such
as a pasted scan. The pipeline forces those pages to the ATR. No document is refused for its pages. The docproc is
docproc 1.1, the draft in [ARUP-CAS/aiscr-docs-pipeline#21](https://github.com/ARUP-CAS/aiscr-docs-pipeline/pull/21),
pending [#22](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/22).
[ocr-postprocess](ocr-postprocess.md) builds the ATRIUM document record from the docproc.

## At a glance

|                        |                                                                                                                                                                                                                                                                                                                                                                                                           |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **In**                 | PDF, office documents (DOCX, DOC, ODT, RTF) read as their own text on the pages of a LibreOffice rendering, and, without pages to render, spreadsheets (ODS, XLSX, XLS) and text files (TXT, CSV, TSV, JSON), recognised by their content, not their extension; images go to the ATR instead; optionally AMČR's seed of the record (the document's identifier and the checksum of its original)           |
| **Out**                | the docproc (JSON), with a verdict on every page's text layer, the route of every page and a `figure` block for every picture, chart or drawing; an office document's rendered PDF when the ATR or page-classification reads it, not stored (the paradata name it by its SHA-512); on request, the document as annotated Markdown; the run's paradata (JSON)                                              |
| **Runs as**            | an HTTP service, `api-digital` (image `-api`: `POST /reformat`), a command-line tool (`api_util/digital_to_json.py`, image `-digital`) and an [Agent Skill](../agent-skills.md)                                                                                                                                                                                                                           |
| **Compute**            | CPU, no GPU; memory follows the text a document holds, not its file size                                                                                                                                                                                                                                                                                                                                  |
| **Network**            | none                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Code licence**       | MIT                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Component licences** | permissively licensed libraries; LibreOffice, which converts DOC and XLS and renders office documents, is listed. Each run lists the components it used, each with its own licence or terms. No licence of an output is computed: [Licences and paradata](../ecosystem/licences.md)                                                                                                                       |
| **Record**             | SSH Open Marketplace tool [`jGxgQI`](https://marketplace.sshopencloud.eu/tool-or-service/jGxgQI)                                                                                                                                                                                                                                                                                                          |

## Steps

| # | Step                   | What happens                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | In → out                    | Activity   |
|---|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|------------|
| 1 | Read the file          | When an AMČR seed is sent, its `source.sha512` is checked against the file's bytes first, and a mismatch is refused. The type is recognised from the content, and decides the workflow. Visual: a light engine reads a PDF on its own pages, and an office document as its own text placed on the pages of a LibreOffice rendering. Textual: a spreadsheet keeps every non-empty cell as the sheet displays it, and a text file its lines.                                                                                                                                                                                                                     | file → pages, blocks, lines | Converting |
| 2 | Check the text layer   | Every page's text layer is tested: `digital` (it decodes), `garbled` (it does not), `ocr` (an earlier OCR run), `none` (no text) or `blank` (nothing on the rendered page). A PDF page that is neither `digital` nor `blank` is routed `atr`, with a reason code (`no_text_layer`, `suspected_ocr_layer`, `undecodable_text`, `lost_letters`, …); an office page only by the PDF rule: no text of its own (none outside its header and footer) and a picture. A line that does not decode keeps the flag `decode:garbled` (`decode:inverted` for mirrored text): a verdict on its characters, apart from the line quality ocr-postprocess scores.              | pages → verdicts            | Analyzing  |
| 3 | Write the docproc      | Pages, blocks with their lines and boxes, headings, tables as cell grids, and every page of the original once in `metadata.routing` (`pageCount` of them): its route (`digital-convert`, `atr` or `empty`), its `text_layer_verdict`, `forced: false` and the reason; a picture, chart or drawing is a `figure` block with its box, its labels a `figure-text` block, a caption a `caption` block linked to it. A page routed `atr` or `empty` is left out of `pages[]`: only the ATR's page of an `atr` page is ever stored. The docproc is validated against its schema; one that fails is never returned, and a limit that would cut content fails the job. | → docproc (JSON), paradata  | Converting |
| 4 | Render, when asked for | The document is turned into annotated Markdown, page by page in reading order, with the layout carried in HTML comments: the one form in which a document is given to a language model, as in keyword-extract's whole-document runs.                                                                                                                                                                                                                                                                                                                                                                                                                           | → Markdown                  | Converting |

## What you get

The docproc: for every page it reads, its size and its blocks in reading order with their lines and boxes; for
every page of the original, its route, its text-layer verdict and the reason in `metadata.routing`. When no page
needs the ATR, this docproc is the one stored for the document. When a page needs it, the pipeline forces that page
to the ATR and assembles the stored docproc one source per page: the ATR's pages for the forced ones, this
docproc's pages for the others; this one is then an intermediate, not stored. An office document's text is what the file holds, read in
full; one of its pages needs the ATR by the PDF rule, when it has no text of its own (none outside its header and
footer) and shows a picture, such as a pasted scan, and the ATR then reads that page as it reads a PDF page. A
picture, chart or drawing is a `figure` block with its box and nothing of the picture; with the forced pages, the
pages with `figure` blocks are the ones page-classification reads. In a PDF a plan, map or chart drawn as vectors
is a figure too (ARÚP's answer of 8 December); its labels are the figure's text, a `text` block with
`readingOrderRole: figure-text` whose `parent` is the figure. When the ATR or page-classification reads an office document, its rendered PDF comes with
it; it is not stored, and every office document's paradata name it by its SHA-512, because its pages are the ones
the docproc's page numbers and boxes refer to.

A command-line run writes `<doc_id>.docproc.json` into `--out-dir`, `<doc_id>.md` with `--markdown`, the rendered
PDF of an office document with `--rendered-out`, and a paradata file into `--paradata-dir`. `POST /reformat` answers
with the docproc, the Markdown when asked for, an office document's rendered PDF in base64 (`rendered_pdf`), the
paradata and the limits applied. Every field of the docproc is described in the tool's
[formats reference](https://github.com/ufal/atrium-digital-convert/blob/test/docs/reference/formats.md); how to run
the service on a cluster is in the hub's
[Kubernetes runbook](https://github.com/ufal/atrium-project/blob/main/docs/k8s_acceptance_runbook.md).

## Limits

* An unruled table of two columns is read by column, since it cannot be told from two page columns of short lines;
  footnotes are not marked. Unruled tables of three or more columns, letter-spaced captions and doubled letters
  are repaired.
* An office document's pages are LibreOffice's, which can break pages differently from Word; the docproc and the
  rendered PDF use the same pages.
* Text inside a picture on an office page that has text of its own (a photo of a page beside a paragraph, a
  caption under a scan) is not read: the page keeps its text, and its `figure` block puts it among the pages for
  page-classification.
* Spreadsheets and text files have no geometry: their pages and lines have no positions.
* The converter was tried on 15 AMČR excavation reports, which showed its defects; there is no accuracy figure.
* Uploads are limited to 250 MB by default (`MAX_UPLOAD_MB`), and a document to 2,000 pages (`MAX_PAGES`). AMČR's
  originals reach about 1.5 GB; above 250 MB, memory, concurrency and timeouts are not yet tested.
* LibreOffice has 120 seconds to convert or render a file (`LIBREOFFICE_TIMEOUT_S`); a slower one fails the job.
  Without LibreOffice, an office document, an XLSX or an XLS fails with `dependency_missing`; the images carry it.
* A repeated ODF cell or row is expanded at most 100 times; a sheet that needs more fails the job rather than
  losing cells. A DOCX table whose rows cannot be read fails the job (`corrupt`) for the same reason; a table in a
  header, footer or note is read cell by cell.
* An XLSX is displayed as a Czech sheet would be (decimal comma, `15.3.2021`), and the paradata name that locale.
  Tracked changes are accepted before rendering in DOCX, DOC and ODT, but not in RTF.
* Whether a PDF page's text is an earlier OCR run is decided by pypdfium2. From 2.0.2-beta (on `test`), without it
  a PDF fails with `dependency_missing`, a PDF it cannot open fails the job, and a page it cannot check goes to the
  ATR with that reason rather than passing as born-digital text.

## Provenance and licence

Every `/reformat` call returns the run's paradata: an RO-Crate `CreateAction` that names the file it read as
`original`, the seed when one was sent, and the docproc it wrote, each by SHA-512; when a page needs the ATR the
docproc is marked as not stored (the pipeline's assemble step then names it as read). From 2.1.0-beta, `/reformat` also takes the document's job crate as `paradata_job` and
returns it with its run added ([the job crate](../contracts/rocrate.md#one-documents-runs-the-job-crate-and-what-is-stored)).
On the command line, `--paradata-dir` writes a paradata file, and with it `ATRIUM_PARADATA_JOB` adds the run to a job crate;
a command line and a service call on the same original are one step, so the later replaces the earlier. The paradata list the
components that ran, each with its licence, as declared in the tool's `para_config.txt`: permissively licensed
libraries only:

| Component                            | Licence             | Used when                                                |
|--------------------------------------|---------------------|----------------------------------------------------------|
| pdfplumber, pdfminer.six             | MIT                 | a PDF                                                    |
| pypdfium2                            | Apache-2.0          | a PDF: page labels, the OCR-layer census, page counts    |
| python-docx                          | MIT                 | a DOCX                                                   |
| lxml                                 | BSD-3-Clause        | a DOCX, ODT, ODS or XLSX                                 |
| text_formats (the shared reader)     | MIT                 | an ODT, ODS, XLSX or RTF, and the text inputs            |
| jsonschema                           | MIT                 | every run: the docproc is validated before it is written |
| LibreOffice                          | MPL 2.0             | a DOC or XLS converted, an office document rendered      |

LibreOffice, which
converts DOC and XLS and renders office documents for their pages, is listed with its version whenever a run uses
it, as a fact; the text stays the document's own. An office document's rendered PDF is named by its SHA-512 as
`rendered-pdf`, not stored (`stored: false`), whenever the docproc is built from it. No licence of an output is computed: the rights in an output follow the source
document ([Licences and paradata](../ecosystem/licences.md)).

The tool owns no block of the [document record](../ecosystem/document-contract.md): it writes docproc, and
ocr-postprocess, the record builder, writes the record from it. Releases before 2.0.0-beta wrote the record themselves; their
records name the converter `digital-convert`, the program id its paradata still use.

## Where it sits

* **The first step of a born-digital document** — [Pipelines → The route through the pipeline](../pipelines.md#the-route-through-the-pipeline)
  and [W2](../pipelines.md#other-workflows). Scans and images go to the ATR instead. The AMČR pipeline calls
  `/reformat`, which calls no other service: the pipeline's orchestrator (Temporal) chains the steps.
* **Mixed documents** — [Pipelines → W3](../pipelines.md#other-workflows). When some pages need the ATR, the
  document goes through the ATR with those pages forced, and page-classification classifies those pages and the
  pages with `figure` blocks beside it; the pipeline stores one docproc, this one's pages for the pages not forced.
* **What follows it.** The record ocr-postprocess builds goes on to [nlp-enrich](nlp-enrich.md) and
  [keyword-extract](keyword-extract.md).
* **Born-digital extraction** step of the AMČR text workflow
  [`0xSpVP`](https://marketplace.sshopencloud.eu/workflow/0xSpVP) (step 6, beside GROBID).
* **The service image** is one of the containerised services —
  [Pipelines → W4](../pipelines.md#w4--containerised-service--api-workflow).
* Also used in [W5](../pipelines.md#w5--agent-skill-workflow) (from a coding agent, on its `agent-skill` branch) and
  [W6](../pipelines.md#w6--e2e-smoke-the-integration-contract) (the end-to-end test: the hub's `e2e-digital-smoke`
  lane runs it).

!!! note "On the `research` branch from 2.1.0-beta"
    These parts left digital-convert's releases and are on its
    [`research` branch](https://github.com/ufal/atrium-digital-convert/tree/research), which has no CI, images or
    releases:

    - **The Docling engine** (`--engine docling`): [`api_util/digital_docling.py`](https://github.com/ufal/atrium-digital-convert/blob/research/api_util/digital_docling.py),
      [`requirements_digital_docling.txt`](https://github.com/ufal/atrium-digital-convert/blob/research/requirements_digital_docling.txt), the `digital-docling` image target
      and compose profile, its licence components and [sample docprocs](https://github.com/ufal/atrium-digital-convert/tree/research/data_samples/docproc/docling).
    - **The direct Markdown converters** with their Tesseract fallback: [`api_util/pdf_to_md.py`](https://github.com/ufal/atrium-digital-convert/blob/research/api_util/pdf_to_md.py),
      [`api_util/docx_to_md.py`](https://github.com/ufal/atrium-digital-convert/blob/research/api_util/docx_to_md.py), [`requirements_docmd.txt`](https://github.com/ufal/atrium-digital-convert/blob/research/requirements_docmd.txt)
      and `doc_to_visual_md.py --legacy` / `--ocr`.
    - **The document-type and decision-model tools** (parked, atrium-project#83):
      [`tools/decide_documents.py`](https://github.com/ufal/atrium-digital-convert/blob/research/tools/decide_documents.py),
      [`tools/build_document_types.py`](https://github.com/ufal/atrium-digital-convert/blob/research/tools/build_document_types.py), `decision_client.py`,
      [`decisions/`](https://github.com/ufal/atrium-digital-convert/tree/research/decisions).
    - **The benchmark tools:** `bench_compare.py`, `eval_metrics.py`, `sample_stratify.py` and the
      [benchmark page](https://github.com/ufal/atrium-digital-convert/blob/research/docs/evaluation/benchmark.md); [`tools/samples_report.py`](https://github.com/ufal/atrium-digital-convert/blob/research/tools/samples_report.py) and
      the Phase 0 probes ([`digital_born/`](https://github.com/ufal/atrium-digital-convert/tree/research/digital_born)).

    `POST /describe` and `--describe`, the per-page assessment, stay in 2.1.0-beta, deprecated (the OpenAPI operation
    says `deprecated: true`), and go at the next major version; `research` keeps them.

## On other platforms

**SSH Open Marketplace.** Tool record [`jGxgQI`](https://marketplace.sshopencloud.eu/tool-or-service/jGxgQI), "Born-digital document converter: PDF and
office files into structured text without OCR" (created 24 October 2026).

**Galaxy sheet.** The Galaxy wrappers were handed to DARIAH for testing; further Galaxy work is parked during the
AMČR pilot. The sheet describes the wrapper as the hub's `galaxy/` folder holds it, at
`2.0.1-beta+galaxy0`.

|                          |                                                                                                                                                                                                                                                                                                                                                         |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Workflow inputs**      | one born-digital file per job — `pdf`, `docx` or `xlsx` (ODT, ODS, RTF, DOC and XLS have no datatype on DARIAH's Galaxy); optionally the AMČR seed or the document's record — `json`, read only: its `doc_id` names the output, and its SHA-512 is checked against the file                                                                             |
| **Parameters**           | whether Markdown is written too (on by default)                                                                                                                                                                                                                                                                                                         |
| **Workflow outputs**     | the docproc — `json`, with a verdict for every page; Markdown — `markdown`; paradata — `json`                                                                                                                                                                                                                                                           |
| **Container**            | `ghcr.io/ufal/atrium-digital-convert-digital:<version>` — the command-line image (`api_util/digital_to_json.py`), light engine and headless LibreOffice; it runs the job script Galaxy hands it (the hub-canonical `container_entrypoint.py`). The Docling image is built locally, and not used here                                                    |
| **Galaxy tool**          | `atrium_digital_convert` `2.0.1-beta+galaxy0`, in the hub's [`galaxy/`](https://github.com/ufal/atrium-project/tree/test/galaxy) folder with the workflow *ATRIUM born-digital documents to keywords*, where ocr-postprocess reads the same documents and builds their records; for DARIAH's test Galaxy (<https://galaxy.acdh-dev.oeaw.ac.at/galaxy/>) |
| **Compute**              | CPU                                                                                                                                                                                                                                                                                                                                                     |
| **Network**              | none: no models                                                                                                                                                                                                                                                                                                                                         |
| **Test data**            | four of the PDF and DOCX files `tests/fixtures/digital/make_fixtures.py` generates with the standard library, and an XLSX made the same way, MIT                                                                                                                                                                                                        |
| **Credit**               | the authors in the tool's `CITATION.cff`, with their ORCIDs; licence MIT                                                                                                                                                                                                                                                                                |
| **Closest Galaxy tools** | Galaxy's `markitdown` and `grobid` convert born-digital documents but write no docproc; DARIAH's `atrium_pdf_text_extraction`, on the instance, writes a PDF's text as page-based JSON                                                                                                                                                                  |

## Sources

Read from `ufal/atrium-digital-convert`'s `test` of 6 December 2026, after the research split (pull requests #28 and
#29), which becomes release 2.1.0-beta; the parts on `research` were read from that branch the same day. Before, it
was read at release `v2.0.1-beta` (2026-12-02) with what is marked "from 2.0.2-beta" from its `test` of 3 December.
Earlier readings were of `test` carrying release 2.0.0-beta (2026-11-21), at
`v1.4.0-beta` (2026-10-29), `v1.3.0-beta` (2026-10-26), `v1.2.1-beta` (2026-10-19) and, before the move,
`ufal/atrium-llm-enrich` at `v0.8.0`. The Galaxy sheet (2026-12-02) follows `2.0.1-beta+galaxy0` and the tool's
wrapper in the hub's `galaxy/` folder. This table records **provenance**, not a build instruction.

| Source                                                                                                                        | What was taken from it                                            |
|-------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| `README.md`, `docs/how-it-works.md`, `docs/reference/formats.md`                                                              | purpose, the two workflows, the verdicts, the formats, the routes |
| `service/README.md` §§ Endpoints, Errors, Configuration, Limits, How it works; `service/api.py`                               | the HTTP service and its limits                                   |
| `api_util/digital_to_json.py`, `docproc_writer.py`, `digital_pdf.py`, `digital_text.py`, `digital_legacy.py`, `json_to_md.py` | the reading, the checks, the docproc, the Markdown                |
| `para_config.txt`, `LICENSE`                                                                                                  | the licence components, the code licence                          |
| `.env.example`, `tool_limits.py`                                                                                              | the settings named on this page                                   |
| `CONTRIBUTING.md` § Release History, `CITATION.cff`                                                                           | the releases, the move from llm-enrich                            |
| `tests/fixtures/MANIFEST.json`                                                                                                | test data                                                         |
| `DARIAH-ERIC/atrium-galaxy-tools`; `bgruening/galaxytools`                                                                    | the Galaxy analogues                                              |
