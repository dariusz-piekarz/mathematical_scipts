#!/usr/bin/env python3
"""Read-only, commit-pinned view of existing Atlas audit evidence.

Matching a chapter blob is necessary, not sufficient, for acceptance.
No registry is modified and no historical status is upgraded.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys

FILES = {
    "catalog": "catalog/books.json",
    "registry": "catalog/audit_registry.json",
    "M": "catalog/global_detail_audit.json",
    "E": "catalog/example_detail_audit.json",
    "inventory": "catalog/global_library_inventory.json",
}
DIMENSIONS = {"M": "verified", "E": "E3", "CI": "pass", "PDF": "pass"}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def load_snapshot(root, ref):
    revision = git(root, "rev-parse", "--verify", "--end-of-options",
                   ref + "^{commit}").decode("ascii").strip()
    documents = {
        key: json.loads(git(root, "show", f"{revision}:{path}"),
                        object_pairs_hook=unique_object)
        for key, path in FILES.items()
    }
    blobs = {}
    for entry in git(root, "ls-tree", "-r", "-z", revision).split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        _, kind, sha = metadata.split()
        if kind == b"blob":
            blobs[raw_path.decode("utf-8")] = sha.decode("ascii")
    return revision, documents, blobs


def index_document(document, source, paths_only=False):
    if document.get("schema_version") != 1:
        raise ValueError(f"{source}: unsupported schema_version")
    result, books = {}, set()
    for book in document["books"]:
        book_id = book["id"]
        if book_id in books:
            raise ValueError(f"{source}: duplicate book: {book_id}")
        books.add(book_id)
        for chapter in book["chapters"]:
            path = chapter if paths_only else chapter["path"]
            if not isinstance(path, str) or not path:
                raise ValueError(f"{source}: invalid chapter path")
            if path in result:
                raise ValueError(f"{source}: duplicate chapter path: {path}")
            result[path] = (book_id, chapter)
    return result, books


def evidence(raw, status_key, actual, accepted):
    if isinstance(raw, dict):
        status = raw.get(status_key, "unknown")
        reviewed = raw.get("reviewed_blob")
    else:
        status, reviewed = raw if isinstance(raw, str) else "unknown", None
    if not reviewed:
        match = "no_reviewed_blob"
    elif actual is None:
        match = "missing_source"
    else:
        match = "same_blob" if actual == reviewed else "different_blob"
    return {
        "recorded_status": status,
        "reviewed_blob": reviewed,
        "source_blob_state": match,
        "recorded_acceptance": status == accepted,
        "dependency_evidence_revalidated": False,
        "raw_evidence": raw,
    }


def build_view(documents, blobs):
    catalog, book_ids = index_document(documents["catalog"], "catalog", True)
    indexes = {}
    for name in ("registry", "M", "E", "inventory"):
        index, ids = index_document(documents[name], name)
        missing = sorted(catalog.keys() - index.keys())
        extra = sorted(index.keys() - catalog.keys())
        wrong_owner = sorted(p for p in catalog.keys() & index.keys()
                             if catalog[p][0] != index[p][0])
        if ids != book_ids or missing or extra or wrong_owner:
            raise ValueError(f"{name}: coverage mismatch: "
                             f"missing={missing!r}; extra={extra!r}; "
                             f"wrong_owner={wrong_owner!r}; "
                             f"book_ids={sorted(ids ^ book_ids)!r}")
        indexes[name] = index

    rows = []
    for path, (book_id, _) in catalog.items():
        actual = blobs.get(path)
        if actual is None:
            raise ValueError(f"active catalog source absent in Git: {path}")
        reg, m, e, inv = (indexes[name][path][1]
                           for name in ("registry", "M", "E", "inventory"))
        row = {
            "book": book_id,
            "path": path,
            "actual_blob": actual,
            "inventory_blob": inv.get("blob"),
            "inventory_matches_source": inv.get("blob") == actual,
            "registry_links": {"M": reg.get("M"), "E": reg.get("E")},
            "M": evidence(m, "detail_status", actual, DIMENSIONS["M"]),
            "E": evidence(e, "status", actual, DIMENSIONS["E"]),
            "CI": evidence(reg.get("CI"), "status", actual, DIMENSIONS["CI"]),
            "PDF": evidence(reg.get("PDF"), "status", actual, DIMENSIONS["PDF"]),
            "registry_raw": reg,
            "inventory_raw": inv,
        }
        rows.append(row)
    return rows


def summarize(rows):
    result = {
        "chapters": len(rows),
        "books": len({r["book"] for r in rows}),
        "inventory_blob_mismatches": sum(not r["inventory_matches_source"]
                                        for r in rows),
        "dimensions": {},
    }
    for dimension in DIMENSIONS:
        accepted = [r[dimension] for r in rows
                    if r[dimension]["recorded_acceptance"]]
        result["dimensions"][dimension] = {
            "recorded_status_counts": dict(sorted(Counter(
                r[dimension]["recorded_status"] for r in rows).items())),
            "recorded_acceptance": len(accepted),
            "accepted_evidence_blob_state": dict(sorted(Counter(
                v["source_blob_state"] for v in accepted).items())),
        }
    result["both_M_E_recorded_accepted_without_both_technical_pass"] = sum(
        r["M"]["recorded_acceptance"] and r["E"]["recorded_acceptance"]
        and not (r["CI"]["recorded_acceptance"] and r["PDF"]["recorded_acceptance"])
        for r in rows)
    result["unknown_link_with_accepted_same_blob"] = {
        d: sum(r["registry_links"][d] == "unknown"
               and r[d]["recorded_acceptance"]
               and r[d]["source_blob_state"] == "same_blob" for r in rows)
        for d in ("M", "E")
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path,
                        default=Path(__file__).resolve().parents[1])
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--book", help="exact catalog book identifier")
    parser.add_argument("--chapter", help="exact catalog chapter path")
    parser.add_argument("--details", action="store_true",
                        help="include raw evidence for selected chapters")
    args = parser.parse_args()
    try:
        revision, documents, blobs = load_snapshot(args.root, args.ref)
        rows = build_view(documents, blobs)
        if args.book:
            rows = [r for r in rows if r["book"] == args.book]
        if args.chapter:
            rows = [r for r in rows if r["path"] == args.chapter]
        if (args.book or args.chapter) and not rows:
            raise ValueError("requested scope not found in active catalog")
        output = {
            "revision": revision,
            "registry_blobs": {k: blobs.get(p) for k, p in FILES.items()},
            "scope": "active catalog chapters only; drafts and uncatalogued "
                     "supplements excluded",
            "limitations": "Recorded statuses and source blob correspondence "
                           "only; dependencies and evidence are not revalidated. "
                           "No PASS is inferred or awarded.",
            "summary": summarize(rows),
        }
        if args.details or args.chapter:
            output["chapters"] = rows
        print(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True))
    except (ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"audit_registry_view: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
