# 📓 Digest — docproc 1.1 and the routing of mixed PDFs: ARÚP's threads (ARUP-CAS/aiscr-docs-pipeline #13, #17, #20, #21, #22)

> _**Refreshed 2026-12-18**: K4TEL's ARUP-CAS/aiscr-atr#7, #8, #9 (opened 12-17, no review yet); T4, T5 and Q1 measured by cluster runs 7696912 and 7700792 (section "2026-12-18"); no new comment on the threads since 12-17._
> _**Written 2026-12-17**, after motyc's comments of 12-17 00:06–00:07 on #21, #22 and #13 and his commit `7ce06fc`
> on #21; read against the seven `test` heads of 12-17 and the round `test-schema-adapt` (not pushed)._
> _Source of truth: the live threads in ARUP-CAS/aiscr-docs-pipeline (no export in this repository). Related:
> [`84.digest.md`](84.digest.md) (the record), [`../plans/docproc-1.1.plan.md`](../plans/docproc-1.1.plan.md),
> digital-convert's `5.*` and `doc-schema-v2.plan.md`, ocr-postprocess's `14.*` and `doc-schema-v2.plan.md`._

ARÚP decides on everything touching AMČR data and the stored formats (docproc is ARÚP's contract); ÚFAL and the ATR
propose. Requests to ARÚP or ARÚB staff go through David Novák (motyc).

**Status (2026-12-18)**: 🟡 **ÚFAL's side of 1.1 at `7ce06fc` is merged (12-17) and the ATR's 1.1 writer is in review (aiscr-atr#7, with #8 and #9). The cluster runs answer motyc's figure-text asks (T4), point 3 of #20 (T5) and Q1 (`pages`); they also show what the ATR still needs (one page failing a report, control characters from a text layer, repeatability), to report now and build after #7–#9 merge (the user, 12-18). Comments drafted, not posted.**

**Status (2026-12-17)**: 🟡 **ÚFAL confirmed 1.1 at `ad08eb2` and the routing (#22 criterion 1); motyc moved the
draft to `7ce06fc` (missing geometry declared, #21) and decided Q3–Q5 (#22). Criterion 1 is met once Ronald confirms
the same revision. ÚFAL's asks from 12-17 are built in the round `test-schema-adapt` (#21 absence, #13 module) or
planned (#22 figure text and the ATR pull requests, #20 positions).**

## The threads

| Thread                                                                                                                                                              | What it is                                              | State on 12-17                                                                                                                                                                                       |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [#17](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/17)                                                                                                    | docproc as the shared layout contract (points 1–13)     | Ronald's answers 11-17, the 1.1 draft 12-08; K4TEL 12-15: build and read with `ad08eb2`, one change (inputs without pages, inline on #21), `text_layer` dropped, the reader's links, `bboxPrecision` |
| [#21](https://github.com/ARUP-CAS/aiscr-docs-pipeline/pull/21)                                                                                                      | the draft schema 1.1 and the six-page example           | K4TEL 12-16 (inline): four requirements for page-less inputs; motyc 12-17: `7ce06fc`, absence explicit, PDFs as strict as before                                                                     |
| [#22](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/22)                                                                                                    | page routing and 1.1 for mixed PDFs                     | K4TEL 12-14 Q2–Q5; P.P.S. 12-16 criteria 1–2; motyc 12-17: decisions, figure text, ATR changes, open for Ronald                                                                                      |
| [#13](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/13)                                                                                                    | the interface to AMČR: delivery and history             | K4TEL 12-13 test on CTX202200566; motyc 12-17: `docproc-atr` kept; the assemble step as a module the worker imports                                                                                  |
| [#20](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/20)                                                                                                    | the comparison set (PCSS vs ATR, two docproc producers) | point 3 (positions on cropped, rotated, large-format pages) answered by the CTX000000004 check (motyc on #84, 12-17)                                                                                 |
| [aiscr-atr#7](https://github.com/ARUP-CAS/aiscr-atr/pull/7), [#8](https://github.com/ARUP-CAS/aiscr-atr/pull/8), [#9](https://github.com/ARUP-CAS/aiscr-atr/pull/9) | K4TEL's ATR pull requests (#22's changes 1+4, 2, 3)     | opened 12-17 into `main`, review requested from rharasim; no review or comment on 12-18                                                                                                              |

## 🧭 2026-12-18 — the measures, and what the ATR still needs

Cluster run 7696912 (12-18, every stage) and 7700792 (`50_record` onward) on the merged `test` heads, the ATR at
`test` `6f2082b` (the head of aiscr-atr#7), PaddleOCR-VL-1.6. Counts only; no AMČR text leaves the cluster.

- **T4, figure text the ATR's whole-PDF answer lacks** (digital-convert's `figure-text` words, matched on the page):
  16 December (ATR `91214a1`): 1,932 of 10,105 words on 166 pages the ATR read from the text layer (19 %), 760 of
  782 on 4 pages it read by OCR (97 %); 18 December (`6f2082b`): 1,857 of 5,864 on 64 pages, all from the text layer
  (32 %; the two reports the ATR failed are missing).
- **T4, figure crops through the recognizer** (each figure block of digital-convert at 200 DPI, prompt `OCR:`; 355
  crops on 130 of 954 figure pages, 10 a report): 336 crops return 2,328 words, a median of 2 a crop, 0.5 s a page;
  1,644 of the words are nowhere in digital-convert's page (text in raster images or misreadings, not checked by
  eye). 19 crops (5 %) repeat themselves to the token limit: 44,446 words, 439 s.
- **Q1, `pages`:** 14 reports, 1,391 s whole against 639 s for the forced pages (−54 %); the same layout on all 437
  forced pages. The text differs on some pages as often as two whole-PDF calls differ (59 of 385 pages read by OCR
  in both with the same layout, 15 %): the recognizer does not repeat itself. A `pages` answer routes only the pages
  read, so the hub's H5 (`docproc_assert.py`: the routing lists every page) refuses 13 of 14 alone; the assemble step
  takes it.
- **1.1:** every whole-PDF answer of the ATR validates against `7ce06fc` (R1 14 of 14, R5 29 of 29).
- **T5, positions** (the ATR's `measured` line boxes against digital-convert's, matched by text): CTX000000004 pp.
  3–5 cropped, turned 90°, turned and cropped, with UserUnit 2, on A1 and A0 sheets and an A2 sheet with UserUnit 2:
  0.48–1.95 pt median offset, IoU 0.91, all within 2 pt; CTX200802472 p. 282 (A0, rendered at 161 DPI under
  `max_page_pixels`): 1,155 lines, 0.04 pt, IoU 0.964, 98 % within 2 pt. At 180° no line matches and at 270° 2 of
  31: the reversed word order (#9). `derived` boxes (an OCR'd block split into lines): 39 lines, 0.45 pt, IoU 0.80.
  Both tools give all 64 page-variants their displayed size.
- **What the ATR still needs** (to report; built after #7–#9 merge):
  - one page fails the report: `recognition_incomplete` loops on CTX201303221 p. 78 (a noisy scanned title page)
    and CTX201703695 pp. 206, 207, 333, 529 (drawing sheets); `forced_page_empty` (#7) on CTX201703695 p. 219, a
    drawing sheet with no layout block;
  - its text-layer judge read CTX202000362's garbled layer itself (R5 p. 4, R4 p. 79) and kept PDFium's control
    characters; ocr-postprocess#44 now refuses such a line;
  - recognition is not repeatable between calls (15 % of pages).

## 🧭 2026-12-17 — motyc's answers

- **#21 (`7ce06fc`):** a page's size is all of `width`, `height` and `coordinateUnit` or none; a page without size
  has no box (every block and line `bboxPrecision: absent`, no cell `bbox`); a block may omit `bbox` only by
  declaring `absent`. Asked: digital-convert writes `absent` and validates against the draft itself, not
  `docproc.flow.schema.json`. Ronald: only an optional field on blocks.
- **#22, decisions:** Q3 — figure pages are not forced in the pilot (93 more pages for new text on 5 of 45);
  `figure_with_limited_text`, `forced_reason` and `possible_caption_loss` stay for a caller that forces. Q4 — pages
  with vector figures stay in page classification (Dana may confirm in January). Q5 — answered by K4TEL's test.
- **#22, criterion 1:** thanks for confirming 1.1 and the routing; met once Ronald confirms the same revision.
- **#22, figure text beyond mixed PDFs** (does not change the December pilot): (1) K4TEL — how many words digital-
  convert puts in `figure-text` that the ATR does not return, in the 16 December whole-PDF runs; (2) K4TEL — try the
  ATR reading text inside figure regions as `figure-text` blocks with `parent`, and its cost per page; Ronald — can
  the recognition model read it at all.
- **#22, ATR changes** (K4TEL has write access to ARUP-CAS/aiscr-atr; Ronald reviews): (1) the ATR's own docproc to
  validate against 1.1 (its routes, `forced`, `text_layer`, `bbox_precision`); (2) boxes clipped to the displayed
  page; (3) word order on text-layer pages turned 180°/270°; (4) Q1 — a `pages` field on `/convert` reading only the
  listed pages, keeping their numbers. Once the ATR writes 1.1, the November route stores its file as is.
- **#22, open for Ronald:** confirm 1.1 and the routing; review K4TEL's ATR pull requests; figures in the
  recognition model; whether the worker can import the assemble step (#13).
- **#13:** `docproc-atr` stays the name of the ATR's temporary output; `assemble()` and `write_paradata()` as a module
  the worker imports, pinned to a release like the tools (Ronald asked whether it fits); the worker passes each
  output on byte for byte.
- **#20 (via #84):** record the CTX000000004 check on point 3; one or two large plan sheets would complete it.

## Settled

| #  | Decision                                                                                              | Where             |
|----|-------------------------------------------------------------------------------------------------------|-------------------|
| 1  | docproc 1.1 is the stored layout contract; ÚFAL's confirmation given (12-15), Ronald's pending        | #17, #22          |
| 2  | Missing geometry is declared (`bboxPrecision: absent`), never a separate profile                      | #21 `7ce06fc`     |
| 3  | Figure pages are not forced in the pilot; the reason code and the warning stay for callers that force | #22 Q3            |
| 4  | Pages with vector figures stay in page classification                                                 | #22 Q4            |
| 5  | The page warning `possible_caption_loss` with the tolerant caption check                              | #22 Q5            |
| 6  | The ATR's temporary output is `docproc-atr`, `stored: false`                                          | #13               |
| 7  | The assemble step is a module the worker imports (ÚFAL: the shared `atrium_assemble.py`)              | #13               |
| 8  | Coordinates: points with the UserUnit applied once, in docproc and in the record                      | #17 point 10, #84 |
| 9  | The document-wide lost-letter rule stays off; Dana's January comparison is not needed                 | digital-convert#5 |
| 10 | The ATR's `max_page_pixels` is accepted and kept on record (the user, 12-17; to confirm with ARÚP)    | run 7678818       |

## Open

- **ÚFAL, merged 12-17:** T1 (#21, `7ce06fc` in digital-convert, ocr-postprocess and the hub's lanes) and T2 (#13,
  `atrium_assemble.py` in the hub and vendored to the six tools); `v1` and the tools' pins still to move.
- **ÚFAL, in review:** T3, aiscr-atr#7, #8, #9. No new ATR change before they merge (the user, 12-18); then the
  findings of 12-18 and T6.
- **ÚFAL, measured 12-18:** T4 and T5; comments drafted for #22, #20 and #13 (not posted).
- **Others:** Ronald on criterion 1 at `7ce06fc`, the pull requests' review, figures in the model and the worker's
  import (#13); Dana in January on drawings (Q4).
