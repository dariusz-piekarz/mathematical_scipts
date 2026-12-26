"""Prepare current LST pilot snapshots offline; never call a model or Lean."""
from __future__ import annotations

import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3

from backend import lean_formalization, lean_transcription

ROOT = Path(__file__).resolve().parents[2]
CASES = (
    ("LST-01", "thm:de-morgan-logic"),
    ("LST-02", "thm:negation-quantifiers"),
    ("LST-02", "thm:same-quantifier-order"),
    ("LST-02", "thm:swap-mixed"),
)
MAX_CHAPTER_BYTES = 2 * 1024 * 1024


def prepare_case(con: sqlite3.Connection, repository: Path, module: str, label: str):
    """Use the production source-binding checks and verify canonical disk text."""
    if module not in {case[0] for case in CASES}:
        raise ValueError("unsupported pilot module")
    directory = (repository / "chapters/pl/logic_and_set_theory").resolve()
    paths = list(directory.glob(module.split("-")[1] + "-*.tex"))
    if len(paths) != 1:
        raise ValueError("canonical chapter missing or ambiguous: " + module)
    path = paths[0]
    if path.is_symlink() or not path.resolve().is_relative_to(directory):
        raise ValueError("canonical chapter outside source directory")
    with path.open("rb") as stream:
        raw = stream.read(MAX_CHAPTER_BYTES + 1)
    if len(raw) > MAX_CHAPTER_BYTES:
        raise ValueError("canonical chapter exceeds read limit")
    # Match the indexer's utf-8-sig/universal-newline reader. Keep the
    # physical byte hash separately so CRLF and LF are never conflated.
    text = raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    doc = con.execute("SELECT content,sha256 FROM documents WHERE id=?", (module,)).fetchone()
    if doc is None or doc["content"] != text:
        raise ValueError("index differs from canonical chapter: " + module)
    rows = con.execute(
        "SELECT e.id FROM labels l JOIN entities e ON e.id=l.entity_id "
        "WHERE l.name=? AND e.document_id=?", (label, module)).fetchall()
    if len(rows) != 1:
        raise ValueError("pilot label missing or ambiguous: " + label)
    entity_id = rows[0]["id"]
    _, source, *_ = lean_formalization._find_source(
        con, entity_id=entity_id, module_id=None, start_line=None, end_line=None)
    item = lean_transcription.prepare(
        con, entity_id=entity_id,
        expected_source_sha256=hashlib.sha256(source.encode("utf-8")).hexdigest(),
        consent=True)
    with path.open("rb") as stream:
        after = stream.read(MAX_CHAPTER_BYTES + 1)
    if after != raw:
        raise ValueError("canonical chapter changed during preparation")
    return item, {
        "path": path.relative_to(repository.resolve()).as_posix(),
        "canonical_file_sha256": hashlib.sha256(raw).hexdigest(),
        "indexed_document_sha256": doc["sha256"],
        "content": text,
        "context_bytes": len(text.encode("utf-8")),
    }


def build_pack(con: sqlite3.Connection, repository: Path) -> dict:
    items, contexts = [], {}
    for module, label in CASES:
        item, context = prepare_case(con, repository.resolve(), module, label)
        if module in contexts and contexts[module] != context:
            raise ValueError("canonical context changed between pilot cases")
        contexts[module] = context
        items.append(item)
    return {
        "schema_version": 1, "status": "prepared_only",
        "items": items, "contexts": contexts,
        "context_policy": "No context is silently truncated; select and review each model request separately.",
        "model_called": False, "execution_allowed": False,
        "external_transfer_allowed": False, "external_cost_minor_units": 0,
        "certificate": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=ROOT / "application/data/biblioteka.db")
    parser.add_argument("--out", type=Path, required=True, help="New output file; existing files are preserved.")
    args = parser.parse_args()
    with closing(sqlite3.connect(args.db.resolve().as_uri() + "?mode=ro", uri=True)) as con:
        con.row_factory = sqlite3.Row
        con.execute("BEGIN")
        pack = build_pack(con, ROOT)
    raw = (json.dumps(pack, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
    with args.out.open("xb") as output:
        output.write(raw)
    print(json.dumps({"path": str(args.out.resolve()), "sha256": hashlib.sha256(raw).hexdigest(),
                      "bytes": len(raw), "items": len(pack["items"]), "status": pack["status"]}))


if __name__ == "__main__":
    main()
