#!/usr/bin/env python3
"""Check scoped changes to existing canonical registries, without awarding status."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys

from audit_registry_view import FILES, index_document, unique_object

PROTECTED = frozenset(FILES.values())


def inspect_document(path, before, after, assignment):
    if path not in PROTECTED:
        raise ValueError("not a supported shared registry: " + path)
    # Validate both indexes, including duplicate chapter paths/book identifiers.
    index_document(before, path, path == FILES["catalog"])
    index_document(after, path, path == FILES["catalog"])
    book = assignment["book"]
    allowed = set(assignment["chapters"]) | set(assignment["new_chapters"])
    new_paths = set(assignment["new_chapters"])
    issues = []
    def issue(reason, **detail):
        issues.append({"path": path, "reason": reason, **detail})
    top = lambda obj: {k: v for k, v in obj.items() if k != "books"}
    if top(before) != top(after):
        issue("global_metadata_requires_central_reconciliation")
    old_books = {b["id"]: b for b in before["books"]}
    new_books = {b["id"]: b for b in after["books"]}
    if list(old_books) != list(new_books):
        issue("book_membership_or_order_changed")
    for bid in sorted(set(old_books) & set(new_books)):
        a, b = old_books[bid], new_books[bid]
        if a == b:
            continue
        if bid != book:
            issue("foreign_book_changed", book=bid)
            continue
        meta = lambda obj: {k: v for k, v in obj.items() if k not in ("chapters", "chapter_count")}
        if meta(a) != meta(b):
            issue("book_metadata_requires_central_reconciliation", book=bid)
        if a.get("chapter_count") != b.get("chapter_count"):
            if ("chapter_count" not in a or type(b.get("chapter_count")) is not int
                    or b["chapter_count"] != len(b["chapters"])):
                issue("invalid_chapter_count", book=bid)
        key = (lambda c: c) if path == FILES["catalog"] else (lambda c: c["path"])
        old = {key(c): c for c in a["chapters"]}
        new = {key(c): c for c in b["chapters"]}
        if [p for p in new if p in old] != list(old):
            issue("chapter_removal_or_reorder_requires_migration_review", book=bid)
        for p in sorted(set(old) | set(new)):
            if p not in new:
                issue("chapter_removed", chapter=p)
            elif p not in old and p not in new_paths:
                issue("unreserved_new_chapter_entry", chapter=p)
            elif p in old and old[p] != new[p] and p not in allowed:
                issue("unassigned_chapter_entry_changed", chapter=p)
    return issues


def read_git_json(root, ref, path):
    return json.loads(subprocess.check_output(
        ["git", "-C", str(root), "show", f"{ref}:{path}"]),
        object_pairs_hook=unique_object)


def inspect_commit(root, base, candidate, assignment, paths):
    issues = []
    for path in sorted(PROTECTED.intersection(paths)):
        issues.extend(inspect_document(path, read_git_json(root, base, path),
                                       read_git_json(root, candidate, path), assignment))
    return {"issues": issues, "scope_only": True, "audit_status_changes": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("base")
    parser.add_argument("candidate")
    args = parser.parse_args()
    # Caller supplies the assignment from the pinned ledger and actual diff,
    # not from a model-generated list of presumed changes.
    payload = json.load(sys.stdin, object_pairs_hook=unique_object)
    result = inspect_commit(args.root, args.base, args.candidate,
                            payload["assignment"], payload["paths"])
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        print(f"audit_shared_registry_guard: {exc}", file=sys.stderr)
        sys.exit(2)
