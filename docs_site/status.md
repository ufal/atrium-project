---
title: Status
nav_order: 22
status: partial
issue: 79
---

# Status at a glance

This page is for project managers and coordinators. It says what each tool is ready for, what has been
measured, what is still experimental and what it depends on. It is updated when the pilot's release set
changes; every fact links to the page that holds it.

## The six tools

All six are beta releases. A release's images are scanned before they are published and listed by
digest ([the release gate](operations.md#the-release-gate)). Its API contract is checked against the
previous release's, as each service's runbook describes under "OpenAPI". The table gives the pilot's
starting releases and the current ones: the route of this site, with record schema 2.0, paradata 3.0 and
docproc, came with the 2.0.0-beta releases of 28 November 2026; in the 2.0.1-beta releases of 2 December a failed or
incomplete step fails the job; in the 2.1.0-beta releases the experiments left for each tool's `research` branch; the 2.1.1-beta releases of 21 December carry the fixes the chain runs of 16–18 December found. The
measurements were made on the releases named in each README.

| Tool                | Starting release | Current release | What has been measured                                                        | Experimental or not evaluated                                              | Needs at run time                                            | Limits                                                                                               |
|---------------------|------------------|-----------------|-------------------------------------------------------------------------------|----------------------------------------------------------------------------|--------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| page-classification | `1.12.3-beta`    | `2.1.1-beta`    | 94.6–95.9 % of pages typed right first, on about 4,800 unseen pages per model | born-digital pages; the ensemble's own accuracy                            | nothing outside (models downloaded at first start)           | [README](https://github.com/ufal/atrium-page-classification/blob/test/README.md#limits-and-maturity) |
| ocr-postprocess     | `1.15.3-beta`    | `2.1.1-beta`    | rule changes, on 2,067 hand-labelled lines and over both collections          | a full validation of the five labels; lines not in Czech                   | nothing outside (models downloaded at first start)           | [README](https://github.com/ufal/atrium-ocr-postprocess/blob/test/README.md#limits-and-maturity)     |
| digital-convert     | `1.4.4-beta`     | `2.1.1-beta`    | tried on 15 AMČR excavation reports; no accuracy figure                       | uploads over 250 MB                                                        | nothing outside                                              | [README](https://github.com/ufal/atrium-digital-convert/blob/test/README.md#limits-and-maturity)     |
| nlp-enrich          | `1.3.3-beta`     | `2.1.1-beta`    | nothing yet on archival documents                                             | languages other than Czech                                                 | LINDAT's UDPipe and NameTag, or copies of them               | [README](https://github.com/ufal/atrium-nlp-enrich/blob/test/README.md#limits-and-maturity)          |
| keyword-extract     | `1.6.4-beta`     | `2.1.1-beta`    | nothing yet                                                                   | the vocabulary-based keywords: a research output                           | a language-model service, for vocabulary-based keywords only | [README](https://github.com/ufal/atrium-keyword-extract/blob/test/README.md#limits-and-maturity)     |
| translator          | `1.7.5-beta`     | `2.1.1-beta`    | a small backend comparison, without reference translations                    | translation quality; the self-hosted language-model backend                | LINDAT's translation service, or a model server you run      | [README](https://github.com/ufal/atrium-translator/blob/test/README.md#limits-and-maturity)          |

What each tool does, in plain words, and what a person should check: [For archives](for-archives.md).

## The pilot

| When                           | What                                                                                                                                                                                                                                                                                                                          | Who        |
|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 4 November 2026                | the release set of [#77](https://github.com/ufal/atrium-project/issues/77), the pilot's starting point                                                                                                                                                                                                                        | ÚFAL       |
| 12 November 2026               | ARÚP's output contract: the route, the record and the paradata for the pilot                                                                                                                                                                                                                                                  | ARÚP, ÚFAL |
| 28 November 2026               | the 2.0.0-beta releases of the six tools: the route, record schema 2.0 and paradata 3.0 ([#84](https://github.com/ufal/atrium-project/issues/84))                                                                                                                                                                             | ÚFAL       |
| 30 November – 18 December 2026 | AMČR's pipeline assembled in Docker Compose, step by step ([aiscr-docs-pipeline#15](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/15))                                                                                                                                                                               | AMČR       |
| 2 December 2026                | the 2.0.1-beta releases of the six tools: a failed or incomplete step fails the job ([#84](https://github.com/ufal/atrium-project/issues/84))                                                                                                                                                                                 | ÚFAL       |
| 13 December 2026               | ARÚP's answers on [#84](https://github.com/ufal/atrium-project/issues/84#issuecomment-7677181580): up to three terms a line, physical page numbers, the stored record's bytes, the original's name from the workflow                                                                                                          | ARÚP       |
| December 2026                  | the 2.1.0-beta releases of the six tools: experiments on `research` branches, up to three vocabulary terms a line, paradata merged per distribution, ARÚP's answers of 13 December                                                                                                                                            | ÚFAL       |
| 16 December 2026               | the 15 reports through digital-convert, the open ATR and the assembled chain on the cluster: the rotated and cropped pages checked; the faults it found (NameTag's tokens, a table cell's line break, rotation and UserUnit in digital-convert, the November route's paradata) fixed on `test`                                | ÚFAL       |
| 17 December 2026               | ARÚP's answers on [aiscr-docs-pipeline#22](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/22) and [#84](https://github.com/ufal/atrium-project/issues/84): figure pages not forced in the pilot, the UserUnit applied once in the record, missing boxes declared in docproc 1.1, the assemble step as a shared module | ARÚP       |
| 18 December 2026               | the same run on `test` after the fixes merged: 13 of the 15 reports through the record contract; the two others stop in the ATR, where one page it cannot read fails the whole report; a garbled text layer the ATR reads itself fails the record (control characters)                                                        | ÚFAL       |
| 21 December 2026               | the 2.1.1-beta releases of the six tools: rotated and scaled pages read as shown, docproc 1.1 at `7ce06fc` with the shared assemble step, NameTag in parts, lines XML cannot carry refused; the run for `doc-schema-v2` at their tags                                                                                         | ÚFAL       |
| January 2027                   | about 15 real office reports from ARÚP for digital-convert                                                                                                                                                                                                                                                                    | ARÚP       |
| December 2026 – January 2027   | the AMČR pilot: the chain assembled step by step, each step with the release proven when it joins                                                                                                                                                                                                                             | AMČR       |
| February 2027                  | the move to AMČR's cluster: acceptance there, one result row per service, and the run through the assembled chain that `doc-schema-v2` waits for                                                                                                                                                                              | AMČR, ÚFAL |

The handover, the runbooks and the contacts: [Production pilot](pilot.md).

## What the tools depend on

- **The ATR**, AIS CR's text-recognition service, reads the scanned pages. Under the November agreement a
  document with any page that needs it goes through it whole; under the docproc 1.1 draft the pipeline stores one
  source per page, the ATR's for the forced pages, assembled by the shared `atrium_assemble.py`. ÚFAL has confirmed
  1.1; it waits for the ATR's confirmation
  ([aiscr-docs-pipeline#22](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/22)). ÚFAL's changes to the
  ATR are in review: its own docproc 1.1 and reading only the pages asked for
  ([aiscr-atr#7](https://github.com/ARUP-CAS/aiscr-atr/pull/7)), boxes clipped to the page
  ([#8](https://github.com/ARUP-CAS/aiscr-atr/pull/8)), word order on rotated pages
  ([#9](https://github.com/ARUP-CAS/aiscr-atr/pull/9)).
- **LINDAT's public services** (UDPipe, NameTag, translation) have no service-level agreement. A
  deployment can run its own copies instead. Until their terms are settled
  ([#78](https://github.com/ufal/atrium-project/issues/78)), AMČR does not publish outputs made through
  them: the linguistic layer, the entities, the TEITOK file and the English metadata.
- **The Hugging Face Hub** supplies the models of page-classification, ocr-postprocess and
  keyword-extract when a service first starts. A deployment without internet access supplies them in
  advance.
- **AMČR decides the rights** in the outputs it publishes. Each run lists the components it used, each with
  its own licence or terms; no licence of an output is computed
  ([Licences and paradata](ecosystem/licences.md)).

## Open decisions and deferred work

- **Per-document permission** to send text to an external service: agreed with AMČR, not yet in the tools
  ([Licences and paradata](ecosystem/licences.md#what-may-leave-the-archive)).
- **LINDAT for the pilot**: CU's written permission for AMČR's use, and the terms of the output of the services
  the translator (its default backend) and nlp-enrich (UDPipe, NameTag) call, are still open
  ([#78](https://github.com/ufal/atrium-project/issues/78)).
- **`doc-schema-v2`**, the record schema 2.0 as a published tag, is tagged only once the pilot has proven it
  end to end: after the next releases of the six tools, a complete run through the assembled chain with them
  ([#84](https://github.com/ufal/atrium-project/issues/84), 17 December). Until then the published record schema
  is `doc-schema-v1`.
- **Parked during the AMČR pilot**, not part of the pipeline or the services: decision models
  ([their formats](contracts/schemas.md#decision-model-formats),
  [#83](https://github.com/ufal/atrium-project/issues/83)), Galaxy work beyond the wrappers handed to DARIAH,
  digital-convert's `/describe`, and full-text and ALTO translation as pipeline steps (ALTO translation is on the
  translator's `research` branch from 2.1.0-beta). The record's `forms` block is not parked but removed: record 2.0
  has none.
- **Research branches.** From 2.1.0-beta, each tool's experimental tools, data and documentation are on
  its `research` branch, not in its releases: the decision models, training and optimisation tools, the model
  comparisons and the optional engines and backends ([research branches](https://github.com/ufal/atrium-project/blob/test/docs/release_trust.md#research-branches)).
  Two options stay in the releases, at AMČR's request ([#77](https://github.com/ufal/atrium-project/issues/77)):
  keyword-extract's controlled kind on a model's local weights (`llm_run.py`) and the translator's `ct2` backend, a
  model run inside it; each has an image built locally, not published.
- **The document-understanding benchmark**, which compares off-the-shelf models with these tools, is deferred
  until after the pilot ([#22](https://github.com/ufal/atrium-project/issues/22)).
- **Text inside figures**: the ATR reads a plan or a photo as a figure and returns no text from inside it. ARÚP
  asked how much that loses and whether the ATR can read it
  ([aiscr-docs-pipeline#22](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/22), 17 December). On the
  cluster runs of 16 and 18 December its answers lacked a fifth to a third of the words digital-convert found inside
  figures; its recognizer, given the figures alone, returned a few words each, and repeated itself on 1 in 20. It
  does not change the December pilot.

## Sources

| Source                                                                                                                      | What was taken from it                                      |
|-----------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| the six tools' `README.md`, "Limits and maturity", at the releases in the table                                             | what is measured, what is experimental, what each needs     |
| the six tools' `service/README.md`, "Models and caches"                                                                     | what each service downloads and calls                       |
| [Production pilot](pilot.md); hub issue [#77](https://github.com/ufal/atrium-project/issues/77)                             | the starting releases, the dates, the step-by-step assembly |
| [Operations](operations.md); each `service/README.md`, "OpenAPI"                                                            | the release gate; the API contract check                    |
| [Licences and paradata](ecosystem/licences.md)                                                                              | rights, and the planned per-document permission             |
| hub issues [#22](https://github.com/ufal/atrium-project/issues/22), [#78](https://github.com/ufal/atrium-project/issues/78) | the deferred benchmark; LINDAT's output terms               |
