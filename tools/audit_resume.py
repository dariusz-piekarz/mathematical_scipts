#!/usr/bin/env python3
"""Read-only handoff derived from canonical chapter evidence and explicit work scope."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys

from audit_registry_view import FILES, DIMENSIONS, load_snapshot, build_view, unique_object

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = 1

def nonempty(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("missing " + name)
    return value

def unique_paths(values, name):
    if not isinstance(values, list) or not all(isinstance(p, str) and p for p in values):
        raise ValueError("invalid " + name)
    if len(set(values)) != len(values):
        raise ValueError("duplicate " + name)
    return values

def make_checkpoint(revision, rows, blobs, request):
    by_path = {r["path"]: r for r in rows}
    book = nonempty(request.get("book"), "book")
    scope = unique_paths(request["chapters"], "chapters")
    if not scope:
        raise ValueError("empty chapter scope")
    for p in scope:
        if p not in by_path or by_path[p]["book"] != book:
            raise ValueError("chapter outside declared book: " + p)
    plan = nonempty(request.get("plan"), "plan")
    reports = unique_paths(request.get("reports", []), "reports")
    dependencies = unique_paths(request.get("dependencies", []), "dependencies")
    stage = nonempty(request.get("stage"), "stage")
    next_step = nonempty(request.get("next_step"), "next_step")
    owner = nonempty(request.get("owner"), "owner")
    blockers = request.get("blockers", [])
    if not isinstance(blockers, list) or not all(isinstance(x, str) and x.strip() for x in blockers):
        raise ValueError("invalid blockers")
    tracked = sorted(set(scope + [plan, "AGENTS.md"] + reports + dependencies + list(FILES.values())))
    for p in tracked:
        if p not in blobs:
            raise ValueError("tracked input absent from pinned tree: " + p)
    chapters = []
    for p in scope:
        row = by_path[p]
        if row["actual_blob"] != blobs[p]:
            raise ValueError("registry view/tree disagreement: " + p)
        chapters.append({"path": p, "actual_blob": blobs[p],
                         "inventory_matches_source": row["inventory_matches_source"],
                         "evidence": {d: row[d] for d in DIMENSIONS}})
    return {
        "schema_version": SCHEMA, "revision": revision, "book": book,
        "work": {"owner": owner, "stage": stage, "next_step": next_step,
                 "plan": plan, "reports": reports, "blockers": blockers,
                 "declared_dependencies": dependencies},
        "chapters": chapters, "tracked_blobs": {p: blobs[p] for p in tracked},
        "dependency_coverage": "unverified",
        "owner_assignment": "caller_declared_not_locked",
        "next_step_origin": "caller_declared_not_inferred",
        "audit_status_changes": False,
        "limitations": "Chapter evidence is recorded, not newly accepted; read the pinned plan and reports. Unit coverage, external dependencies and CI execution are not independently validated.",
    }

def compare_checkpoint(checkpoint, revision, rows, old_blobs, new_blobs):
    if checkpoint.get("schema_version") != SCHEMA:
        raise ValueError("unsupported checkpoint schema")
    tracked = checkpoint["tracked_blobs"]
    if any(old_blobs.get(p) != sha for p, sha in tracked.items()):
        raise ValueError("checkpoint does not match its original tree")
    by_path = {r["path"]: r for r in rows}
    changed = []
    for p, old in sorted(tracked.items()):
        new = new_blobs.get(p)
        if new != old:
            changed.append({"path": p, "before": old, "after": new,
                            "reason": "missing" if new is None else "blob_changed"})
    chapter_differences = []
    for old in checkpoint["chapters"]:
        p = old["path"]
        if tracked.get(p) != old["actual_blob"]:
            raise ValueError("checkpoint chapter/blob mismatch")
        current = by_path.get(p)
        if current is None or current["book"] != checkpoint["book"]:
            chapter_differences.append({"path": p, "reason": "catalog_owner_or_path_changed"})
            continue
        dimensions = [d for d in DIMENSIONS if old["evidence"][d] != current[d]]
        if dimensions:
            chapter_differences.append({"path": p, "reason": "recorded_evidence_changed", "dimensions": dimensions})
    other = sorted(p for p in set(old_blobs) | set(new_blobs)
                   if p not in tracked and old_blobs.get(p) != new_blobs.get(p))
    return {"schema_version": SCHEMA, "checkpoint_revision": checkpoint["revision"],
            "revision": revision, "tracked_changes": changed,
            "chapter_evidence_changes": chapter_differences,
            "other_changed_paths": other, "other_changes_assessed": False,
            "requires_reconciliation": bool(changed or chapter_differences or other),
            "write_authorized": False, "dependency_coverage": "unverified",
            "next_step": checkpoint["work"]["next_step"],
            "limitations": "No changes detected does not establish mathematical validity, complete dependency coverage, or write authorization. Re-read active ownership and compare branch HEAD before editing."}

def create(root, ref, request):
    rev, docs, blobs = load_snapshot(root, ref)
    return make_checkpoint(rev, build_view(docs, blobs), blobs, request)

def check(root, ref, checkpoint):
    old_rev, old_docs, old_blobs = load_snapshot(root, checkpoint["revision"])
    if old_rev != checkpoint["revision"]:
        raise ValueError("checkpoint revision is not pinned")
    old_rows = build_view(old_docs, old_blobs)
    # Reconstruct the original checkpoint to detect accidental evidence edits
    # or a missing declared path. The checkpoint is not a signature.
    work = checkpoint["work"]
    expected = make_checkpoint(old_rev, old_rows, old_blobs,
        {**work, "book": checkpoint["book"], "chapters": [c["path"] for c in checkpoint["chapters"]],
         "dependencies": work["declared_dependencies"]})
    if expected != checkpoint:
        raise ValueError("checkpoint differs from reproducible original")
    rev, docs, blobs = load_snapshot(root, ref)
    return compare_checkpoint(checkpoint, rev, build_view(docs, blobs), old_blobs, blobs)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["create", "check"])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--ref", required=True)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    payload = json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    result = (create if args.mode == "create" else check)(args.root, args.ref, payload)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        print(f"audit_resume: {exc}", file=sys.stderr)
        sys.exit(2)
