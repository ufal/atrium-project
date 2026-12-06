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
is missing, does not decode to readable text or comes from an earlier OCR run is marked `needsAtr`, so that the
whole document goes through the ATR with those pages forced; so is an office document's page with no text of its
own (none outside its header and footer) that shows a picture, such as a pasted scan. No document is refused for its
pages.
[ocr-postprocess](ocr-postprocess.md) builds the ATRIUM document record from the docproc.

## At a glance

|                        |                                                                                                                                                                                                                                                                                                                                                                                                           |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **In**                 | PDF, office documents (DOCX, DOC, ODT, RTF) read as their own text on the pages of a LibreOffice rendering, and, without pages to render, spreadsheets (ODS, XLSX, XLS) and text files (TXT, CSV, TSV, JSON), recognised by their content, not their extension; images go to the ATR instead; optionally AMČR's seed of the record (the document's identifier and the checksum of its original)           |
| **Out**                | the docproc (JSON), with a verdict on every page's text layer, the route of every page and a `figure` block for every picture, chart or drawing; an office document's rendered PDF when the ATR or page-classification reads it, not stored (the paradata name it by its SHA-512); on request, the document as annotated Markdown; the run's paradata (JSON)                                              |
| **Runs as**            | an HTTP service, `api-digital` (image `-api`: `POST /reformat`), a command-line tool (`api_util/digital_to_json.py`, image `-digital`) and an [Agent Skill](../agent-skills.md)                                                                                                                                                                                                                           |
| **Compute**            | CPU, no GPU; memory follows the text a document holds, not its file size; the optional layout-model engine for complex PDFs is a local, opt-in build                                                                                                                                                                                                                                                      |
| **Network**            | none; the optional layout-model engine fetches its models at build time                                                                                                                                                                                                                                                                                                                                   |
| **Code licence**       | MIT                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Component licences** | the default engine uses permissively licensed libraries; the optional layout-model engine adds model weights under Apache-2.0 and CDLA-Permissive-2.0; LibreOffice, which converts DOC and XLS and renders office documents, is listed. Each run lists the components it used, each with its own licence or terms. No licence of an output is computed: [Licences and paradata](../ecosystem/licences.md) |
| **Record**             | SSH Open Marketplace tool [`jGxgQI`](https://marketplace.sshopencloud.eu/tool-or-service/jGxgQI)                                                                                                                                                                                                                                                                                                          |

## Steps

| # | Step                   | What happens                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | In → out                    | Activity   |
|---|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|------------|
| 1 | Read the file          | When an AMČR seed is sent, its `source.sha512` is checked against the file's bytes first, and a mismatch is refused. The type is recognised from the content, and decides the workflow. Visual: a light engine reads a PDF on its own pages, and an office document as its own text placed on the pages of a LibreOffice rendering. Textual: a spreadsheet keeps every non-empty cell as the sheet displays it, and a text file its lines.                                                                       | file → pages, blocks, lines | Converting |
| 2 | Check the text layer   | Every page's text layer is tested: `digital` (it decodes), `garbled` (it does not), `ocr` (an earlier OCR run) or `none` (no text). A PDF page that is not `digital` is `needsAtr`, with a reason; an office page is `needsAtr` only by the PDF rule: no text of its own (none outside its header and footer) and a picture. A line that does not decode keeps the flag `decode:garbled` (`decode:inverted` for mirrored text): a verdict on its characters, apart from the line quality ocr-postprocess scores. | pages → verdicts            | Analyzing  |
| 3 | Write the docproc      | Pages, blocks with their lines and boxes, headings, tables as cell grids, and the route of every page in `metadata.routing`: `text-layer`, `atr` or `empty`; a picture, chart or drawing is a `figure` block with its box. An empty page is routed `empty` and left out of `pages[]`. The docproc is validated against its schema; one that fails is never returned, and a limit that would cut content fails the job.                                                                                           | → docproc (JSON), paradata  | Converting |
| 4 | Render, when asked for | The document is turned into annotated Markdown, page by page in reading order, with the layout carried in HTML comments: the one form in which a document is given to a language model, as in keyword-extract's whole-document runs.                                                                                                                                                                                                                                                                             | → Markdown                  | Converting |

## What you get

The docproc: for every page, its size, its blocks in reading order with their lines and boxes, and its verdict in
`textLayer`; for every page of the original, its route in `metadata.routing`. When no page needs the ATR, this
docproc is the one stored for the document. When a page needs it, the ATR's docproc is the stored one, and this one
is an intermediate that ocr-postprocess merges with it. An office document's text is what the file holds, read in
full; one of its pages needs the ATR by the PDF rule, when it has no text of its own (none outside its header and
footer) and shows a picture, such as a pasted scan, and the ATR then reads that page as it reads a PDF page. A
picture, chart or drawing is a `figure` block with its box and nothing of the picture; with the forced pages, the
pages with `figure` blocks are the ones page-classification reads. In a PDF only raster images are figures; a chart
drawn as vectors is not. When the ATR or page-classification reads an office document, its rendered PDF comes with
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
* The optional layout-model engine (Docling) reads PDF only.
* Whether a PDF page's text is an earlier OCR run is decided by pypdfium2. From 2.0.2-beta (on `test`), without it
  a PDF fails with `dependency_missing`, a PDF it cannot open fails the job, and a page it cannot check goes to the
  ATR with that reason rather than passing as born-digital text.

## Provenance and licence

Every `/reformat` call returns the run's paradata: an RO-Crate `CreateAction` that names the file it read as
`original`, the seed when one was sent, and the docproc it wrote, each by SHA-512; when a page needs the ATR the
docproc is marked as not stored. On the command line, `--paradata-dir` writes a paradata file. The paradata list the
components that ran, each with its licence, as declared in the tool's `para_config.txt`: with the default engine,
permissively licensed libraries only, and the layout-model engine adds only permissive ones:

| Component                            | Licence             | Used when                                                |
|--------------------------------------|---------------------|----------------------------------------------------------|
| pdfplumber, pdfminer.six             | MIT                 | a PDF, with the default engine                           |
| pypdfium2                            | Apache-2.0          | a PDF: page labels, the OCR-layer census, page counts    |
| python-docx                          | MIT                 | a DOCX                                                   |
| lxml                                 | BSD-3-Clause        | a DOCX, ODT, ODS or XLSX                                 |
| text_formats (the shared reader)     | MIT                 | an ODT, ODS, XLSX or RTF, and the text inputs            |
| jsonschema                           | MIT                 | every run: the docproc is validated before it is written |
| LibreOffice                          | MPL 2.0             | a DOC or XLS converted, an office document rendered      |
| Docling, docling-parse               | MIT                 | the layout-model engine                                  |
| docling-layout-heron (model weights) | Apache-2.0          | the layout-model engine                                  |
| TableFormer (model weights)          | CDLA-Permissive-2.0 | the layout-model engine                                  |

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
* **Mixed documents** — [Pipelines → W3](../pipelines.md#other-workflows). When some pages need the ATR, the whole
  document goes through the ATR with those pages forced, and page-classification classifies those pages and the
  pages with `figure` blocks beside it; ocr-postprocess keeps this docproc's exact lines on the other pages.
* **What follows it.** The record ocr-postprocess builds goes on to [nlp-enrich](nlp-enrich.md) and
  [keyword-extract](keyword-extract.md).
* **Born-digital extraction** step of the AMČR text workflow
  [`0xSpVP`](https://marketplace.sshopencloud.eu/workflow/0xSpVP) (step 6, beside GROBID).
* **The service image** is one of the containerised services —
  [Pipelines → W4](../pipelines.md#w4--containerised-service--api-workflow).
* Also used in [W5](../pipelines.md#w5--agent-skill-workflow) (from a coding agent, on its `agent-skill` branch) and
  [W6](../pipelines.md#w6--e2e-smoke-the-integration-contract) (the end-to-end test: the hub's `e2e-digital-smoke`
  lane runs it).

**The `research` branch.** From 2.1.0-beta (on `test`), the born-digital stage converts with the light engine only. The Docling engine, the direct Markdown converters with their Tesseract fallback, the document-type and decision-model tools, the benchmark tools and the Phase 0 probes are on the tool's [`research` branch](https://github.com/ufal/atrium-digital-convert/tree/research), not in its releases. `POST /describe` and `--describe` are deprecated, to be removed at the next major version.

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

Read from `ufal/atrium-digital-convert` at release `v2.0.1-beta` (tagged 2 December 2026), from its last pull
request, on 2026-12-02; what is marked "from 2.0.2-beta" was read from its `test` of 3 December 2026 (the
`v2-beta-d13` pull request). Earlier readings were of `test` carrying release 2.0.0-beta (2026-11-21), at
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
