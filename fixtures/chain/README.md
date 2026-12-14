# A chain sample — `CTX000000003` through four tools

One document through the AMČR pilot's route, run with each tool's code at the version and commit its paradata name
(`tool_version`, `runner_ref`): the record built from docproc and each tool's step on it, with the paradata 3.0 of
every step. It is what the
[E2E pipeline lane](../../.github/workflows/e2e-pipeline-smoke.yml) checks on every run, kept as files: the lane
uploads its own only when it fails.

The input is the lane's default fixture, [`../e2e/docproc/CTX000000003.atr.docproc.json`](../e2e/docproc/), the ATR
stand-in as it was before docproc 1.1 (version 1.0: the paradata here name that file by its SHA-512, `d57259f6…`; the
fixture now holds its 1.1 form, so the chain is recorded evidence of the earlier run, not of the current file), and the page image rendered from [`../e2e/ALTO/CTX000000003.alto.xml`](../e2e/ALTO/) by
[`tools/e2e/render_alto_page.py`](../../tools/e2e/render_alto_page.py). The steps ran from each tool's checkout on
ÚFAL's cluster, with the same arguments as the lane's images, and the files are as the tools wrote them (the
whitespace hooks leave this folder alone, so the SHA-512s in the paradata still match):

| Step                | What ran                                                                                     | Files in `CTX000000003/`                                |
|---------------------|----------------------------------------------------------------------------------------------|---------------------------------------------------------|
| ocr-postprocess     | `build_record.py` on the docproc: the record, every line scored                              | `records/1_record.json`, `paradata/ocr-postprocess/`    |
| page-classification | `run.py -f <page image> -rev v4.4` with the record: `page_categories` and the page rows      | `records/2_pc.json`, `paradata/page-classification/`    |
| nlp-enrich          | `run_pipeline.py --text-from-record` on LINDAT: lemmas, entities, the TEITOK file            | `records/3_nlp.json`, `teitok/`, `paradata/nlp-enrich/` |
| keyword-extract     | `keywords.py -m keybert --per-page` on the record: the `keywords` block                      | `records/4_kw.json`, `paradata/keyword-extract/`        |

Each step's paradata name the record it read and the record it wrote by `atrium/document-json` and SHA-512, with the
blocks and fields written. The last record passed
[`tools/e2e/e2e_assert.py`](../../tools/e2e/e2e_assert.py) against the docproc, and the record with all four steps'
paradata passed [`tools/ci/rocrate_check.py`](../../tools/ci/rocrate_check.py) (RO-Crate 1.2, Process Run Crate 0.5);
the crate it built is in `crate/`. It has one action per step: nlp-enrich ran as four stages and their pipeline
run, and the stages fold into the pipeline run (atrium-project#84 Q23).

`merged/` is what [`scripts/merge_paradata.py`](../../scripts/merge_paradata.py) writes from the eight run files,
with the last record and the TEITOK file as the stored versions:

* `merged/job/` holds the job crate, with one block per service;
* `merged/paradata/atrium/document-json/` holds the record's paradata: the four steps of its chain, in order;
* `merged/paradata/atr/teitok-xml/` holds the TEITOK file's paradata: nlp-enrich.

The docproc came from the ATR stand-in, which wrote no paradata here, so it has none.
[`tests/test_merge_paradata.py`](../../tests/test_merge_paradata.py) rebuilds `crate/` and `merged/` byte for
byte. It also checks that adding the runs one by one, merging them at the end, and a mix of the two all give
the same files.

```bash
python3 scripts/merge_paradata.py --job-dir fixtures/chain/CTX000000003 --doc-id CTX000000003 \
    --out fixtures/chain/CTX000000003/merged \
    --store atrium/document-json=fixtures/chain/CTX000000003/records/4_kw.json \
    --store atr/teitok-xml=fixtures/chain/CTX000000003/teitok/CTX000000003.teitok.xml
```

The outputs made through LINDAT (the linguistic layer, the entities, the TEITOK file) are samples of the format: AMČR
does not publish such outputs until LINDAT's terms are settled
([atrium-project#78](https://github.com/ufal/atrium-project/issues/78)).
