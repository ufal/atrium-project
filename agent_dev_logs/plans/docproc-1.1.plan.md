# Strategy — docproc 1.1 and mixed PDFs: ÚFAL's part of ARÚP's threads (ARUP-CAS/aiscr-docs-pipeline #13, #17, #20, #21, #22)

> _**Refreshed 2026-12-18 (evening)**: the designs of T6 and the ATR follow-ups (section "Designs"), to build once aiscr-atr#7–#9 merge; the gate runs at the v2.1.1-beta tags (first on the ATR's `main`, again after #7)._
> _**Refreshed 2026-12-18**: T1 and T2 merged (12-17); T3 opened as aiscr-atr#7–#9 (12-17, in review); T4 and T5 measured (cluster runs 7696912, 7700792); T6 added; the ATR's findings wait for #7–#9 (the user, 12-18)._
> _**Written 2026-12-17**: motyc's answers of 12-17 mapped to work; the round `test-schema-adapt` built (not pushed).
> Evidence: [`../digests/docproc-1.1.digest.md`](../digests/docproc-1.1.digest.md). The record's side:
> [`84.plan.md`](84.plan.md)._

## Goal

The stored docproc of every document validates against ARÚP's draft as it stands (`7ce06fc`), assembled one source
per page by a module the worker imports, and ÚFAL's ATR proposals reach Ronald as reviewable pull requests.

## Tasks

