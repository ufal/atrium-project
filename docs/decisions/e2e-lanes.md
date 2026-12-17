# E2E lanes: decisions and history

> **Status:** decision record, added 2026-10-25 for [#81](https://github.com/ufal/atrium-project/issues/81)
> (B.1, workflow readability).
> **Scope:** the hub's two end-to-end lanes:
> [`e2e-pipeline-smoke.yml`](../../.github/workflows/e2e-pipeline-smoke.yml), the scanned-document
> chain, and [`e2e-digital-smoke.yml`](../../.github/workflows/e2e-digital-smoke.yml), the born-digital
> branch.

The workflows' comments say what each step does and which invariants it must keep. This page keeps
the reasoning and the incidents behind them. Each section quotes, verbatim, the comment that stood at
that place until 2026-10-25; sections follow each workflow's order. Dates, run numbers and "today" in
a quote are as of when it was written; the workflow is the authority on what holds now.

What each lane proves, and its gaps, is in the responsibility map of [`ci_policy.md`](../ci_policy.md);
the image side of both lanes is in [`docker-tool-reusable.md`](docker-tool-reusable.md).

## 2026-12-17 — one schema for every input: missing geometry declared (ARUP-CAS/aiscr-docs-pipeline#21)

**Decision.** Both lanes hold every docproc to digital-convert's verbatim copy of the draft at `7ce06fc`, text-only
inputs and office documents included: `docproc_assert.py` loses `--flow-schema`, and the digital lane passes one
`--schema`. **Why.** On 17 December ARÚP made missing geometry explicit instead of optional: a page's size is all of
`width`, `height` and `coordinateUnit` or none; a page without size has no box; a block without a box declares
`bboxPrecision: absent`. digital-convert writes that and dropped `docproc.flow.schema.json`. **Consequence.**
`rich.docx`'s framed note (no box) validates because it says `absent`; a block that omits its box silently fails the
lane, as on every PDF.

## 2026-12-15 — the caption check allows for OCR (ARUP-CAS/aiscr-docs-pipeline#22)

**Decision.** `docproc_assemble.caption_found` holds a digital caption's first line as read when it occurs in the
ATR's page text, both folded (case, diacritics, white space), or when a stretch of that text as long as the line
matches it to `CAPTION_MATCH` (0.85, `difflib`) and holds all of its numbers. The threshold is a parameter of the
step's run. **Why.** On the cluster run of 15 December the exact match warned on 18 of CTX202200566's 44 forced
pages, and every caption on them was in the ATR's text: OCR had changed Czech letters or broken the line elsewhere.
**Consequence.** On that run no page warns; with any one caption taken out of the ATR's text, each of the 57 still
warns, a sibling caption with another number beside it included. The lanes' fixtures warn as before.

## 2026-12-14 — docproc 1.1 in both lanes (ARUP-CAS/aiscr-docs-pipeline#21, #22)

**Decision.** Both lanes check docproc 1.1, the draft in ARUP-CAS/aiscr-docs-pipeline#21 at `ad08eb2`, against
digital-convert's verbatim copy (`schemas/docproc/1.1/docproc.schema.json`; a text-only input against the same
schema without page geometry, `docproc.flow.schema.json`; an office document against the draft, or the flow profile
when the rendering could not place a text box or drawing, as digital-convert validates it — `rich.docx`'s framed
note has no box; a PDF never). digital-convert's own docproc is checked
`--unassembled`: a page it cannot read is routed `atr` in the routing only (only the ATR's page of it is ever
stored), and nothing is forced. A mixed document
is built from ONE docproc: the ATR stand-in writes the open ATR's current shape for the whole document, and
`tools/e2e/docproc_assemble.py` keeps the ATR's page for each forced page and digital-convert's for the others,
normalises the ATR's routes and line keys, and checks captions. `e2e_assert.py --text-layer-docproc` is gone. The
scanned lane's stand-ins are 1.1 stored docprocs (points at 200 DPI, every page forced) and are now validated.
**Why.** #22 proposes one source per page and the pipeline choosing the forced pages; the lanes prove the tools
read and write that file before ARÚP confirms it.
**Consequence.** `scan_page.docx` page 2 has no `figure` block in digital-convert's own docproc any more (an `atr`
page is in the routing only); the stored docproc has the stand-in's. Until #22 confirms 1.1 the
November path stays in ocr-postprocess, untested by these lanes.

## 2026-12-14 — a scan filling the page is no picture (atrium-digital-convert#5)

