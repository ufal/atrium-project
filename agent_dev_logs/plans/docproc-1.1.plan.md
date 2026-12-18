# Strategy — docproc 1.1 and mixed PDFs: ÚFAL's part of ARÚP's threads (ARUP-CAS/aiscr-docs-pipeline #13, #17, #20, #21, #22)

> _**Refreshed 2026-12-18**: T1 and T2 merged (12-17); T3 opened as aiscr-atr#7–#9 (12-17, in review); T4 and T5 measured (cluster runs 7696912, 7700792); T6 added; the ATR's findings wait for #7–#9 (the user, 12-18)._
> _**Written 2026-12-17**: motyc's answers of 12-17 mapped to work; the round `test-schema-adapt` built (not pushed).
> Evidence: [`../digests/docproc-1.1.digest.md`](../digests/docproc-1.1.digest.md). The record's side:
> [`84.plan.md`](84.plan.md)._

## Goal

The stored docproc of every document validates against ARÚP's draft as it stands (`7ce06fc`), assembled one source
per page by a module the worker imports, and ÚFAL's ATR proposals reach Ronald as reviewable pull requests.

## Tasks

| #  | Task                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Issue | State                                                                                  |
|----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|----------------------------------------------------------------------------------------|
| T1 | digital-convert writes `bboxPrecision: absent` on a block without a box; every docproc validates against the vendored draft at `7ce06fc`; the flow profile and `tools/docproc_flow.py` removed; ocr-postprocess reads against the same schema; the hub's digital lane holds every input to it                                                                                                                                                                                                                                                                    | #21   | merged 12-17 (#122, digital-convert#51, ocr-postprocess#42)                            |
| T2 | `assemble()`, `write_paradata()`, `validate()`, `document_bytes()` in the shared `atrium_assemble.py` (stdlib, beside `atrium_paradata.py`; no `sys.path` or `git`; the caller names the version); its canonical test; MANIFEST rows, so `revendor_shared.sh` and para-drift carry it; `tools/e2e/docproc_assemble.py` its command line                                                                                                                                                                                                                          | #13   | merged 12-17; `v1` and the tools' pins to move                                         |
| T3 | aiscr-atr pull requests, one per originating issue: #22 the 1.1 writer and `pages` (a `pages` answer is `docproc-atr`, covering the listed pages only), #17 boxes clipped to the page, #84 word order along the text direction (180°/270°)                                                                                                                                                                                                                                                                                                                       | #22   | opened 12-17: aiscr-atr#7 (1.1, `pages`), #8 (clipped), #9 (word order); in review     |
| T4 | The figure-text gap (digital-convert's `figure-text` words the ATR does not return, by the ATR's route of the page) and the probe (figure crops to the ATR's recognizer, words recovered and seconds per page)                                                                                                                                                                                                                                                                                                                                                   | #22   | measured 12-18 (runs 7678818, 7696912); comment for #22 drafted                        |
| T5 | Positions: the CTX000000004 set plus large plan sheets (A1, A0, one with `/UserUnit`), line boxes matched by text, offsets and IoU per page, a table for #20 point 3                                                                                                                                                                                                                                                                                                                                                                                             | #20   | measured 12-18 (run 7696912, with A1, A0 and an AMČR A0 page); comment for #20 drafted |
| T6 | After aiscr-atr#7 merges: the hub's H5 for a `pages` answer (its routing lists exactly the pages asked for; `pageCount` stays the original's), `tools/e2e/atr_standin.py` in the 1.1 writer's shape (it writes the shape of `91214a1` today, so that the assemble step's normalisation is tested), and the ATR findings of 12-18 as follow-up pull requests: a block whose recognition loops (one page fails the report today), `forced_page_empty` on drawing sheets (Q28 on #84), control characters through the text-layer judge, repeatability between calls | #22   | waits for #7–#9 (the user, 12-18)                                                      |

## Order

T1 and T2 merged (12-17); T4 and T5 measured (12-18), comments for #22 and #20 drafted; T3 in review in aiscr-atr; T6 after
#7 merges (no new ATR change before, the user, 12-18).

## Done when

- Every docproc the tools write validates against `7ce06fc`; the E2E lanes pass on it.
- The worker can pin one hub commit (or a tool release) and import `atrium_assemble`.
- The ATR's own docproc validates against 1.1 (after T3 merges in aiscr-atr).

## Boundaries

ARÚP decides the docproc contract; requests to ARÚP or ARÚB staff go through David Novák; comments are drafted
for the user to post; parked scope untouched (decision models, Galaxy, `/describe` routing, `forms`, full-text and ALTO
translation).
