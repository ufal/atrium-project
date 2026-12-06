"""Shared repo facts for the #57 landing-card generator.

Every value here was read out of the repository tree, not invented: titles from each
README's `#` line, taglines from the GitHub repo description, chips from each README's
own badge block, default branches from the repo metadata (first read 2026-09-18;
re-read 2026-10-07 for the repositories of the 1 October split; the digital-convert and
keyword-extract titles 2026-10-22, the nlp-enrich, page-classification and translator titles
2026-10-25, after their READMEs moved to the #79 skeleton; all six titles and roles 2026-11-21, after
the documentation round for the AMČR pilot's route; the taglines 2026-11-28, after release
2.0.0-beta, from each README's lead, since the GitHub descriptions lag it; the translator's tagline and role
2026-12-06, after the research split). The
Python chip follows the version the images and CI use; a README badge that lags it is a
finding for that repository, not a reason to publish the old value.

`docs_path` is the tool's workflow page on the hub site (the card's "In the ATRIUM workflow"
button); the card's "Documentation" button opens the repository's own README. Since atrium-project#79
(2026-10-25) a tool's guides and references live in its repository, so the hub keeps no
tool sections. The "SSH OMP" chip links the tool's SSH Open Marketplace record (#4).

`release` is the tool's current release (a chip linking its GitHub release); the "experiments" chip links the
tool's `research` branch, which holds what left its releases in 2.1.0-beta. `lane` is
`chain` (the AMČR pilot's route, drawn in `stage` order) or `record` (a record-level job, drawn
apart: the translator); `beside_atr` draws a stage beside the ATR rather than after it.
"""

RELEASE = "v2.1.0-beta"

HUB = "atrium-project"
HUB_SITE = "https://ufal.github.io/atrium-project"
ORG = "https://github.com/ufal"