**Decision.** The born-digital lane expects no `figure` block on the scanned pages of `ocr_layer.pdf` (pages 1 and
2) and `scan_page.pdf` (page 2), in the command-line cases and in the services' `scan_page.pdf` check. Since Dana's
review of 8 December, digital-convert counts a picture over `FIGURE_MAX_PAGE_SHARE` (90 %) of the page as none
(`figures_dropped_background` in its paradata), and both fixtures' scans fill the page.
**Status:** the lane has been red on `:test` since that rule (last green run 4 December), at `ocr_layer.pdf`, before
the services step.
**Why.** page-classification still reads these pages: they are forced to the ATR, and `select_pages` takes forced
pages whatever their blocks. The ATR's docproc, which is the one stored, carries its own `figure` block for the
forced page (`atr_standin.py`), and the mixed checks keep expecting it.
**Consequence.** None for the route. `scan_page.docx` keeps its figure on page 2: its pasted scan is smaller than
the page.

## 2026-11-27 — ARÚP's answers: a picture-only office page, figure blocks, the rendered PDF not stored (atrium-project#84)

**Decision.** ARÚP's answers on #84 (comment 7). An office page goes to the ATR by the PDF rule: no text of its
own (none outside its header and footer) and a picture; the ATR then reads it as a PDF page, and the record's
lines on it are the ATR's (keep-native is withdrawn). A picture, chart or drawing is a `figure` block in the
docproc, with its box and nothing of the picture; there is no hand-over list. page-classification reads the forced
pages and the pages with `figure` blocks (`docs/templates/shared/atrium_page_selection.py`). The rendered PDF is
not stored: every office document's paradata name it by its SHA-512, `stored: false`. The born-digital lane
follows: `scan_page.docx` (page 2 a picture only) is a mixed document like `scan_page.pdf`, and `e2e_assert.py`
checks that a forced page holds the ATR's lines only; `photo_text.docx` keeps its text, with a `figure` block on
page 1; `docproc_assert.py --expect-figure-pages` checks the figure pages in every case;
`e2e_assert.py --text-layer-docproc` allows page categories on the union of the pages the docprocs select, so an
ATR that finds figures on other pages than digital-convert does not fail the check. `atr_standin.py` carries
digital-convert's boxed figures through as the ATR's own, and is in the lane's trigger paths with
`atrium_page_selection.py`. `tools/e2e/keep_native_assert.py` is removed.
**Status:** prepared for the #84 PRs; supersedes the 11-26 entry below.
**Why.** One rule for a page without text, whatever the file type. What a page shows is layout, so it belongs in
the docproc as blocks; the selection is then read from the stored data, not from a list beside it.
**Consequence.** The lane needs the digital-convert and ocr-postprocess `test` images of those PRs; until then its
digital-branch run on the hub PR is red, as with #86.

## 2026-11-26 — an office page without running text goes to the ATR; graphics handed over (atrium-project#84)

