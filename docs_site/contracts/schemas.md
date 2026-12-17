---
title: Schemas
nav_order: 9
status: published
round: 8
issue: 79
---

# Schemas

This page lists the schemas the ATRIUM tools write and check against, their versions and how they
change, and how to validate a file by hand. It is for integrators. What each field of the record means,
and who writes it, is on [The document contract](../ecosystem/document-contract.md).

## The schema files

| Schema                                      | What it validates                                                      | Version                          | Home                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|---------------------------------------------|------------------------------------------------------------------------|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `atrium_document.schema.json`               | the ATRIUM document record (`atrium/document-json`)                    | `2.0`                            | the hub's `docs/templates/shared/`, copied into every tool                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `atrium_document.schema.doc-schema-v1.json` | records of the published 1.x schema                                    | `1.0`, frozen as `doc-schema-v1` | the same, never edited                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `atrium_vocab.schema.json`                  | the JSON-LD export of the vocabulary registry                          | `1.0`                            | the same                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| the docproc schema                          | the layout that digital-convert and the ATR write (`atr/docproc-json`) | as ARÚP versions it              | ARÚP's contract, kept in the aiscr-docs-pipeline repository under an ARUP-CAS identifier. Version 1.1 is a draft ([ARUP-CAS/aiscr-docs-pipeline#21](https://github.com/ARUP-CAS/aiscr-docs-pipeline/pull/21) at `7ce06fc`, pending [#22](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/22)); digital-convert and ocr-postprocess validate every docproc against their verbatim copies in `schemas/docproc/1.1/`, an input without page geometry included: it declares the missing boxes (`bboxPrecision: absent`) |
| `teitok.xsd`                                | nlp-enrich's TEITOK files (`atr/teitok-xml`)                           | `teitok-2`                       | nlp-enrich's `schemas/teitok/`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

The paradata have no JSON Schema of their own: their format, version 3.0, is defined by the shared
`atrium_paradata.py` and described in the hub's
[`paradata_schema.md`](https://github.com/ufal/atrium-project/blob/main/docs/paradata_schema.md). The
shared files are canonical in the hub and copied byte for byte into every tool, where the `para-drift`
check keeps them identical.

## `atrium_document.schema.json`

The schema of the [document record](../ecosystem/document-contract.md), JSON Schema, version `2.0`. What it
enforces:

- **Identity.** `schema_version`, `record_type` and `doc_id` are required, and so is either `source` or at
  least one content block: a step that ran and wrote nothing is refused.
- **Content only.** The blocks and fields that schema 2.0 removed — `provenance`, `assembled`,
  `derived_from`, `regenerable`, `forms`, `tables`, `content.reading_order`, the line styles and the page
  verdicts — are refused by name.
- **Unknown blocks pass.** The top level and most blocks allow additional properties, by design: a step
  must carry blocks it does not recognise forward untouched.
- **One line key.** A line is named by `page` and `line`; when the record has `lines[]`, the shared module
  checks that every entity and every `enrichment` item names a line that exists.

### `page_categories` — written by page-classification

|          |                                                                              |
|----------|------------------------------------------------------------------------------|
| Type     | object; each value a string                                                  |
| Keys     | the record's pages, physical page numbers as strings — `"1"`, `"2"`, …       |
| Values   | a label from the `page-category` scheme — `x-atrium-scheme: "page-category"` |
| `enum`   | **none, on purpose**                                                         |
| Examples | `{"1": "TEXT", "2": "DRAW"}`                                                 |

**`x-atrium-scheme`** is an ATRIUM annotation, not a JSON Schema keyword: validators ignore it, and it
tells a reader which controlled vocabulary the values come from. The line categories carry it too
(`line-category`). A consumer turns a value into its SKOS URI with
`atrium_vocab.concept_uri("page-category", value)` — for `TEXT_HW`,
`https://w3id.org/atrium/page-category/TEXT_HW`. There is no `enum`, because page-classification derives
its label list from its training folders at run time; a naming slip gives an advisory note from the
registry rather than a failed pipeline. See [SKOS & the ATRIUM vocabulary](skos.md).

### Validating a record

Every tool validates the record it writes before writing it. To check one by hand, against the vendored
schema:

```python
import json, jsonschema

schema = json.load(open("atrium_document.schema.json"))
record = json.load(open("CTX000000003.document.json"))
jsonschema.validate(record, schema)  # raises ValidationError on failure
```

or through the shared module, which also applies the version rules below and checks the line references:
`atrium_document.load_document(path)` refuses a newer major version and migrates an older one.

## `atrium_vocab.schema.json`

A structural schema for the **JSON-LD export** of the vocabulary registry (`atrium_vocab.py --jsonld`) — not
for the record. It pins the `@context` prefixes (`skos`, `dct`, `rdfs`, and the source vocabularies),
requires a `registry_version`, and allows three node types in `@graph`: `skos:Concept` (must have
`inScheme`, `prefLabel`, `notation`), `skos:ConceptScheme` (must have a title, description and comment) and
`skos:Collection` (must have a `prefLabel`).

It is vendored into every tool and byte-checked by `para-drift`. See
[SKOS & the ATRIUM vocabulary](skos.md).

## Decision-model formats

Parked during the AMČR pilot: not part of the pipeline or the service. From 2.1.0-beta the decision-model tools and
their formats are on each tool's `research` branch.

A decision model is a language model that chooses among fixed answers instead of writing text. It returns a
probability for every answer it was offered. On their `research` branches, four tools keep offline command lines that
ask one about pages, figures or lines. Each tool keeps the formats in its own `decisions/` folder: `question_set.schema.json` for what
is asked, `answers.schema.json` for what comes back, and examples. Both are JSON Schema 2020-12, and the tool's
tests check its question sets and examples against them. The four follow one layout by convention; no hub file
defines it.

| Tool                | Question sets                                                              | Answers are keyed by                                                                                  | Reference                                                                                                                                                       |
|---------------------|----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| page-classification | `page_category.v1`, `page_processors.v1`, `page_condition.v1`              | an image by its dataset, file name and SHA-512, or a document's page by `page_index`                  | [`decide_pages.py`](https://github.com/ufal/atrium-page-classification/blob/research/docs/reference/cli.md#decision-models-on-page-images-decide_pagespy)       |
| digital-convert     | `document_type.v4`, with a `page`, a `figure` and a `document` view        | the document, its pages by `page_index` and its figures by docproc block id                           | [`tools/decide_documents.py`](https://github.com/ufal/atrium-digital-convert/blob/research/docs/reference/parked.md#document-types-for-decision-models-offline) |
| ocr-postprocess     | `line_quality.v2`, `line_category.v1`                                      | the document, and its lines by `page` and `line`                                                      | [`tools/decide_lines.py`](https://github.com/ufal/atrium-ocr-postprocess/blob/research/docs/usage.md#ask-a-decision-model-about-lines-toolsdecide_linespy)      |
| keyword-extract     | `vocabulary_descent.v1`, written by `dm_run.py --dump-tree`, not committed | the document, and its lines by `page` and `line`; the line mode that will write them is still to come | [`dm_run.py`](https://github.com/ufal/atrium-keyword-extract/blob/research/docs/reference/parked.md#decision-models-offline)                                    |

What the layout fixes:

- **A question set** (`atrium-decision-set/1`) is generated by the tool's code and never edited by hand. It names
  its sources: a vocabulary by URI, a file by path, and a pinned file also by SHA-512. It lists the options with
  their identifiers and holds one view per kind of request. A view keeps the state and the questions exactly as
  sent, with their SHA-512 digest, so any change of wording gives a new digest.
- **An answers document** (`atrium-decisions/1`) holds the answers of one subject, a dataset image or a document,
  to one view. A document is named as its record names it: by `doc_id`, and its original by file name and SHA-512.
  These keys are referenced from record schema 2.0. The answers hold the model's probabilities and nothing else.
- **The run is described apart from the answers.** Its paradata 3.0 hold the model and its revision, the settings,
  the selection rule and every file read or written, by name and SHA-512. Where the model was served, and how long
  the requests took, are in the run's summary. A subject whose requests do not all succeed gets no answers, and the
  run exits with an error.
- **Nothing reaches the record or the docproc.** A result can enter the record only through a change of the record
  schema agreed with AMČR.

The work resumes after the pilot ([atrium-project#83](https://github.com/ufal/atrium-project/issues/83)). What each
tool asks, how the formats line up with record 2.0 and paradata 3.0, and how the answers would be scored:
[the decision-model note](https://github.com/ufal/atrium-project/blob/test/docs/evaluation/decision-models.md).

## Version policy

| Contract            | Version the tools write                                                                                                | On a newer major          | On an older major                                                  |
|---------------------|------------------------------------------------------------------------------------------------------------------------|---------------------------|--------------------------------------------------------------------|
| document record     | `2.0`; the published reference is [`doc-schema-v1`](https://github.com/ufal/atrium-project/releases/tag/doc-schema-v1) | `load_document()` refuses | migrated on read (`1.x → 2.0` drops the removed blocks and fields) |
| paradata            | `3.0`                                                                                                                  | refused                   | migrated on read (`2.x → 3.0` drops the calculated licence)        |
| vocabulary registry | `1.0`                                                                                                                  | —                         | —                                                                  |
| RO-Crate            | `1.2`, with the Process Run Crate profile `0.5`                                                                        | —                         | —                                                                  |

An **additive** change — a new optional field, a new block — does not bump a version. A **breaking** change
bumps the major and ships a `_migrate_X_to_Y()` function. A record missing `schema_version` is read as
`1.0`. Files on disk are never rewritten: migration happens in memory, when a file is read.

**`doc-schema-v2`.** The tools write record schema 2.0. It is published as the tag `doc-schema-v2` once it
has passed the validator, the end-to-end checks and a run through the assembled chain; until then
`doc-schema-v1` is the published reference.

**The freeze.** A record schema's freeze is a tag, one per major: `doc-schema-v1` is commit `544298b`, and it
never moves. Every tool carries the frozen copy, `atrium_document.schema.doc-schema-v1.json`, and a vendored
`tests/test_schema_freeze.py` that pins it by its git blob id. The hub also checks that every record shape the
tools write validates against the current schema. The rule and the procedure for a new major are in the hub's
[`document_schema.md`](https://github.com/ufal/atrium-project/blob/main/docs/document_schema.md#freeze--conformance).

## Sources

This table records **provenance**: what this page was written from, not a build instruction.

| Source                                                                                                                  | What was taken from it                                           |
|-------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| `atrium-project/docs/templates/shared/atrium_document.schema.json` (`test`)                                             | what the record schema enforces, `page_categories`               |
| `atrium-project/docs/templates/shared/atrium_vocab.schema.json`                                                         | the registry schema                                              |
| `atrium-project/docs/templates/shared/test_schema_freeze.py`, tag `doc-schema-v1` (`544298b`)                           | the freeze                                                       |
| `atrium-project/docs/templates/shared/atrium_document.py`, `atrium_paradata.py`, `atrium_vocab.py`, `atrium_rocrate.py` | version constants, the load and migrate behaviour, `concept_uri` |
| `atrium-digital-convert/schemas/docproc/`, `atrium-nlp-enrich/schemas/teitok/` (`test`)                                 | the docproc and TEITOK schemas                                   |
| ARÚP's output contract of 12 November 2026, section 4                                                                   | the home of the docproc schema                                   |
| the `decisions/` folders of page-classification, digital-convert, ocr-postprocess and keyword-extract (`research`)      | the decision-model formats, their question sets and keys         |
