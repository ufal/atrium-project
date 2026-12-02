# ATRIUM XML translator: Galaxy tool

**Status:** handed to DARIAH for testing; further Galaxy work is parked during the AMČR pilot. Refreshed on
2026-11-28 to the `2.0.0-beta` batch image (record schema 2.0, paradata 3.0; atrium-project#84), and on 2026-12-02
to `2.0.1-beta`.

`translator.xml` runs the batch image of [ufal/atrium-translator](https://github.com/ufal/atrium-translator) at
release `2.0.1-beta` (`ghcr.io/ufal/atrium-translator:2.0.1-beta`). It translates one XML document per job, an
AMČR metadata record or an ALTO page, and writes it back with its structure unchanged. A collection maps over the
tool, one job per document.

The image's entry point runs Galaxy's job script (since `1.7.8-beta`) (`docker run IMAGE /bin/sh
tool_script.sh`), through the hub-canonical `container_entrypoint.py`; earlier images fail with exit 2. (`v1.7.6-beta`
and `v1.7.7-beta` were tagged on commits that could not be released, and never were.) **The tag must be pushed and its images published before this
wrapper can run.**

## Inputs, parameters, outputs

| Inputs     | the document (`xml`); for metadata, the XPath list (`txt`, required) and an optional XML schema (`xml`); an optional vocabulary (`csv`); an optional baseline record (`json`)         |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Parameters | metadata or ALTO; source language (detected, or named) and the fallback for detection; target language; replace or append; the vocabulary (bundled, own, none); fast alignment (ALTO) |
| Outputs    | the translated document (`xml`); the translation log (`csv`); paradata (`json`); the record (`json`), only when one was sent, unchanged                                               |

- **Names.** The document is linked as `<element identifier>.xml` or `.alto.xml`; known extensions in the
  identifier (`.xml`, `.alto.xml`, and image extensions from OCR) are dropped. The log and the record are named
  after it.
- **Settings.** Every setting is passed on the command line, with an empty `--config`: the image's `config.txt`
  names paths relative to `/app`, and Galaxy starts the job in its own directory.
- **Fields.** In metadata mode the XPath list is a required input: the list comes with each job, and the tool has no
  default (D34, [atrium-project#84](https://github.com/ufal/atrium-project/issues/84)). AMČR's list comes from AMČR;
  the translator's [`amcr-fields.example.txt`](https://github.com/ufal/atrium-translator/blob/test/amcr-fields.example.txt)
  is a template of one, not that list ([translator#61](https://github.com/ufal/atrium-translator/issues/61)). Up to
  `1.7.8-beta+galaxy0` the wrapper offered the image's `/app/amcr-fields.txt` as a bundled list; images from v2.0.0
  ship none.
- **Backend.** Only `lindat` (LINDAT CUBBITT, no key). The `openai_compatible` backend needs an API key, which would
  come through Galaxy's user credentials; not offered yet.

## Network

Every job calls the LINDAT translation service; with a vocabulary, LINDAT UDPipe too. The fastText
language-identification model is in the image. The tests need the same access.

## Tests

```bash
planemo lint translator.xml
planemo test --docker --galaxy_branch v26.1.1 translator.xml
```

Three tests: an AMČR record, Czech to English, with the template field list and the bundled vocabulary; an ALTO
page, the language detected, the translation appended (`ALTERNATIVE PURPOSE="translation:en"`); German to Polish,
a pair LINDAT has no model for (exit 1, nothing translated). `test-data/` holds the translator's own test fixtures
and its template field list, `amcr-fields.example.txt` (MIT).

## Licences

The code is MIT. The fastText model is CC BY-NC 4.0; the paradata of each run lists the components and their
licences, and no licence of an output is computed.