| #  | Task                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Issue | State                                                                                  |
|----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|----------------------------------------------------------------------------------------|
| T1 | digital-convert writes `bboxPrecision: absent` on a block without a box; every docproc validates against the vendored draft at `7ce06fc`; the flow profile and `tools/docproc_flow.py` removed; ocr-postprocess reads against the same schema; the hub's digital lane holds every input to it                                                                                                                                                                                                                                                                                            | #21   | merged 12-17 (#122, digital-convert#51, ocr-postprocess#42)                            |
| T2 | `assemble()`, `write_paradata()`, `validate()`, `document_bytes()` in the shared `atrium_assemble.py` (stdlib, beside `atrium_paradata.py`; no `sys.path` or `git`; the caller names the version); its canonical test; MANIFEST rows, so `revendor_shared.sh` and para-drift carry it; `tools/e2e/docproc_assemble.py` its command line                                                                                                                                                                                                                                                  | #13   | merged 12-17; `v1` and the tools' pins to move                                         |
| T3 | aiscr-atr pull requests, one per originating issue: #22 the 1.1 writer and `pages` (a `pages` answer is `docproc-atr`, covering the listed pages only), #17 boxes clipped to the page, #84 word order along the text direction (180°/270°)                                                                                                                                                                                                                                                                                                                                               | #22   | opened 12-17: aiscr-atr#7 (1.1, `pages`), #8 (clipped), #9 (word order); in review     |
| T4 | The figure-text gap (digital-convert's `figure-text` words the ATR does not return, by the ATR's route of the page) and the probe (figure crops to the ATR's recognizer, words recovered and seconds per page)                                                                                                                                                                                                                                                                                                                                                                           | #22   | measured 12-18 (runs 7678818, 7696912); comment for #22 drafted                        |
| T5 | Positions: the CTX000000004 set plus large plan sheets (A1, A0, one with `/UserUnit`), line boxes matched by text, offsets and IoU per page, a table for #20 point 3                                                                                                                                                                                                                                                                                                                                                                                                                     | #20   | measured 12-18 (run 7696912, with A1, A0 and an AMČR A0 page); comment for #20 drafted |
| T6 | (Designs D1, D2 below.) After aiscr-atr#7 merges: the hub's H5 for a `pages` answer (its routing lists exactly the pages asked for; `pageCount` stays the original's), `tools/e2e/atr_standin.py` in the 1.1 writer's shape (it writes the shape of `91214a1` today, so that the assemble step's normalisation is tested), and the ATR findings of 12-18 as follow-up pull requests: a block whose recognition loops (one page fails the report today), `forced_page_empty` on drawing sheets (Q28 on #84), control characters through the text-layer judge, repeatability between calls | #22   | waits for #7–#9 (the user, 12-18)                                                      |

## Order

T1 and T2 merged (12-17); T4 and T5 measured (12-18), comments for #22 and #20 drafted; T3 in review in aiscr-atr; T6 after
#7 merges (no new ATR change before, the user, 12-18).

## Designs (12-18; to build once aiscr-atr#7–#9 merge)

The user's rule (12-18): the ATR changes only through pull requests, and none before #7–#9 merge; the hub's side of
#7 waits with them. Each design names its files, its tests and how it is measured.

**D1, H5 for a `pages` answer** (hub, T6). `tools/e2e/docproc_assert.py --pages LIST`: the routing lists exactly
the listed pages, `pages[]` holds only those, `pageCount` stays the original's; without `--pages`, H5 as today. The
chain job passes `--pages` for its Q1 answers. Tests in `tests/test_e2e_docproc.py` (where `docproc_assert.py` is tested): a partial answer passes with
`--pages` and fails without, a listed page missing from the routing fails. Fixture: #7's `pages: [2]` answer on
`samples/generate.py`'s `mixed.pdf`, taken from aiscr-atr at the merge commit. `atrium_assemble.assemble()` already
takes such an answer (run 7696912, 14 reports).

**D2, the ATR stand-in in 1.1 shape** (hub, T6). `tools/e2e/atr_standin.py --shape 1.1` writes what #7 writes:
every read page routed `atr` (an empty one `empty`, verdict `blank`), `forced` on every page and `forced_reason` on
the forced ones, `reason` keeping the ATR's own route (`digital: text_layer_ok`, `ocr: …`), `bboxPrecision` on
lines, no `text_layer`; `--shape 91214a1` (today's output, the default until the ATR's `main` writes 1.1). The
born-digital lane runs the mixed cases in both shapes until then, then 1.1 only, and the assemble step's
normalisation keeps its own tests (`test_atrium_assemble.py`).

**D3, the ATR follow-ups** (aiscr-atr, one pull request each, after #7–#9; each measured on the pages of 18 December
through the cluster job's probe):

1. **A block that repeats itself** (`atr/adapters/recognizer/openai.py`, `recognize()`). Today a `length` finish is
   retried once at twice `max_tokens`, which a loop only makes longer (19 of 355 figure crops; the 5 report pages of
   12-18). New: an answer is a loop when it ends on `length`, or has 200 words or more at a distinct-word ratio
   under 0.2 (the job helper's `is_loop`). A loop is retried once with `repetition_penalty` (vLLM's sampling field;
   the value in `config/pipeline.yaml`, recorded in paradata); a dense block that ended on `length` without
   repeating keeps the retry at twice `max_tokens`. Still incomplete: `recognition_incomplete` as now (fail fast).
   Tests with a stand-in recognizer: a looping answer, a dense table, a clean answer.
2. **A text layer with characters XML cannot carry** (`atr/adapters/text_layer_judge/rules.py`). `_bad_char`
   counts C0 controls against `max_bad_char_ratio` (0.05), so a page with a few `\x02` passes as `digital`
   (CTX202000362 pp. 4 and 79). New: any C0 control other than tab, line feed and carriage return, or U+FFFE/U+FFFF,
   makes the page `garbled` (`reason`: the code points), so it is read by OCR; the ratio rule stays for the other bad
   characters. The same set as ocr-postprocess#44. Tests: a CTX000000004 page with one injected `\x02`.
3. **Repeatability** (`openai.py`, `atr/paradata.py`). `temperature` is already 0.0 and `recognize_concurrency` 1,
   yet 59 of 385 pages differ between two calls. New: a fixed `seed` in the request, and the recognizer's sampling
   settings recorded in paradata. Measured first: the 385 pages twice with the seed; then with vLLM's batch-invariant
   mode if the installed version has it. The pull request carries the numbers; no repeatability is claimed without
   them.
4. **`forced_page_empty`**: as #7 does it until ARÚP answers Q28 (`84.plan.md`); the other answer would keep the
   page without blocks and add a page warning.

**The gate runs** (`84.plan.md`, Q27): A, at the v2.1.1-beta tags with the ATR's `main` (`91214a1`): R1 assembled,
R4 on the November route with digital-convert's text beside it, Q1 off (no `pages` on `main`); B, the same once #7
merges, the ATR writing 1.1 itself.

## Done when

- Every docproc the tools write validates against `7ce06fc`; the E2E lanes pass on it.
- The worker can pin one hub commit (or a tool release) and import `atrium_assemble`.
- The ATR's own docproc validates against 1.1 (after T3 merges in aiscr-atr).

## Boundaries

ARÚP decides the docproc contract; requests to ARÚP or ARÚB staff go through David Novák; comments are drafted
for the user to post; parked scope untouched (decision models, Galaxy, `/describe` routing, `forms`, full-text and ALTO
translation).
