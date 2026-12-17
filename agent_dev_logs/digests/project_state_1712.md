# ATRIUM cross-repo state — 17 December 2026: ARÚP's answers, cluster run 7678818, the round `test-schema-adapt`

> _Written 2026-12-17 against the heads fetched that morning (below) and the local round `test-schema-adapt`, which is
> not pushed. Previous snapshot: [`project_state_0612.md`](project_state_0612.md)._

## §0 In short

- All 2.1.0-beta releases are out (12-15). On 12-16 the chain run's fixes merged into `test` (#121, digital-convert#50,
  nlp-enrich#70, ocr-postprocess#41) and the five service specs were re-exported for the re-vendored record schema
  (page-classification#101, keyword-extract#35, translator#89); every check was green at the merges.
- motyc answered on 12-17 (#84, #77, digital-convert#5, ARUP-CAS/aiscr-docs-pipeline#13, #21, #22): see
  [`docproc-1.1.digest.md`](docproc-1.1.digest.md) and [`84.digest.md`](84.digest.md).
- Cluster run 7678818 (12-16 19:03 → 12-17 01:15) ran on the `test` heads before those merges; its tool faults are
  fixed, except NameTag's single request (built now) and the ATR's own (next round).
- This round, one pull request per repository, branch `test-schema-adapt` → `test`: docproc 1.1 at `7ce06fc`, the
  shared `atrium_assemble.py`, NameTag in chunks, the reader's line-break guard, docs, and these logs.

## §1 The heads (fetched 12-17)

| Repository          | `test` (= default)                      | `research`                                         |
|---------------------|-----------------------------------------|----------------------------------------------------|
| hub                 | `94b01ff` (two docs commits after #121) | —                                                  |
| digital-convert     | `2e7e019` (#50)                         | `0c8e2a3` (#49)                                    |
| ocr-postprocess     | `cfbe912` (#41)                         | `cf05c36` (#40)                                    |
| nlp-enrich          | `c6351a4` (#70)                         | `3b2326a`                                          |
| page-classification | `f48415e` (#101)                        | `6b1928d` (#100)                                   |
| keyword-extract     | `fec792d` (#35)                         | `c86d1ce` (#36; Docker smoke hit Docker Hub's 429) |
| translator          | `883a801` (#89)                         | `ddb00a4` (#88)                                    |

`v1` = `4b1c8f8` (#121); every tool pins it. The five other `research` branches still carry the record schema before
#121 with its matching spec; they take the new one at their next sync.

## §2 The round `test-schema-adapt`, per repository

| Repository          | Code                                                                                                                                                                                                                    | Docs and logs                                                                                                    |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| hub                 | the digital lane on one schema (`7ce06fc`), `docproc_assert` without `--flow-schema`; shared `atrium_assemble.py` + `test_atrium_assemble.py` (MANIFEST 29 files, `ruff.toml`); `tools/e2e/docproc_assemble.py` its CLI | status, pilot, pipelines, schemas, architecture, workflow pages; 84, 77, docproc-1.1, this file, DEVLOG, exports |
| digital-convert     | `7ce06fc` vendored; `bboxPrecision: absent` on box-less blocks; one schema; flow profile removed; spec re-exported; re-vendor                                                                                           | README-level docs, paradata reference; 5, doc-schema-v2, DEVLOG, #5 export                                       |
| ocr-postprocess     | `7ce06fc` vendored, one schema, release bundle; a line with a line break fails by page and block; the p. 28 cell tests; re-vendor                                                                                       | service README, usage; doc-schema-v2, 14, DEVLOG                                                                 |
| nlp-enrich          | NameTag in requests of whole sentences under `NAMETAG_CHUNK_BYTES` (1,000,000), a `split` note; re-vendor                                                                                                               | limits table, configuration, how-it-works; doc-schema-v2, DEVLOG                                                 |
| page-classification | re-vendor (`ruff.toml` count 29, known-first-party)                                                                                                                                                                     | README (Q4); doc-schema-v2, DEVLOG                                                                               |
| keyword-extract     | re-vendor                                                                                                                                                                                                               | README (v1b statistical); doc-schema-v2, DEVLOG                                                                  |
| translator          | re-vendor                                                                                                                                                                                                               | README (backend later), development tree; doc-schema-v2, DEVLOG                                                  |

The vendored test defines its schema check only where a repository has the docproc schema, so no skip ceiling moves.
The landing cards are regenerated (`v2.1.0-beta`, the research chip) for each tool's `gh-pages`.

## §3 After the round

1. Merge the hub (digital-convert's right before or with it); move `v1`; each tool runs `scripts/revendor_shared.sh
   --repo <tool>` and `scripts/pin_hub_reusables.py`, then merges when green.
2. Push the six landing cards to the tools' `gh-pages`.
3. The next releases with curated notes; the job's refinements and the cluster rerun; then `doc-schema-v2`.
4. Next round (ARÚP part): the aiscr-atr pull requests; the cluster helper's session: the #22 figure-text measures and
   the #20 positions with large plan sheets.

## §4 Removed in the round

`git rm` in digital-convert: `schemas/docproc/1.1/docproc.flow.schema.json`, `tools/docproc_flow.py`; in
ocr-postprocess: `schemas/docproc/1.1/docproc.flow.schema.json`.
