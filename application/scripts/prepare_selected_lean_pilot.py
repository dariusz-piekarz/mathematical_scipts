"""Rebuild all four explicitly selected pilot inputs offline, without authority."""
from __future__ import annotations

import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3

from scripts import prepare_local_lean_pilot as pilot
from scripts.prepare_local_lean_request import prepare_request

DEFAULT_SELECTION = pilot.ROOT / "application/config/local_lean_pilot/lst_context_selection.json"
MAX_SELECTION_BYTES = 16_384
CASE_FIELDS = {"module", "label", "expected_document_sha256", "expected_file_sha256", "context_ranges"}


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate selection key")
        result[key] = value
    return result


def _invalid_constant(_):
    raise ValueError("nonfinite selection number")


def _validate_selection(selection):
    if (type(selection) is not dict or set(selection) != {"schema_version", "cases"}
            or type(selection["schema_version"]) is not int or selection["schema_version"] != 1):
        raise ValueError("invalid selection schema")
    cases = selection["cases"]
    if type(cases) is not list or len(cases) != len(pilot.CASES):
        raise ValueError("selection must cover all pilot cases")
    for case, expected in zip(cases, pilot.CASES):
        if type(case) is not dict or set(case) != CASE_FIELDS:
            raise ValueError("invalid selection case fields")
        if ((case["module"], case["label"]) != expected
                or type(case["module"]) is not str or type(case["label"]) is not str):
            raise ValueError("selection cases must match the fixed pilot order")
        for key in ("expected_document_sha256", "expected_file_sha256"):
            digest = case[key]
            if type(digest) is not str or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
                raise ValueError("invalid selected source digest")
        if type(case["context_ranges"]) is not list or not case["context_ranges"]:
            raise ValueError("selected pilot requires explicit nonempty context")


def load_selection(raw: bytes) -> dict:
    if type(raw) is not bytes or not 1 <= len(raw) <= MAX_SELECTION_BYTES:
        raise ValueError("invalid selection byte size")
    try:
        selection = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_pairs,
                               parse_constant=_invalid_constant)
    except (ValueError, RecursionError) as exc:
        raise ValueError("invalid selection JSON") from exc
    _validate_selection(selection)
    return selection


def build_requests(con: sqlite3.Connection, repository: Path, selection: dict) -> dict:
    _validate_selection(selection)
    requests = [prepare_request(con, repository, **case) for case in selection["cases"]]
    # Recheck each distinct chapter after preparing the batch. A changed
    # source invalidates the batch; no partial pack is returned or written.
    seen = set()
    for case in selection["cases"]:
        if case["module"] in seen:
            continue
        seen.add(case["module"])
        _, context = pilot.prepare_case(con, repository, case["module"], case["label"])
        if (context["canonical_file_sha256"] != case["expected_file_sha256"]
                or context["indexed_document_sha256"] != case["expected_document_sha256"]):
            raise ValueError("selected source changed during batch preparation")
    return {
        "schema_version": 1, "status": "prepared_only", "requests": requests,
        "selection_sha256": hashlib.sha256(json.dumps(
            selection, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest(),
        "semantic_review": "required", "independent_review": "pending",
        "model_called": False, "execution_allowed": False,
        "external_transfer_allowed": False, "certificate": False,
    }


def main(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=pilot.ROOT / "application/data/biblioteka.db")
    parser.add_argument("--selection", type=Path, default=DEFAULT_SELECTION)
    parser.add_argument("--out", type=Path, required=True, help="New report; existing files are preserved.")
    args = parser.parse_args(argv)
    with args.selection.open("rb") as stream:
        raw = stream.read(MAX_SELECTION_BYTES + 1)
    selection = load_selection(raw)
    with closing(sqlite3.connect(args.db.resolve().as_uri() + "?mode=ro", uri=True)) as con:
        con.row_factory = sqlite3.Row
        con.execute("BEGIN")
        pack = build_requests(con, pilot.ROOT, selection)
    pack["selection_file_sha256"] = hashlib.sha256(raw).hexdigest()
    encoded = (json.dumps(pack, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
    with args.out.open("xb") as output:
        output.write(encoded)
    print(json.dumps({"path": str(args.out.resolve()), "sha256": hashlib.sha256(encoded).hexdigest(),
                      "input_bytes": [item["input_bytes"] for item in pack["requests"]],
                      "status": pack["status"]}))


if __name__ == "__main__":
    main()
