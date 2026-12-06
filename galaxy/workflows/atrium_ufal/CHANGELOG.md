# Changelog

## [0.6.0] - 2026-12-06

`ATRIUM_classify_ocr_translate` is now `ATRIUM_classify_ocr`: classification, the text pages, Tesseract. Its
translation step is gone, because ALTO translation left the translator's main line in 2.1.0-beta (its `research`
branch; motyc on atrium-keyword-extract#2). The translator steps run `2.0.1-beta+galaxy1`, which translates metadata
records only: its inputs *XPath list*, *XML schema* and *Fail when the result does not validate* are no longer inside
a *Kind of document* choice. The other workflows are unchanged but for their release.

## [0.5.0] - 2026-12-02

Every step runs its tool at `2.0.1-beta+galaxy0`, after the first `planemo test` with the images (Galaxy 26.1.1,
atrium-project#66). The keyword-extraction wrapper of 0.4.0 used options that came after the 2.0.0-beta image: with
it, *Also per page* off was refused (`--no-per-page`), and a document that failed was skipped instead of failing the
step. Both work from 2.0.1-beta. The OCR post-processing steps lose their strict option, since strict reading is
2.0.1-beta's only behaviour: a document that cannot be read in full fails the step. Tool tests: keyword extraction
gives one document per test (Galaxy's test parser reads no collection into a data parameter); the translator checks
its log's header with `has_text` (the log ends its lines with CRLF); OCR line quality matches its lines with `(?m)^`
(`has_text_matching` searches the whole file). OCR post-processing no longer warns that the record of its first stage
is an invalid seed, which also kept every later stage's check of its own record from failing.

## [0.4.0] - 2026-11-28

Every step runs its tool at `2.0.0-beta+galaxy0` (record schema 2.0, paradata 3.0; atrium-project#84).
`ATRIUM_born_digital_keywords` takes the records from a new step, ATRIUM OCR post-processing with the text-lines
method on the same documents, since the born-digital converter now writes the docproc layout, not a record; the
converter's step gives the docproc and the Markdown. `ATRIUM_translate_xml` no longer outputs a record: the
translator returns one only when one is sent. The other workflows are unchanged but for their release and versions.
A keyword-extraction step now fails when any of its documents fails (fail-fast, as the tool's command line since
2.0), where it used to skip that document.

## [0.3.0] - 2026-11-16

`ATRIUM_translate_xml` takes the fields to translate as an input, *XPath list*: the translator steps run
`1.7.8-beta+galaxy1`, whose metadata mode needs the job's own list and no longer offers the image's
`/app/amcr-fields.txt` as a bundled AMČR list (D34; ufal/atrium-translator#61). The other workflows are unchanged
but for their release and, in `ATRIUM_classify_ocr_translate`, the translator's version.

## [0.2.0] - 2026-11-07

Added `ATRIUM_ocr_nlp_keywords` (ALTO → OCR post-processing → NLP enrichment → keyword extraction) and
`ATRIUM_born_digital_keywords` (born-digital converter → keyword extraction), for ocr-postprocess
`1.15.4-beta+galaxy0`, nlp-enrich `1.3.4-beta+galaxy0`, keyword-extract `1.6.5-beta+galaxy0` and digital-convert
`1.4.5-beta+galaxy0`. The folder moved to `workflows/atrium_ufal/`, so that it sits beside the workflows of
DARIAH-ERIC/atrium-galaxy-tools without replacing their README; the four earlier workflows are unchanged but for
their release.

## [0.1.2] - 2026-11-06

The translator steps run `1.7.8-beta+galaxy0`: `v1.7.7-beta` was tagged before the commit that removed the
translator's old entry point, and its release stopped in the test job.

## [0.1.1] - 2026-11-06

The translator steps run `1.7.7-beta+galaxy0`: `v1.7.6-beta` was tagged on the commit before its version bump
and never released.

## [0.1.0] - 2026-11-05

First release: `ATRIUM_page_classification_images`, `ATRIUM_page_classification_pdfs`, `ATRIUM_translate_xml` and
`ATRIUM_classify_ocr_translate`, for page-classification `1.12.3-beta+galaxy0`, translator `1.7.6-beta+galaxy0`
and IUC Tesseract `5.5.3+galaxy0`.