# The order of the AMČR pilot's route (the hub's Pipelines page, "The route through the
# pipeline"): digital-convert or the ATR gives the layout, ocr-postprocess builds the record,
# the others add to it; the translator runs apart, when a record is archived.
REPOS = [
    {
        "slug": "atrium-digital-convert",
        "short": "digital-convert",
        "docs_path": "workflows/digital-convert/",
        "stage": 1,
        "default_branch": "main",
        "title": "Born-digital documents into docproc layout",
        "subtitle": "PDF · DOCX · ODT · ODS · XLSX · RTF · DOC · XLS → docproc, a verdict per page",
        "release": RELEASE,
        "lane": "chain",
        "tagline": "Reads the text of born-digital PDFs and office files into the docproc layout, with a "
        "verdict for every page; a page without usable text sends the whole document to the ATR.",
        "role": "The first step. Reads the text layer, gives every page a verdict; a page that needs it sends the document to the ATR.",
        "chips": [
            ("python", "3.11+", "https://www.python.org/downloads/", "py"),
            (
                "layout",
                "docproc",
                "https://github.com/ufal/atrium-digital-convert/blob/test/schemas/docproc/README.md",
                "data",
            ),
            ("SSH OMP", "jGxgQI", "https://marketplace.sshopencloud.eu/tool-or-service/jGxgQI", "sshomp"),
            ("experiments", "research branch", f"{ORG}/atrium-digital-convert/tree/research", "dep"),
            ("license", "MIT", "https://opensource.org/license/mit/", "lic"),
            ("funded by", "ATRIUM", "https://atrium-research.eu/", "atr"),
        ],
    },
    {
        "slug": "atrium-page-classification",
        "short": "page-classification",
        "docs_path": "workflows/page-classification/",
        "stage": 2,
        "default_branch": "vit",
        "title": "Scanned archive pages sorted into eleven page types",
        "subtitle": "what each page holds, beside the ATR",
        "release": RELEASE,
        "lane": "chain",
        "beside_atr": True,
        "tagline": "Classifies historical page images with ViT and CNN models into eleven page types, "
        "beside the ATR; the categories describe the pages and route nothing.",
        "role": "Page types. Classifies the pages that go to the ATR; the categories join the record's pages.",
        "chips": [
            ("python", "3.11", "https://www.python.org/downloads/", "py"),
            ("🤗 HF", "vit-historical-page", "https://huggingface.co/ufal/vit-historical-page", "hf"),
            ("dataset", "LINDAT", "https://hdl.handle.net/20.500.12800/1-6184", "data"),
            ("SSH OMP", "RER7Fw", "https://marketplace.sshopencloud.eu/tool-or-service/RER7Fw", "sshomp"),
            ("experiments", "research branch", f"{ORG}/atrium-page-classification/tree/research", "dep"),
            ("license", "MIT", "https://opensource.org/license/mit/", "lic"),
            ("funded by", "ATRIUM", "https://atrium-research.eu/", "atr"),
        ],
    },
    {
        "slug": "atrium-ocr-postprocess",
        "short": "ocr-postprocess",
        "docs_path": "workflows/ocr-postprocess/",
        "stage": 3,
        "default_branch": "master",
        "title": "The document record, with every text line sorted into five quality categories",
        "subtitle": "docproc → the record · language · quality",
        "release": RELEASE,
        "lane": "chain",
        "tagline": "Builds the document record from the docproc layout and scores every text line by "
        "language and quality; research batches also read ALTO and other OCR output.",
        "role": "The record builder. Builds the record from docproc and scores every line; research "
        "batches over ALTO and other OCR output.",
        "chips": [
            ("python", "3.11", "https://www.python.org/downloads/", "py"),
            ("🤗 HF", "fasttext-langID", "https://huggingface.co/facebook/fasttext-language-identification", "hf"),
            ("🤗 HF", "Qwen2.5-0.5B", "https://huggingface.co/Qwen/Qwen2.5-0.5B", "hf"),
            ("SSH OMP", "YParYU", "https://marketplace.sshopencloud.eu/tool-or-service/YParYU", "sshomp"),
            ("research", "alto-tools", "https://github.com/cneud/alto-tools", "dep"),
            ("experiments", "research branch", f"{ORG}/atrium-ocr-postprocess/tree/research", "dep"),
            ("license", "MIT", "https://opensource.org/license/mit/", "lic"),
            ("funded by", "ATRIUM", "https://atrium-research.eu/", "atr"),
        ],
    },
    {
        "slug": "atrium-nlp-enrich",
        "short": "nlp-enrich",
        "docs_path": "workflows/nlp-enrich/",
        "stage": 4,
        "default_branch": "master",
        "title": "Lemmas, syntax and named entities of text lines, as TEITOK",
        "subtitle": "UDPipe · NameTag · TEITOK",
        "release": RELEASE,
        "lane": "chain",
        "tagline": "Adds lemmas, morphology, syntax and named entities to the record's text lines, and "
        "writes TEITOK XML with each line's box.",
        "role": "Morphosyntax and named entities. Reads the record, adds its linguistic layer, writes TEITOK.",
        "chips": [
            ("python", "3.11", "https://www.python.org/downloads/", "py"),
            ("API", "UDPipe 2", "https://lindat.mff.cuni.cz/services/udpipe/api-reference.php", "api"),
            ("API", "NameTag 3", "https://lindat.mff.cuni.cz/services/nametag/api-reference.php", "api"),
            ("SSH OMP", "EMhu3X", "https://marketplace.sshopencloud.eu/tool-or-service/EMhu3X", "sshomp"),
            ("experiments", "research branch", f"{ORG}/atrium-nlp-enrich/tree/research", "dep"),
            ("license", "MIT", "https://opensource.org/license/mit/", "lic"),
            ("funded by", "ATRIUM", "https://atrium-research.eu/", "atr"),
        ],
    },
    {
        "slug": "atrium-keyword-extract",
        "short": "keyword-extract",
        "docs_path": "workflows/keyword-extract/",
        "stage": 5,
        "default_branch": "master",
        "title": "Keywords of archival documents, statistical and vocabulary-controlled",
        "subtitle": "KeyBERT · YAKE · KER · AMČR and TEATER",
        "release": RELEASE,
        "lane": "chain",
        "tagline": "Extraction of statistical and vocabulary-controlled keywords from text-containing "
        "documents, with the method and score of every keyword.",
        "role": "Keywords of both kinds, kept apart. Reads the record after nlp-enrich.",
        "chips": [
            ("python", "3.11", "https://www.python.org/downloads/", "py"),
            ("keywords", "KeyBERT · YAKE", "https://github.com/MaartenGr/KeyBERT", "dep"),
            ("vocabulary", "AMČR · TEATER (CC0)", "https://teater.aiscr.cz/", "data"),
            ("SSH OMP", "j9fqxo", "https://marketplace.sshopencloud.eu/tool-or-service/j9fqxo", "sshomp"),
            ("experiments", "research branch", f"{ORG}/atrium-keyword-extract/tree/research", "dep"),
            ("license", "MIT", "https://opensource.org/license/mit/", "lic"),
            ("funded by", "ATRIUM", "https://atrium-research.eu/", "atr"),
        ],
    },
    {
        "slug": "atrium-translator",
        "short": "translator",
        "docs_path": "workflows/translator/",
        "stage": 6,
        "default_branch": "master",
        "title": "AMČR metadata records translated into English in place",
        "subtitle": "metadata → metadata-en, in place",
        "release": RELEASE,
        "lane": "record",
        "tagline": "Translates the fields of an AMČR metadata record that AMČR lists with each job into "
        "English, keeping every tag and namespace.",
        "role": "A record-level job. Turns an archived record's metadata into English.",
        "chips": [
            ("python", "3.11", "https://www.python.org/downloads/", "py"),
            ("API", "LINDAT Translation", "https://lindat.mff.cuni.cz/services/translation/", "api"),
            ("API", "UDPipe 2", "https://lindat.mff.cuni.cz/services/udpipe/", "api"),
            ("🤗 HF", "fasttext-langID", "https://huggingface.co/facebook/fasttext-language-identification", "hf"),
            ("SSH OMP", "CizIUW", "https://marketplace.sshopencloud.eu/tool-or-service/CizIUW", "sshomp"),
            ("experiments", "research branch", f"{ORG}/atrium-translator/tree/research", "dep"),
            ("license", "MIT", "https://opensource.org/license/mit/", "lic"),
            ("funded by", "ATRIUM", "https://atrium-research.eu/", "atr"),
        ],
    },
]

BY_SHORT = {r["short"]: r for r in REPOS}