**Decision.** The non-A options of #84's six questions to ARÚP (decisions 3 to 6). An office page with no running
text that shows an object goes to the ATR, and the whole document as its rendered PDF; the record keeps the page's
own lines beside the ATR's (keep-native). digital-convert hands the pages that show graphics over with the run
(`graphics_pages`: `/reformat`'s answer, `--graphics-pages-out`), never in the docproc, and the rendered PDF is a
stored distribution whenever the ATR or page-classification reads it. The born-digital lane follows:
`scan_page.docx` (a scan with its caption in a text box) is a mixed document like `scan_page.pdf`, built with the
stand-in, and `tools/e2e/keep_native_assert.py` checks that its page 2 holds the caption and the stand-in's
reading; `photo_text.docx` keeps its text and hands over its rendered PDF for its photo; every digital-convert run
passes `--rendered-out` and `--graphics-pages-out`, and the paradata must name the rendered PDF, stored, exactly
when it is written or returned. `docproc_assert.py` fails a routing entry that carries `graphics` or `tables` and
reads `--expect-graphics-pages` from the hand-over (`--graphics-pages-from`); `e2e_assert.py` takes the forced
pages from the stored docproc's echo (R9) and allows page categories on the forced and graphics pages.
**Status:** superseded by the 11-27 entry above (ARÚP's answers); it superseded the 11-25 entry below for office
documents.
**Why.** A pasted scan holds text the office file does not; the route sends it to the ATR without losing the
file's exact text. The stored docproc is the ATR's for such a document, so what a page shows cannot travel in it.
**Consequence.** The lane needs the digital-convert and ocr-postprocess `test` images of those PRs; until then its
digital-branch run on the hub PR is red, as with #86.

## 2026-11-25 — an office document never goes to the ATR (atrium-digital-convert#9)

**Decision.** digital-convert reads an office document's text from the file in full and routes none of its pages
to the ATR; every page of a document with pages says what it shows besides its text (`graphics`, `tables`, ask
14 of its docproc proposal). The born-digital lane follows: `scan_page.docx` builds alone, its picture page
routed `empty` with one graphic, and `/reformat` hands over its rendered PDF because a page shows a graphic.
The mixed document (H6) moves to `scan_page.pdf`, whose picture page goes to the ATR, with the same stand-in
text. `docproc_assert.py --expect-graphics-pages` checks the pages that show graphics in every case.
**Status:** in the hub's `test` branch with digital-convert v2.0.0-beta.
**Why.** An office document is XML: its text is all there, and the ATR could only read it again from a
rendering. What a page shows is for the pipeline to choose the pages page-classification reads.
**Consequence.** The lane needs the digital-convert `test` branch and image that carry `scan_page.pdf`.

## 2026-11-21 — hub pull requests and dispatch, no push

**Decision.** Both lanes run on hub pull requests that touch their files (the `paths:` of each
workflow), by dispatch, and, for the scanned route, when another workflow calls it. Neither runs on a push
to `main` any more. A pull request runs the `:test` images, as a push did. all-repos-smoke runs by dispatch
only, and the lane-failure issue steps of the formerly scheduled lanes are gone.
**Status:** in the hub's `test` branch.
**Why.** The working agreement of 11 November 2026: CI on pull requests and releases, no scheduled runs
apart from security, no direct pushes to `main`.
**Consequence.** A change to a lane is tested before it merges, not after; a lane that nothing touched does
not run, so a release is preceded by a dispatch of both lanes at `test` (`ci_policy.md`, Releases). The sections [What a pipeline run tests](#what-a-pipeline-run-tests),
[Lane failure issue](#lane-failure-issue), [Schedule](#schedule) and
[Image channel by event](#image-channel-by-event) describe the push and schedule design this replaces.

## 2026-11-16 — the mixed document and the record joined to its docproc (atrium-project#84)

- **The mixed document (H6).** ocr-postprocess builds a record from the ATR's docproc and digital-convert's
  together (`--text-layer-docproc`, `/build_record`'s `text_layer_docproc`). CI has no ATR, so
  `tools/e2e/atr_standin.py` writes one from digital-convert's docproc of `scan_page.docx`: its own blocks
  (two of digital-convert's per block, new ids, no `lines[]`), the forced page 2 read as a figure with an
  OCR child from `fixtures/e2e/mixed/scan_page.page2.txt`, the force echoed in routing (ask 5). The
  born-digital lane builds that record on the command line and through the services; it keeps the text
  layer's lines on pages 1 and 3, each linked to a stand-in block, and the services' CreateAction names
  digital-convert's docproc as not stored (D23). Building from digital-convert's docproc alone still fails.
- **The record joined to its docproc.** `e2e_assert.py --docproc` checks that every page the stored docproc
  routes has a row and no other page has one, that an empty page is `empty` with no line (D29), and that
  every line names a block of the stored docproc (D26). Both lanes pass it; `blank_page.pdf` (a blank
  verso, routed `empty`, no ATR) joins the born-digital cases. The scanned lane runs `docproc_assert.py` on
  its stand-in first; `alto_to_docproc.py` no longer writes a `pages[]` entry for an empty page (H5).
- **H3 on a born-digital record.** Page categories are allowed where the ATR read the page, and refused on a
  page whose text layer was kept.

## 2026-11-14 — both lanes on the route of record schema 2.0 (atrium-project#84)

Since ARÚP's contract of 12 November 2026, digital-convert writes docproc and never the record, the ATR
writes docproc for scanned pages, and ocr-postprocess builds every record from docproc and scores every
line. Both lanes follow that route; what the sections below say about the earlier route (ocr-postprocess's
ALTO stage, the translator stage, digital-convert's refusal of an OCR layer, the stamps in `assembled`)
is history.

- **Born-digital lane.** Per fixture, with its AMČR seed: digital-convert's `-digital` image writes
  docproc; `tools/e2e/docproc_assert.py` checks it against digital-convert's proposal schema (from the
  lane's checkout), the routing of every page (H5) and the absence of run data; ocr-postprocess's batch
  image builds the record (`python3 /app/build_record.py`, through the entrypoint's interpreter rule, so
  no entrypoint override); `e2e_assert.py --require-current-major` checks it. The garbled and OCR-layer
  fixtures are routed to the ATR, and building their record from digital-convert's docproc alone fails
  (`needs_atr`); the merge of a mixed document (H6) came on 11-16 (above). The service case chains `/reformat`
  and ocr-postprocess's `/build_record` and checks both CreateActions.
- **Scanned lane.** No ATR runs in CI, so `tools/e2e/alto_to_docproc.py` wrote a stand-in in the ATR's
  shape for each fixture (`fixtures/e2e/docproc/`, from the same ALTO the page image is rendered from).
  The chain: ocr-postprocess builds the record from it → page-classification adds its categories →
  nlp-enrich reads the record's text (`--text-from-record`) → keyword-extract. The translator is not in
  the chain: `metadata-en` is a record-level job on archiving, and full-text translation is parked.
- **No schedule** (the event-driven CI rule): a push to `main` runs `:test`, a dispatch the tag it names.
  The lane-failure issues reported scheduled runs only, so their steps went too.

## The scanned-document lane (e2e-pipeline-smoke.yml)

### What a pipeline run tests

The note above `concurrency:` (issue #10; corrected 2026-08-06). It explains why a run against
`latest` validates the last release, and why the default is still `latest`.

> WHAT THIS RUN IS ACTUALLY TESTING (issue #10)
>
> The stages below are PUBLISHED CONTAINER IMAGES, and `docker-tool.reusable.yml` moves
> `:latest` only on a version-tag push:
> `type=raw,value=latest,enable=${{ startsWith(github.ref, 'refs/tags/v') }}`
> A branch push publishes `sha-*` and `:test`, but never `:latest`.
>
> NOTE (corrected 2026-08-06): issue #10 added the `:test` TAG RULE, but until the
> `build-and-push` job gate was widened in the same round, that rule could never fire —
> the job ran only on `refs/tags/v*` or a `release` event, and `type=raw,value=test` is
> enabled only when `github.ref == 'refs/heads/test'`. The two conditions are mutually
> exclusive, so a branch push published NOTHING AT ALL, not even `sha-*` (that tag rule
> lives in the same job). Six green `test` pushes in llm-enrich on 2026-08-06 produced no
> image. The gate now includes `push` to `refs/heads/test`, which is what makes both this
> line and the `sha-<short>` claim below true.
>
> So with `image-tag: latest` this workflow validates THE LAST RELEASE of each tool, while
> being triggered by hub pushes and a cron. A defect it finds cannot be cleared by fixing
> the source: the owning repo has to cut a release before this can go green. That is not a
> flaw in the gate — it is the gate correctly reporting what is deployed — but it must be
> read that way, or a red run looks like "the pipeline is broken" when it means "the
> released images are older than the fix".
>
> Demonstrated 2026-08-06 (run 31075185518): the schema gate rejected
> `entities[].type_cnec: null` from nlp-enrich. The fix was already on `test`; `:latest`
> still pointed at the pre-fix v0.18.2, so no source change could have greened the run.
>
> Pass `image-tag: test` (workflow_dispatch) to validate what is about to be released
> instead. Flipping the DEFAULT to `test` is deliberately not done here: `:test` starts
> being published only once each repo has pushed a branch commit under the issue #10
> docker-tool change, so the tag does not exist for every repo yet. Flip it once
> `docker pull ghcr.io/ufal/atrium-<tool>:test` succeeds for every tool.

### Fixture choice

Above the workflow `env:` (W3; roadmap S6, atrium-project#69).

> W3's parameterised E2E (roadmap S6, atrium-project#69): five fixture pairs exist and
> one was ever used. Push and schedule runs have no inputs, so they keep CTX000000003.

### Hub checkout

Above "Checkout ATRIUM Hub Repository": why the lane uses the default checkout and not `v1`
(changed 2026-09-11; the born-digital lane changed on 2026-08-18, see
[its section](#hub-checkout-born-digital-lane)).

> NOT `repository: ufal/atrium-project` + `ref: v1`, which is what this step did
> until 2026-09-11 — the same defect e2e-digital-smoke.yml removed on 2026-08-18
> and recorded at length above its own checkout. This workflow LIVES in the hub,
> so the default checkout already gives the hub AT THE COMMIT BEING TESTED.
> Pinning it meant the workflow file came from the ref being run while
> `fixtures/e2e/` and `tools/e2e/e2e_assert.py` came from wherever `v1` pointed:
> a self-referencing checkout validated by tooling other than the tooling that
> ships with it, which is exactly what a smoke test must not do.
>
> It failed loudly once the `v1` tag was deleted (run 34591132140 — the fetch of
> `+refs/tags/v1*` matched nothing and checkout exited 1). That is the good
> outcome: a latent version skew surfaced as a hard error instead of quietly
> asserting today's pipeline against a tag's fixtures.
>
> Same reasoning codeql.yml and pre-commit.yml already record for preferring
> `uses: ./…` over `@v1`.

### TEITOK output

Above "Write nlp-enrich e2e config" (2026-09-23).

> SAVE_TEITOK=true (2026-09-23): the fixtures README advertises "... -> TEITOK", and
> the record's pages[].teitok_surface / entities[].teitok_ref are ids INSIDE that file,
> so with it off the lane checked references to a file nobody wrote. nlp-enrich's
> stats stage validates its own XSD before it finishes; the assert step below checks
> that the file and the record agree (--teitok-dir).

### Hugging Face model cache

Above "Cache HuggingFace models (Stage 1)" (2026-08-06), and on the `HF_TOKEN` of Stage 1.

> ── HuggingFace model cache (2026-08-06) ────────────────────────────────
> Stage 1 pulled `timm/regnety_160.swag_ft_in1k` from the Hub on EVERY run,
> anonymously and with no cache, and started failing on it:
>
> ```text
>   429 Client Error: Too Many Requests for
>   https://huggingface.co/timm/regnety_160.swag_ft_in1k/resolve/main/config.json
>   -> OSError: We couldn't connect to 'https://huggingface.co' ... and couldn't
>      find them in the cached files.
> ```
>
> (run 31116677390). Anonymous Hub requests share a low rate limit, and this
> workflow runs on push plus a 3-daily cron in a repo that also runs other
> model-pulling jobs — so the limit is reachable through ordinary use, not
> abuse. It surfaces as an OSError deep inside transformers, which reads like a
> broken image rather than a throttle; that misdirection is half the cost.
>
> Two independent mitigations, because either alone can still fail:
>   * the cache means a WARM run makes no Hub request at all;
>   * HF_TOKEN (optional) raises the limit when the cache misses — a new model,
>     or the 7-day eviction of an unused GitHub cache entry.
>
> The pc image declares HF_HOME=/cache/huggingface and runs as uid 10001, so the
> host directory is mounted there and made writable before the container starts.

> Optional. Absent -> anonymous, which is what hit the 429; present -> a much
> higher limit. Add an HF_TOKEN repository secret to harden this further.

### Stage 2: ocr-postprocess

Above "Stage 2 - OCR Postprocess": the removed `/bin/sh -c` shim (roadmap B9; #50, #62) and the
removed source checkout (#77 D).

> (B9 / #50, #62) Runs the image AS BUILT: no entrypoint override, and nothing
> fetched or installed at run time. This step used to wrap the stage in a
> `/bin/sh -c` shim that pulled `alto-tools` from a moving
> `refs/heads/master.zip` INSIDE the already-published image — overriding that
> image's own commit pin at the moment of testing it, so whatever the lane
> proved, it was not a property of the artefact we ship.
> ocr-postprocess (named alto-postprocess until 2026-10-01) vendored the two alto-tools code paths it used (its
> `alto_tools.py`, Apache-2.0), so there is nothing left to fetch and no `PATH`
> to re-export. `ENTRYPOINT ["python", "run_pipeline.py"]` (its Dockerfile,
> stage `base` — the unsuffixed tag pulled here) now runs the stage, with the
> arguments below appended to it, as in Stage 1.
>
> The image's own WORKDIR (/app) and code run (#77 D): no source checkout, no `-w`.
> Every path the stage reads or writes is absolute under /workspace (the config above).

### Stages 3 and 4 entrypoints

Above "Stage 3 - Translator": the removed entrypoint overrides (B9, #62).

> (B9 / #62) Stages 3 and 4 (and the former stage 5) each used to replace the image's entrypoint with a
> command BYTE-IDENTICAL IN EFFECT to the entrypoint it replaced. Three exact
> no-ops: they cost nothing at runtime and everything in assurance, because the
> lane then reported that it never exercised a real entrypoint -- while silently
> doing so in all three cases. Deleting them changes no behaviour and makes the
> lane honest about what it tests. Stage 1 has always had this shape.
>
> ```text
>   stage 3  translator  ENTRYPOINT ["python", "main.py"]          (base)
>   stage 4  nlp-enrich  ENTRYPOINT ["python", "run_pipeline.py"]  (base)
> ```
>
> SAFE AGAINST `:latest`, NOT JUST `test`. This lane defaults to the RELEASED
> image set (see the header note), so the deletions are only sound if the
> PUBLISHED images carry those entrypoints. Checked at each repo's newest release
> tag before landing: translator v0.10.5 and nlp-enrich v0.20.1 -- both declare exactly the
> lines above. (The former stage 5 is gone: see "Keyword Extract" below.)
>
> THE TRAP, and the one way to get this wrong: with the interpreter forced as the
> entrypoint, `main.py` was argv[1] TO PYTHON. Without it, ENTRYPOINT already
> supplies the script, so leaving `main.py` here would pass it as an argument TO
> main.py. Stages 3 and 4 therefore drop the script name along with the override;
> None of this is visible to YAML linting -- only to a run.
>
> The relative script names in those entrypoints resolve from the image's own
> WORKDIR (/app): the lane runs the code the image carries, not a checkout of the
> repository's default branch (#77 D; it used to pass `-w` into such a checkout, so a
> change that never reached the image still passed).
>
> tests/test_e2e_entrypoints.py is what stops a silent override returning.

### Keyword extract, statistical kind

Above "Keyword Extract (statistical kind)" (atrium-keyword-extract#1; atrium-project#73).

> ── Keyword Extract (atrium-keyword-extract#1) ───────────────────────────────────────
> Both keyword kinds moved out of nlp-enrich and llm-enrich into keyword-extract, whose one
> service is `POST /extract_keywords`. nlp-enrich's Stage 4 above no longer extracts
> keywords (`--stages manifest udp nt stats`), so this step is where the statistical kind
> is exercised: the production image, run as built (no entrypoint override), is handed the
> record Stage 4 wrote and must answer with keywords carrying a method and a score.
>
> Since keyword-extract v1.2.0-beta the statistical kind writes the record's `keywords`
> block (atrium-project#73), so the record it returns is `5_kw_stat.json`, the controlled
> step's input. An older image answers without the record: a warning, decided by the
> image's own /info version, so a newer image that drops the record fails. YAKE is
> requested here because KeyBERT would pull a sentence-transformers model from the Hub on
> every run (the 429 documented above): an explicit test choice, not the service default.
>
> The image is published from keyword-extract's first release (`latest`) or its first
> `test` push. Until then a missing image is a warning, and an error on the scheduled run,
> which is what is there to notice a stage that never got an image.

### Keyword extract, controlled kind

Above "Keyword Extract (controlled kind, OpenRouter)" (atrium-keyword-extract#1, #2).

> ── Keyword Extract, the controlled kind (atrium-keyword-extract#1, #2) ─────────────────
> The same production image, started with an LLM backend: the record after the statistical
> kind (`5_kw_stat.json`, or Stage 4's when the image predates it) goes in, and the record
> with keyword-extract's `enrichment` block (and `entities[].pid`) beside `keywords` comes out
> as `5_kw.json`. This is the one step of the lane that calls a paid, third-party model, so:
>   * it needs the OPENROUTER_KEY secret; without it the step is skipped with a warning, and
>     with an error on the scheduled run, which is there to notice a check that stopped;
>   * it makes one call per line the service sends, so it runs only on records of at most
>     E2E_CONTROLLED_MAX_LINES such lines (the two multi-page fixtures have hundreds);
>   * the model is `openrouter-model` (default openai/gpt-4o-mini). What it answers is
>     reported, not asserted: provider drift must not flap the gate. What is asserted is the
>     contract: the backend started, the call succeeded, the block is stamped by
>     keyword-extract, and the response's CreateAction is the stamp's run (atrium-project#71).
> keyword-extract's own live lane (controlled-live.yml) runs the same kind against a fixed
> record; this one is what proves it on the record the rest of the chain produced.

### Lane failure issue

Above "Open or update the lane's issue on scheduled failure" (atrium-project#81).

> One open issue per ongoing breakage, commented on each recurrence (atrium-project#81):
> the step used to open a new issue on every failing run, every third day.

## The born-digital lane (e2e-digital-smoke.yml)

### Why a separate lane

The file header (W10, issue #10), first part: why the born-digital branch cannot be a stage of the
scanned lane, and where the semantic stage went (2026-10-01, atrium-keyword-extract#1).

> atrium-project — E2E smoke for the BORN-DIGITAL branch (W10, issue #10 tail).
>
>     digital-convert
>
> One stage. This is a SIBLING of e2e-pipeline-smoke.yml, not a stage bolted onto it, and the
> data flow is what forces that — every scanned stage is structurally unreachable from a
> born-digital record:
>
> ```text
>   pc          needs a page image; a born-digital PDF has none, and no raster step
>               exists to make one.
>   ocr         MUST NOT run. atrium_document's `_assert_origin_consistent()`
>               refuses every positional `pages`/`lines` write against a record whose
>               `source.origin` is `digital-born-*`, pinned by
>               `test_without_needs_ocr_alto_is_still_refused`. Chaining ocr-postprocess
>               here would assert that the ownership rule is broken. (The one write it
>               lets through is a scoring-only merge of `SCORING_FIELDS`, ocr-postprocess's
>               `POST /score_record` — atrium-digital-convert#4 W3 — which adds no rows.)
>   translator  needs `PAGE_ALTO/`, which is ocr-postprocess's split output.
>   nlp         needs the DOC_LINE_CATEG classify CSV *and* `INPUT_ALTO_DIR`.
> ```
>
> The semantic stage that used to follow the converter here (llm-enrich's `/extract_keywords`
> over the record) moved with all keyword extraction to keyword-extract on 2026-10-01
> (atrium-keyword-extract#1). Its controlled kind joins this branch as a second stage when it
> ships there, reading the converter's record exactly as the old step did.
>
> `digital-convert` is this branch's ORIGINATOR — like page-classification on the
> scanned branch, it takes no `--document-json` baseline, it creates the record.

### What only this lane covers

The header, continued: the §1a arbitration, digital-convert#18 (Cases 4-6) and the service (Case 7,
atrium-digital-convert#2 H.1).

> ── What this covers that nothing else does ─────────────────────────────────────
> The §1a arbitration. A born-digital record normally locks ocr-postprocess (named
> alto-postprocess until 2026-10-01) out of `pages`/`lines` entirely; the ONE thing that
> re-authorises it is the converter setting `needs_ocr: true` — "there is a text layer here
> and I do not trust it". That handoff is the whole reason two originators can coexist, and
> until this workflow it was covered only by unit tests inside a single repo. Case 2 below
> asserts it against a real published image.
>
> ── And what digital-convert#18 added (Cases 4-6) ───────────────────────────────
> The converter stopped flattening: DOCX pages, headings, running headers/footers and
> footnotes in `lines[].style`, tables joined to their lines, two-column PDFs in
> reading order, and a PDF whose text layer is a prior OCR run refused (exit 3) rather
> than recorded as born-digital. Cases 4-6 smoke those through the published image.
> They run only when BOTH halves carry #18 — the generator that makes the fixtures and
> the image that converts them — because the two come from different places (below).
>
> ── And the service (Case 7, atrium-digital-convert#2 H.1) ──────────────────────
> Cases 1-6 run the `-digital` CLI image. The AMČR route calls the `-api` image's
> `POST /reformat`, so Case 7 asserts the contract once more through the service: the
> seed's identity, the run's CreateAction (atrium-project#71 R2), the `needs_ocr` /
> `text_layer` verdict, and the two refusals the route acts on (422
> `source_digest_mismatch`, 422 `ocr_text_layer`).

### Generated fixtures and sequencing

The header, end: the fixture generator, and when the images exist (the repository was created on
2026-10-01, atrium-project#72).

> ── Fixtures are GENERATED, never committed ─────────────────────────────────────
> `atrium-digital-convert/tests/fixtures/digital/make_fixtures.py` is a deterministic,
> pure-stdlib PDF/DOCX generator with sha256-pinned outputs — same design as this
> repo's own `tools/e2e/render_alto_page.py`, and it needs no Pillow, reportlab or
> pypdf. `--manifest` is pointed at the work dir on purpose: the generator REWRITES
> its manifest by default, and writing into a checkout mid-run is exactly the
> tree-mutation the docker reusable's `assert-clean-tree` now fails on.
>
> ── Sequencing ──────────────────────────────────────────────────────────────────
> The repository was created on 2026-10-01 (atrium-project#72), and its images are published
> under its own name: `ghcr.io/ufal/atrium-digital-convert-digital`. Until its first `test`
> push or release there is no image at any tag, and the preflight says `MISSING` rather than
> dying on a `denied` from the daemon. The predecessor's `atrium-llm-enrich-digital` images
> stay where they are for consumers pinned to them, and are no longer tested here.
>
> The `:test` channel moves on a push to the `test` branch (the `build-and-push` gate at `v1`
> of docker-tool.reusable.yml); `:latest` moves only on a release tag.

### Schedule

On the `cron:` of the schedule.

> 06:00, clear of e2e-pipeline-smoke.yml (02:00) and all-repos-smoke.yml (04:00).
> Three heavy jobs on one cron contend for runners and interleave three unrelated
> failure reports into one digest window.

### Image channel by event

Above `IMAGE_TAG` in the workflow `env:` (2026-08-18).

> Channel by EVENT, not one flat default (2026-08-18).
>
> `inputs.image-tag` is empty on every non-dispatch event, so `|| 'latest'`
> meant a PUSH smoked the RELEASED image. For `-digital` that is a guaranteed
> red — `:latest` exists only once a release tag carrying the digital build
> target is cut — and this workflow's own file is on the `paths` filter above.
> So every edit to this file re-ran it against an artifact the edit could not
> possibly have produced. Run 32130934621 is precisely that: a push of the
> workflow's own repair, failing on a missing release image.
>
>   push      -> `test`. A code push asks "does what we are about to release
>                still hold?", which is the pre-release channel's whole job.
>   schedule  -> `latest`. The nightly's job is the opposite question: does the
>                artifact consumers actually pull still work?
>   dispatch  -> whatever was chosen.

### Hub checkout, born-digital lane

Above "Checkout hub (fixtures, assert script)": why the lane uses the default checkout and not `v1`
(changed 2026-08-18).

> NOT `repository: ufal/atrium-project` + `ref: v1`, which is what this
> step did until 2026-08-18. This workflow LIVES in the hub, so the default
> checkout already gives the hub — pinning it to `v1` meant the workflow file
> came from the ref being run while `tools/e2e/e2e_assert.py` came from a tag
> cut 2026-08-06, and the two had already diverged:
>
>   `git show v1:tools/e2e/e2e_assert.py | grep -c expect-needs-ocr`  ->  0
>
> `--expect-needs-ocr` does not exist at v1, so the "Assert the needs_ocr
> handoff" step below would have died on `unrecognized arguments` the moment
> the image problem in front of it was cleared. v1 does not contain this
> workflow file at all, which is the tell: a self-referencing checkout pinned
> to a tag that predates the thing doing the checking.
>
> Same reasoning codeql.yml and pre-commit.yml already record for using
> `uses: ./…` over `@v1` — a ref being tested must be validated by the tooling
> that ships with it.

### Fixture generator checkout

Above "Checkout atrium-digital-convert (fixture generator only)".

> digital-convert is checked out ONLY for its fixture generator. The converter
> itself runs from the published image, which is the thing under test.
>
> The ref follows the image CHANNEL: `:test` is built from digital-convert's `test`
> branch, so the generator comes from there too. Every other channel takes the default
> branch, which is NOT the same thing as `:latest` — `:latest` moves only on a release
> tag, and the default branch can run ahead of it. That gap is why Cases 4-6 below also
> probe the image instead of trusting the fixture list; an empty ref is the checkout
> action's default branch.

### GHCR login

Above "Log in to GHCR".

> `packages: read` has been granted by this job since it was written, and
> nothing ever used it — every step went straight to `docker run`, which for
> an unauthenticated daemon can only reach PUBLIC packages. The other four
> ATRIUM images are public, so the sibling smokes get away with it; a GHCR
> package is PRIVATE on creation, so the first pull of a newly published
> image fails with `denied` no matter who is asking.

### Preflight

Above "Preflight - confirm the images exist at the requested tag", and the failed run that prompted it.

> ── Preflight: is there anything to test? ────────────────────────────────
> Run 31930694882 failed as:
>
> ```text
>   docker: Error response from daemon: Head
>   "https://ghcr.io/v2/ufal/atrium-llm-enrich-digital/manifests/latest": denied
>   (the predecessor's package; the same applies to atrium-digital-convert-digital)
> ```
>
> which reads as a permissions problem and is not one. At the time `-digital`
> had never been published at ANY tag, for two independent reasons (both
> resolved since, and kept here because they are what a MISSING below means):
>
>   * `:latest` moves only on `refs/tags/v*` (docker-tool.reusable.yml,
>     `type=raw,value=latest,enable=${{ startsWith(github.ref, 'refs/tags/v') }}`).
>     The `digital` build target was added to llm-enrich's docker.yml in
>     57d8073 (2026-08-06), after the then-newest tag v0.5.2. Every llm-enrich
>     release from v0.6.0 (2026-08-19) on carries it, so `-digital:latest` exists.
>   * The `:test` channel needed the `build-and-push` gate that admits `push` to
>     `refs/heads/test` to be at the `v1` tag the tool repos call. It is at `v1`
>     now; before that move a `test` push published nothing at all.
>
> So a MISSING here means: no release (for `latest`) or no `test` push since the
> gate reached `v1` (for `test`), or a package visibility problem (below).
> Failing here, by name, beats failing four steps later on a daemon error that
> names the wrong cause.

### Case 3: enrichable content

Above "Stage D1c - digital-convert (enrichable content)" (issue #49).

> ── Case 3: a record the semantic stage can actually read ───────────────
> enrichable.pdf — one page of diacritic-free Czech archaeological prose.
>
> This case exists because of run 34090340995 (issue #49). The semantic stage that used to
> follow the converter (now keyword-extract's controlled kind) was fed
> `minimal.document.json`, and minimal.pdf reads "Excavation report, block one,
> line one." — placeholder text chosen to make BLOCK BOUNDARIES reviewable, carrying
> no site, find, method, period or material. the LLM stage's own document-level prompt
> tells the model "If the document has no archaeologically relevant passages, return
> an empty items list", so `records enriched: 0` was the model obeying it. The smoke
> was asserting a semantic outcome against a fixture built to pin bboxes, and the
> failure it reported ("'enrichment' block missing") named neither cause.
>
> minimal.pdf keeps its two jobs from Case 1 and is deliberately NOT rewritten: its
> bytes are a geometry golden, and one fixture serving both a geometry and a semantic
> contract is how the two got confused. Asserting the born-digital contract on this
> record before D2 also proves the new fixture is a clean born-digital input rather
> than something D2's result could be blamed on later.

### Cases 4 to 6

Above "Probe the converter for the digital-convert#18 contract".

> ── Cases 4-6: the digital-convert#18 layout and refusal contract ─────────────
> Two things must both be true, and they come from different places:
>
>   * the IMAGE converts them — probed from its own `--help`, because `--engine`
>     arrived with #18 and a tag name says nothing about what is inside it;
>   * the GENERATOR made the fixtures — rich.docx, two_column.pdf and ocr_layer.pdf
>     exist only from digital-convert c3575f5 on.
>
> Either one missing SKIPS the case with a notice rather than failing: the nightly
> on `:latest` = v0.7.0 has the new generator (default branch) and the old image,
> and asserting #18 against a release that predates it would be red for a reason no
> commit could fix. Once a release carries #18, the probe turns the cases on by
> itself — nothing here needs editing.

### Lane failure issue, born-digital lane

Above "Open or update the lane's issue on scheduled failure" (2026-08-18; atrium-project#81).

> De-duplicated as of 2026-08-18, and since atrium-project#81 through the shared action
> every scheduled lane uses: one open issue per ongoing breakage, commented on each
> recurrence. The legacy marker keeps an issue this step opened before the move.
