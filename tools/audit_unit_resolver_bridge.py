#!/usr/bin/env python3
"""Read-only canonical resolver bridge for audit-unit extracts.

Inputs: JSON array of extracts produced by audit_unit_extract.mjs at one
commit. The canonical app index is built in a private temporary directory
from the full pinned source tree, not the working tree or a stale DB.
Output: candidate reference edges, never mathematical status.
"""
from __future__ import annotations

import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tarfile
import tempfile

from audit_registry_view import load_snapshot, build_view

ROOT = Path(__file__).resolve().parents[1]
APP_FILES = (
    "application/backend/latex_parser.py",
    "application/backend/label_registry.py",
    "application/backend/included_labels.py",
)
ALIAS = "application/config/ALIASY_PO_SCALENIACH.json"
RESOLVED = {"resolved", "external_resolved", "alias_resolved"}

def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])

def attach_registry(revision, snapshots, rows):
    by_path = {r["path"]: r for r in rows}
    result = []
    for s in snapshots:
        row = by_path.get(s["path"])
        if (s["revision"] != revision or row is None
                or row["actual_blob"] != s["source_blob"]
                or row["book"] != s["book"]):
            raise ValueError("registry/extract snapshot mismatch: " + s["path"])
        result.append({"path": s["path"], "source_blob": s["source_blob"],
                       "book": row["book"],
                       "recorded_chapter_evidence": {d: row[d] for d in ("M", "E", "CI", "PDF")},
                       "unit_acceptance_inferred": False})
    return result

def map_references(snapshots, docs, entities, references):
    """Join by exact offset in identical text, not label suffix or line."""
    selected = {s["path"]: s for s in snapshots}
    by_doc = {d["id"]: d for d in docs}
    refs = {}
    for r in references:
        key = (r["source_document"], r["command"], r["target_label"], r["offset"])
        refs.setdefault(key, []).append(r)
    by_path = {d["path"]: d for d in docs}
    decisions = []
    for s in snapshots:
        path = s["path"]
        doc = by_path.get(path)
        # raw_exact is computed from pinned source bytes by the caller.
        for c in s["commands"]:
            if c["command"] == "label":
                continue
            start = c["range_bytes"][0]
            base = {"path": path, "source_blob": s["source_blob"],
                    "offset_bytes": start, "command": c["command"],
                    "target": c["value"], "to": None}
            def emit(reason, **extra):
                decisions.append({**base, "reason": reason, **extra})
            if doc is None or not doc["raw_exact"]:
                emit("source_text_not_exact")
                continue
            try:
                offset = len(doc["content"].encode("utf-8")[:start].decode("utf-8"))
            except UnicodeDecodeError:
                emit("invalid_source_offset")
                continue
            hits = refs.get((doc["id"], c["command"], c["value"], offset), [])
            if len(hits) != 1:
                emit("reference_not_unique_in_canonical_index")
                continue
            r = hits[0]
            if r["status"] not in RESOLVED:
                emit("canonical_" + r["status"])
                continue
            target_doc = by_doc.get(r["target_document"])
            entity = entities.get(r["target_entity"])
            if target_doc is None or target_doc["path"] not in selected:
                emit("target_outside_unit_scope", canonical_document=r["target_document"])
                continue
            if (not target_doc["raw_exact"] or entity is None
                    or entity["document_id"] != target_doc["id"]):
                emit("canonical_target_entity_unmapped")
                continue
            ts = selected[target_doc["path"]]
            off = len(target_doc["content"][:entity["start_offset"]].encode("utf-8"))
            hits = [u for u in ts["units"] if u["range_bytes"][0] == off]
            if len(hits) == 1:
                emit("canonical_reference_candidate", to=hits[0]["occurrence_id"],
                     canonical_status=r["status"], canonical_document=target_doc["id"],
                     canonical_entity=r["target_entity"])
            else:
                emit("canonical_target_range_unmapped", canonical_document=target_doc["id"],
                     canonical_entity=r["target_entity"])
    return decisions

def export(root, ref, snapshots):
    revision, documents, blobs = load_snapshot(root, ref)
    if not snapshots or len({s["path"] for s in snapshots}) != len(snapshots):
        raise ValueError("empty or duplicate extract scope")
    if len({s["parser_version"] for s in snapshots}) != 1:
        raise ValueError("mixed extractor versions")
    rows = build_view(documents, blobs)
    evidence = attach_registry(revision, snapshots, rows)
    # Use the running application's exact resolver version only; never silently
    # run a different checkout's resolver on the pinned input.
    for rel in APP_FILES:
        if (ROOT / rel).read_bytes() != git(root, "show", revision + ":" + rel):
            raise ValueError("resolver code differs from requested snapshot: " + rel)
    sys.path.insert(0, str(ROOT / "application"))
    from backend.latex_parser import build_database
    with tempfile.TemporaryDirectory(prefix="atlas-audit-resolver-") as directory:
        temp = Path(directory)
        # Materialize only source and alias inputs; no checkout mutation.
        tree = git(root, "ls-tree", "-r", "-z", "--name-only", revision)
        paths = [p for p in tree.decode("utf-8").split("\\0") if p]
        if ALIAS not in paths:
            raise ValueError("missing canonical alias file")
        archive = temp / "input.tar"
        with archive.open("wb") as stream:
            subprocess.run(["git", "-C", str(root), "archive", "--format=tar",
                            revision, "--", ALIAS] +
                           [p for p in paths if p.endswith(".tex")],
                           stdout=stream, check=True)
        with tarfile.open(archive) as tar:
            tar.extractall(temp, filter="data")
        # included_labels resolves inputs relative to books/pl; all tracked TeX
        # files are present, including shared and non-chapter sources.
        (temp / "books/pl").mkdir(parents=True, exist_ok=True)
        for p in paths:
            if p.endswith(".tex") and not (temp / p).is_file():
                raise ValueError("pinned TeX archive incomplete: " + p)
        db = temp / "index.db"
        build_database(temp / "chapters/pl", db, temp / ALIAS, recursive=True)
        with closing(sqlite3.connect(db)) as con:
            con.row_factory = sqlite3.Row
            docs = [dict(d) for d in con.execute("SELECT id,path,content FROM documents ORDER BY id")]
            for d in docs:
                d["path"] = "chapters/" + d["path"]
                d["raw_exact"] = (temp / d["path"]).read_bytes() == d["content"].encode("utf-8")
            entities = {e["id"]: dict(e) for e in con.execute(
                "SELECT id,document_id,start_offset FROM entities")}
            refs = [dict(r) for r in con.execute(
                "SELECT source_document,command,target_label,offset,target_document,target_entity,status FROM references_tex ORDER BY id")]
            decisions = map_references(snapshots, docs, entities, refs)
    return {"revision": revision, "parser_version": snapshots[0]["parser_version"],
            "scope": [s["path"] for s in snapshots],
            "resolver_blobs": {p: blobs[p] for p in (*APP_FILES, ALIAS)},
            "decisions": decisions, "registry_evidence": evidence,
            "dependency_coverage": "unverified", "automatic_status_changes": False}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--ref", required=True)
    parser.add_argument("--extracts", type=Path, required=True)
    args = parser.parse_args()
    result = export(args.root, args.ref, json.loads(args.extracts.read_text(encoding="utf-8")))
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
