---
title: Production pilot
nav_order: 12
status: partial
issue: 77
---

# Production pilot

AMČR colleagues run the six ATRIUM services themselves in the AMČR pilot, from December 2026 to January
2027. This page is where the handover starts: which images, which runbook for each, what to watch for,
and whom to ask. It follows the handover rules of the
[acceptance runbook](https://github.com/ufal/atrium-project/blob/main/docs/k8s_acceptance_runbook.md#handover-rules).
What each service does with the documents, in plain words: [For archives](for-archives.md). What is
measured and what is experimental: [Status](status.md).

## The six services

The pilot is assembled step by step: each step joins the chain with the release that is proven when it is
put together, which may be newer than the ones below. The release set agreed in
[#77](https://github.com/ufal/atrium-project/issues/77) is the starting point. The route these pages
describe, with record schema 2.0, paradata 3.0 and docproc, came with the 2.0.0-beta releases of 28 November
2026. The current release below, 2.0.1-beta of 2 December 2026, fails a job on any failed or incomplete step;
AMČR chooses when each step moves to it. Each tool's command line and service give the same results from
the same input; what still differs, and why, is in one table in each tool's `docs/usage.md`.

The digest of each `-api` image is entered here when its step joins the chain; `latest` and `test` are never
the baseline. Acceptance on AMČR's cluster is separate (below).

| Step                                             | Image                                         | Starting release | Current release | Digest | Runbook                                                                                                    | Issues                                                               |
|--------------------------------------------------|-----------------------------------------------|------------------|-----------------|--------|------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| born-digital files → docproc, a verdict per page | `ghcr.io/ufal/atrium-digital-convert-api`     | `1.4.4-beta`     | `2.0.1-beta`    | —      | [service/README.md](https://github.com/ufal/atrium-digital-convert/blob/v2.0.1-beta/service/README.md)     | [tracker](https://github.com/ufal/atrium-digital-convert/issues)     |
| page categories, beside the ATR                  | `ghcr.io/ufal/atrium-page-classification-api` | `1.12.3-beta`    | `2.0.1-beta`    | —      | [service/README.md](https://github.com/ufal/atrium-page-classification/blob/v2.0.1-beta/service/README.md) | [tracker](https://github.com/ufal/atrium-page-classification/issues) |
| the record, every line scored                    | `ghcr.io/ufal/atrium-ocr-postprocess-api`     | `1.15.3-beta`    | `2.0.1-beta`    | —      | [service/README.md](https://github.com/ufal/atrium-ocr-postprocess/blob/v2.0.1-beta/service/README.md)     | [tracker](https://github.com/ufal/atrium-ocr-postprocess/issues)     |
| morphology, named entities, TEITOK               | `ghcr.io/ufal/atrium-nlp-enrich-api`          | `1.3.3-beta`     | `2.0.1-beta`    | —      | [service/README.md](https://github.com/ufal/atrium-nlp-enrich/blob/v2.0.1-beta/service/README.md)          | [tracker](https://github.com/ufal/atrium-nlp-enrich/issues)          |
| keywords                                         | `ghcr.io/ufal/atrium-keyword-extract-api`     | `1.6.4-beta`     | `2.0.1-beta`    | —      | [service/README.md](https://github.com/ufal/atrium-keyword-extract/blob/v2.0.1-beta/service/README.md)     | [tracker](https://github.com/ufal/atrium-keyword-extract/issues)     |
| English metadata, on archiving                   | `ghcr.io/ufal/atrium-translator-api`          | `1.7.5-beta`     | `2.0.1-beta`    | —      | [service/README.md](https://github.com/ufal/atrium-translator/blob/v2.0.1-beta/service/README.md)          | [tracker](https://github.com/ufal/atrium-translator/issues)          |

The ATR, the text-recognition service between digital-convert and ocr-postprocess, is AIS CR's own and is not
listed here.

**For operators: finding a digest.**

- Each release lists the digest of every image it published in its `images.json` asset. The image tag is
  the release without its leading `v`.
- Read a digest from that file, or with `docker buildx imagetools inspect <image>:<tag>`.
- Every end-to-end run records the digest and source of each image it ran (`e2e-manifest.json`, an
  artifact of the run). A green run at these release tags shows which releases passed together.
- The end-to-end lanes run the batch images for most stages. The digests to record are those of the
  `-api` images of the same releases.

## Before you rely on a result

Each runbook has a **Known limits** section. These are the ones a pilot user meets first:

- **ocr-postprocess** scores language and quality line by line; its rules are tuned for Czech, so
  lines in other languages are scored less reliably. A mixed PDF, partly read from its text layer and partly
  by the ATR, fails the job when the two do not measure a text-layer page alike (`coordinate_mismatch`). The
  open ATR measures the displayed page (CropBox, `/Rotate`, UserUnit), and so does digital-convert since the
  rotated and cropped pages were checked against it on 16 December: both in points with the UserUnit applied,
  and text set upright before a `/Rotate` read in the order it was set
  ([atrium-project#84](https://github.com/ufal/atrium-project/issues/84)). The open ATR (`91214a1`) still reverses
  the word order of a text-layer page turned by `/Rotate` 180 or 270; the fix is proposed in
  [ARUP-CAS/aiscr-atr#9](https://github.com/ARUP-CAS/aiscr-atr/pull/9). The ATR reads a plan or a photo as a
  `figure` and returns no text from inside it (labels, lettering): on the cluster runs of 16 and 18 December its
  answer lacked 19 % and 32 % of the words digital-convert found inside figures on pages it read from the text
  layer, and nearly all on the few it read by OCR
  ([ARUP-CAS/aiscr-docs-pipeline#22](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/22)). The open ATR
  renders a large plan page at a lower DPI (`max_page_pixels`) and says so in its paradata, which is accepted and
  kept on record; when its recognizer still runs out of tokens on one block (`recognition_incomplete`, seen on
  drawing sheets and a noisy scan) the whole document fails at the first such page, which the message names. A garbled text layer
  that the ATR reads itself can bring control characters into a line; ocr-postprocess then fails the record and
  names the page and block
  ([ufal/atrium-ocr-postprocess#44](https://github.com/ufal/atrium-ocr-postprocess/pull/44)). Reading only the
  forced pages took 62 % less ATR time over 12 reports on 16 December (the pages cut out of the PDF) and 54 % less
  over 14 on 18 December (the ATR's `pages`, proposed in
  [ARUP-CAS/aiscr-atr#7](https://github.com/ARUP-CAS/aiscr-atr/pull/7)), with the same layout. The text differs on
  some pages, but no more often than between two whole-PDF calls: the recognizer gives a different text on about
  15 % of the pages from one call to the next.
- **translator** needs the field list with each metadata request (`xpaths`); without it the request is
  refused (422, `cause: missing_xpaths`) from release 2.0.0-beta. It refuses a language pair its backend has
  no model for (422, `cause: unsupported_language_pair`) rather than routing it through another language.
  Besides LINDAT, it translates through an OpenAI-compatible model server or a CTranslate2 model run inside it
  (`ct2`, in an image built locally from the release, not a published one). Which of `ct2` and LINDAT the pilot
  uses is chosen when metadata translation joins it, with LINDAT's terms
  ([atrium-project#77](https://github.com/ufal/atrium-project/issues/77), 17 December).
- **digital-convert** never refuses a readable document from release 2.0.0-beta: it gives every page a verdict, and a
  page without usable text sends the whole document through the ATR. The starting release `1.4.4-beta`
  still refuses a PDF that carries an OCR text layer. Its upload limit is 250 MB; a deployment can raise it
  for larger originals, but files up to 1.5 GB are not yet tested for memory, concurrency and timeouts.
- **digital-convert** reads OCR that replaces the scan with visible text (Acrobat's ClearScan) as born-digital
  text; AMČR adds no OCR at upload, and no such PDF has been tested. Office documents are tested on invented
  samples until real reports arrive from ARÚP in January 2027
  ([atrium-project#84](https://github.com/ufal/atrium-project/issues/84)).
- **keyword-extract**'s vocabulary-controlled kind is experimental and not evaluated; the service runs it through
  OpenRouter or Ollama, and a GPU node can run it in batch on a model's own weights (`llm_run.py`, an image built
  locally), writing the same record block. Its statistical kind needs no backend, and it is the only kind the
  first pilot run uses ([atrium-project#77](https://github.com/ufal/atrium-project/issues/77), 17 December).
- **page-classification** classifies at most `MAX_PDF_PAGES` pages of a PDF per request (default 50);
  raise it to the longest document the deployment sends.
- **nlp-enrich** calls LINDAT's UDPipe and NameTag. Its `/jobs` are kept in memory: a restart loses them, and
  the caller submits a lost job again (accepted for the pilot).
- **LINDAT.** Until the terms of LINDAT's services are settled
  ([atrium-project#78](https://github.com/ufal/atrium-project/issues/78)), AMČR does not publish outputs made
  through them: the linguistic layer, the entities, the TEITOK file and the English metadata.

## Acceptance

AMČR's pipeline is assembled in Docker Compose first and moves to its own cluster in **February 2027**, as
[@rharasim](https://github.com/rharasim) planned on
[ARUP-CAS/aiscr-docs-pipeline#15](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/15) (17 November 2026):
the first steps from 30 November, all steps by 18 December, the first version at Christmas, the pilot batch and its
evaluation in December and January. The acceptance on the cluster is part of that move, and so is the run through
the assembled chain that `doc-schema-v2` waits for ([#84](https://github.com/ufal/atrium-project/issues/84)). The
procedure and its results table are in the
[Kubernetes acceptance runbook](https://github.com/ufal/atrium-project/blob/main/docs/k8s_acceptance_runbook.md).
The table has one row per service: the digest each pod ran and what each check printed, and for the
translator a run on real AMČR metadata. The completed table is linked here when AMČR returns it.

## Contacts

| Role                                       | Who                                      |
|--------------------------------------------|------------------------------------------|
| the six tools, their releases and runbooks | [@K4TEL](https://github.com/K4TEL)       |
| LINDAT services; ÚFAL repository settings  | [@stranak](https://github.com/stranak)   |
| AMČR pilot lead                            | [@motyc](https://github.com/motyc)       |
| AMČR acceptance on the cluster             | [@rharasim](https://github.com/rharasim) |

Further AMČR contacts are added as AMČR names them. Questions go to the issue tracker of the service
concerned, or to [#77](https://github.com/ufal/atrium-project/issues/77) for the handover as a whole.
