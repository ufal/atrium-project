#!/usr/bin/env python3
"""record_from_answer.py — the stored record, from a service's JSON answer (atrium-project#84, answer 4).

AMČR stores the record exactly as the record builder writes it (``atrium_document.record_bytes()``:
UTF-8, ``ensure_ascii=False``, two-space indentation, no final newline), and the pipeline checks its
SHA-512 before it hands the record over (ARÚP, 13 December). A service returns the record inside its
JSON answer, next to the call's ``CreateAction`` (``paradata``), which names the record it wrote by
SHA-512. This script takes the record from the answer, writes it in the stored form, and checks that
its SHA-512 is the one the paradata name:

* the record version the call wrote (``result``, ``atrium/document-json``), or, when the call wrote
  none (it handed the record back unchanged), the version it read (``object``);
* a mismatch, an answer without the record, or paradata that name no record version fail the step:
  exit 1, and nothing is written (D13).

Usage::

    python3 scripts/record_from_answer.py answer.json --out work/records/CTX000000003.json
    python3 scripts/record_from_answer.py answer.json --member document_json --out record.json

Exit 0: written and checked; 1: the bytes cannot be recovered or checked; 2: usage error.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any, List, Mapping, Optional, Sequence

_HUB_ROOT = Path(__file__).resolve().parents[1]
_SHARED = _HUB_ROOT / "docs" / "templates" / "shared"
if str(_SHARED) not in sys.path:
    sys.path.insert(0, str(_SHARED))

from atrium_document import record_bytes  # noqa: E402  (needs the path above)
from atrium_paradata import RECORD_DISTRIBUTION  # noqa: E402

#: The answer's members, as every ATRIUM service names them.
RECORD_MEMBER = "document_json"
PARADATA_MEMBER = "paradata"


class AnswerError(ValueError):
    """The answer does not give back a record its paradata name."""


def _versions(entries: Any) -> List[str]:
    return [
        str(e.get("sha512")).lower()
        for e in entries or []
        if isinstance(e, Mapping) and e.get("name") == RECORD_DISTRIBUTION and e.get("sha512")
    ]


def stored_record(
    answer: Mapping[str, Any], member: str = RECORD_MEMBER, paradata_member: str = PARADATA_MEMBER
) -> bytes:
    """The record in `answer` as AMČR stores it, checked against the SHA-512 its paradata name.

    Raises `AnswerError` when the answer has no record, its paradata name no record version, or the
    bytes are not the version they name.
    """
    record = answer.get(member)
    if not isinstance(record, dict):
        raise AnswerError("the answer has no record as {!r}".format(member))
    action = answer.get(paradata_member)
    if not isinstance(action, Mapping):
        raise AnswerError("the answer has no paradata as {!r}, so the record cannot be checked".format(paradata_member))
    data = record_bytes(record)
    digest = hashlib.sha512(data).hexdigest()
    written = _versions(action.get("result"))
    expected = written or _versions(action.get("object"))
    if not expected:
        raise AnswerError("the paradata name no {} version, written or read".format(RECORD_DISTRIBUTION))
    if digest not in expected:
        raise AnswerError(
            "the record's stored bytes have SHA-512 {}…, the paradata name {} (the {} version): the bytes "
            "cannot be recovered from this answer".format(
                digest[:16], ", ".join(e[:16] + "…" for e in expected), "written" if written else "read"
            )
        )
    return data


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("answer", type=Path, help="the service's JSON answer")
    parser.add_argument("--out", type=Path, required=True, help="where the record is written, as AMČR stores it")
    parser.add_argument("--member", default=RECORD_MEMBER, help="the answer's record member (default: document_json)")
    parser.add_argument("--paradata-member", default=PARADATA_MEMBER, help="the answer's CreateAction member")
    args = parser.parse_args(argv)

    try:
        answer = json.loads(args.answer.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        print("❌ {}: not a JSON answer: {}".format(args.answer, exc), file=sys.stderr)
        return 1
    if not isinstance(answer, dict):
        print("❌ {}: not a JSON object".format(args.answer), file=sys.stderr)
        return 1
    try:
        data = stored_record(answer, args.member, args.paradata_member)
    except AnswerError as exc:
        print("❌ {}: {}; nothing written".format(args.answer, exc), file=sys.stderr)
        return 1
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.out.with_name(args.out.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, args.out)
    print("✅ {}: SHA-512 {}…, as the paradata name it".format(args.out, hashlib.sha512(data).hexdigest()[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
