#!/usr/bin/env python3
"""docproc_assemble.py — the assemble step's command line in the E2E lanes and the cluster checks.

The step itself is the shared module `docs/templates/shared/atrium_assemble.py` (vendored into every tool,
and what the worker imports; ARUP-CAS/aiscr-docs-pipeline#13). This file only puts that directory on the
path and names the code that ran in the paradata: `git-<hub commit>`, or `ATRIUM_HUB_VERSION`.

Usage:
    python tools/e2e/docproc_assemble.py work/docproc/scan_page-pdf.docproc.json \\
        work/docproc/scan_page-pdf.atr.docproc.json --forced 2=no_text_layer \\
        --schema work/digital-convert-src/schemas/docproc/1.1/docproc.schema.json \\
        --out work/docproc/scan_page-pdf.assembled.docproc.json --report work/docproc/scan_page-pdf.assemble.json

Without `--forced`, the forced pages are those digital-convert routes `atr`, each with its `reason`.
Exit 0 when written, 1 when the inputs cannot be assembled (every problem is printed), 2 for a usage error.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

_SHARED_DIR = Path(__file__).resolve().parents[2] / "docs" / "templates" / "shared"
if str(_SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(_SHARED_DIR))

import atrium_assemble  # noqa: E402
from atrium_assemble import (  # noqa: E402, F401  (the names the lanes' tests read from here)
    CAPTION_LOSS,
    CAPTION_MATCH,
    PROGRAM,
    REPOSITORY,
    VERSION,
    AssembleError,
    assemble,
    caption_found,
    captions,
    default_forced,
    document_bytes,
    lost_captions,
    normalise_atr_page,
    validate,
    write_paradata,
)

#: The paradata's `config` of a run from this command line, as before the module existed.
PARADATA_CONFIG = {"script": "tools/e2e/docproc_assemble.py"}


def _hub_version() -> str:
    if os.environ.get("ATRIUM_HUB_VERSION"):
        return os.environ["ATRIUM_HUB_VERSION"]
    try:
        sha = subprocess.run(
            ["git", "-C", str(_SHARED_DIR), "rev-parse", "--short=12", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        sha = ""
    return f"git-{sha}" if sha else "unversioned"


def main(argv: Optional[List[str]] = None) -> int:
    return atrium_assemble.main(
        argv, version=_hub_version(), paradata_config=PARADATA_CONFIG, prog="tools/e2e/docproc_assemble.py"
    )


if __name__ == "__main__":
    sys.exit(main())
