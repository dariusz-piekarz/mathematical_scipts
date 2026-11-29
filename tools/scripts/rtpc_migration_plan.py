"""Prepare a checked, unapplied migration patch for qualified RTPC references.

Ordinary numeric LaTeX references remain a separate plan: replacing them
with reading links would silently change printed references. Do not apply
the patch before registration and retirement are ready in the same commit.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import difflib
import json
from pathlib import Path
import re
import sys

from rtpc_migration_references import revision, masked_source
from backend.latex_parser import read_argument, skip_space


def prepare(source, inventory):
    if revision(source) != inventory["source_revision"]:
        raise ValueError("Source revision differs from inventory")
    if inventory["bad_destinations"] or inventory["missing_origin_assignments"]:
        raise ValueError("Unresolved migration targets")
    by_file = defaultdict(list)
    ordinary, review = [], []
    for row in inventory["incoming"]:
        if row["source_itself_migrating"]:
            continue
        if row["status"] == "qualified_old_owner" and row["command"] == "atlasref":
            by_file[row["path"]].append(row)
        elif row["status"] == "ordinary_old_owner":
            ordinary.append(row)
        else:
            review.append(row)

    patch = []
    changes = []
    for path, rows in sorted(by_file.items()):
        original = (source / path).read_text(encoding="utf-8-sig")
        masked = masked_source(original)
        expected = Counter((r["line"], r["target"]) for r in rows)
        matched = Counter()
        targets = {r["target"]: r["destination"][0]["module"] for r in rows}
        if len(targets) != len({(r["target"], r["destination"][0]["module"]) for r in rows}):
            raise ValueError(f"Conflicting targets in {path}")
        edits = []
        for match in re.finditer(r"\\atlasref\s*\{([^{}]+)\}", masked):
            old = match.group(1).strip()
            line = masked.count("\n", 0, match.start()) + 1
            key = (line, old)
            if not expected[key]:
                continue
            matched[key] += 1
            new = targets[old] + "::" + old.split("::", 1)[1]
            edits.append((match.start(1), match.end(1), new))
            # The second argument is printed in PDF. Correct an explicit
            # old module token there, without rewriting prose or formulas.
            arg_start = skip_space(masked, match.end())
            arg = read_argument(masked, arg_start)
            if arg is None:
                raise ValueError(f"Missing display text: {path}:{line}")
            display = original[arg_start + 1:arg[1] - 1]
            old_module = old.split("::", 1)[0]
            prefix, _, number = old_module.partition("-")
            aliases = {old_module}
            if prefix in {"FA", "AF"}:
                aliases.update({"FA-" + number, "AF-" + number})
            elif prefix in {"AM1", "AM2", "AMII"}:
                aliases.add(prefix + "-" + number)
            pattern = r"(?<![A-Z0-9])(?:" + "|".join(
                re.escape(a) for a in sorted(aliases)) + r")(?![A-Z0-9])"
            new_display = re.sub(pattern, targets[old], display)
            if display != new_display:
                edits.append((arg_start + 1, arg[1] - 1, new_display))
            changes.append({"path": path, "line": line, "old": old,
                            "new": new, "old_display": display,
                            "new_display": new_display})
        if matched != expected:
            raise ValueError(f"Inventory drift in {path}: {expected - matched}; {matched - expected}")
        revised = original
        for start, end, value in sorted(edits, reverse=True):
            revised = revised[:start] + value + revised[end:]
        patch.extend(difflib.unified_diff(
            original.splitlines(keepends=True), revised.splitlines(keepends=True),
            fromfile="a/" + path, tofile="b/" + path))

    for row in ordinary + review:
        lines = (source / row["path"]).read_text(encoding="utf-8-sig").splitlines()
        n = row["line"]
        row["context"] = "\n".join(lines[max(0, n - 2):n + 1])

    return {
        "source_revision": inventory["source_revision"],
        "candidate_revision": inventory["candidate_revision"],
        "qualified_changes": changes,
        "ordinary_numeric_review": ordinary,
        "other_review": review,
        "qualified_files": sorted(by_file),
        "counts": {"qualified_changes": len(changes),
                   "ordinary_numeric_review": len(ordinary),
                   "other_review": len(review),
                   "qualified_files": len(by_file)},
        "warning": "Unapplied patch. Review surrounding prose and register RTPC before use.",
    }, "".join(patch)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", required=True, type=Path)
    parser.add_argument("--inventory", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--patch", required=True, type=Path)
    args = parser.parse_args()
    inventory = json.loads(args.inventory.read_text(encoding="utf-8"))
    plan, patch = prepare(args.source_root.resolve(), inventory)
    args.output.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
    args.patch.write_text(patch, encoding="utf-8")
    print(json.dumps(plan["counts"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
