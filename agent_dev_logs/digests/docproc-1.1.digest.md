# 📓 Digest — docproc 1.1 and the routing of mixed PDFs: ARÚP's threads (ARUP-CAS/aiscr-docs-pipeline #13, #17, #20, #21, #22)

> _**Written 2026-12-17**, after motyc's comments of 12-17 00:06–00:07 on #21, #22 and #13 and his commit `7ce06fc`
> on #21; read against the seven `test` heads of 12-17 and the round `test-schema-adapt` (not pushed)._
> _Source of truth: the live threads in ARUP-CAS/aiscr-docs-pipeline (no export in this repository). Related:
> [`84.digest.md`](84.digest.md) (the record), [`../plans/docproc-1.1.plan.md`](../plans/docproc-1.1.plan.md),
> digital-convert's `5.*` and `doc-schema-v2.plan.md`, ocr-postprocess's `14.*` and `doc-schema-v2.plan.md`._

ARÚP decides on everything touching AMČR data and the stored formats (docproc is ARÚP's contract); ÚFAL and the ATR
propose. Requests to ARÚP or ARÚB staff go through David Novák (motyc).

**Status (2026-12-17)**: 🟡 **ÚFAL confirmed 1.1 at `ad08eb2` and the routing (#22 criterion 1); motyc moved the
draft to `7ce06fc` (missing geometry declared, #21) and decided Q3–Q5 (#22). Criterion 1 is met once Ronald confirms
the same revision. ÚFAL's asks from 12-17 are built in the round `test-schema-adapt` (#21 absence, #13 module) or
planned (#22 figure text and the ATR pull requests, #20 positions).**

## The threads

| Thread                                                           | What it is                                              | State on 12-17                                                                                                                                                                                       |
|------------------------------------------------------------------|---------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [#17](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/17) | docproc as the shared layout contract (points 1–13)     | Ronald's answers 11-17, the 1.1 draft 12-08; K4TEL 12-15: build and read with `ad08eb2`, one change (inputs without pages, inline on #21), `text_layer` dropped, the reader's links, `bboxPrecision` |
| [#21](https://github.com/ARUP-CAS/aiscr-docs-pipeline/pull/21)   | the draft schema 1.1 and the six-page example           | K4TEL 12-16 (inline): four requirements for page-less inputs; motyc 12-17: `7ce06fc`, absence explicit, PDFs as strict as before                                                                     |
| [#22](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/22) | page routing and 1.1 for mixed PDFs                     | K4TEL 12-14 Q2–Q5; P.P.S. 12-16 criteria 1–2; motyc 12-17: decisions, figure text, ATR changes, open for Ronald                                                                                      |
| [#13](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/13) | the interface to AMČR: delivery and history             | K4TEL 12-13 test on CTX202200566; motyc 12-17: `docproc-atr` kept; the assemble step as a module the worker imports                                                                                  |
| [#20](https://github.com/ARUP-CAS/aiscr-docs-pipeline/issues/20) | the comparison set (PCSS vs ATR, two docproc producers) | point 3 (positions on cropped, rotated, large-format pages) answered by the CTX000000004 check (motyc on #84, 12-17)                                                                                 |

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

- **ÚFAL, built in `test-schema-adapt`:** #21 (digital-convert writes `absent`, both tools and the hub's lanes on
  `7ce06fc`, the flow profile removed); #13 (`atrium_assemble.py` with its test, vendored to the six tools).
- **ÚFAL, next:** the ATR pull requests (next round); the figure-text measure and probe and the #20 positions with
  large plan sheets (the cluster helper's session).
- **Others:** Ronald on criterion 1, the pull requests' review, figures in the model and the worker's import; Dana in
  January on drawings (Q4).
