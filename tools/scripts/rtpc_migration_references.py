"""Read-only inventory of RTPC migration labels and incoming LaTeX references.

Compare the candidate against a separately checked-out integration revision.
No references or active sources are rewritten. Unqualified references with
multiple possible owners are explicitly flagged for human reconciliation.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import masked_source, REPOSITORY_CATEGORIES

MANIFEST = "catalog/extended_differentiation_integration_migration.json"
CANDIDATE = "shared/pl/extended_differentiation_integration/candidate/"
LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
INPUT = re.compile(r"\\input\s*\{([^{}]+)\}")
REFERENCE = re.compile(
    r"\\(ref|eqref|pageref|autoref|nameref|cref|Cref|vref|Vref|atlasref)"
    r"\s*\{([^{}]+)\}|\\(hyperref)\s*\[([^\[\]]+)\]"
)
PREFIX_ALIASES = {"AF": "FA", "AMII": "AM2", "TM": "ME"}


def read(path):
    return masked_source(path.read_text(encoding="utf-8-sig"))


def revision(root):
    return subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", "HEAD"], text=True
    ).strip()


def module(path):
    parts = Path(path).parts
    if len(parts) >= 4 and parts[:2] == ("chapters", "pl"):
        prefix = REPOSITORY_CATEGORIES.get(parts[2])
        number = re.match(r"(\d{2}[AB]?)-", parts[-1])
        if prefix and number:
            return f"{prefix}-{number.group(1)}"
    return None


def canonical_module(value):
    prefix, sep, number = value.partition("-")
    return PREFIX_ALIASES.get(prefix, prefix) + sep + number


def inventory(candidate, source):
    manifest = json.loads((candidate / MANIFEST).read_text(encoding="utf-8"))
    master = candidate / manifest["book"]
    paths = [(master.parent / p).resolve() for p in INPUT.findall(read(master))]
    if len(paths) != 34 or len(set(paths)) != 34:
        raise ValueError("Expected 34 distinct candidate chapter inputs")
    destinations = defaultdict(list)
    for n, path in enumerate(paths, 1):
        content = read(path)
        for match in LABEL.finditer(content):
            destinations[match.group(1).strip()].append({
                "chapter": n, "module": f"RTPC-{n:02}",
                "path": path.relative_to(candidate).as_posix(),
                "line": content.count("\n", 0, match.start()) + 1,
            })

    historical = set()
    intended_origins = defaultdict(set)
    for entry in manifest["staged"]:
        for label in entry["labels"]:
            historical.add(label)
            intended_origins[label].add(entry["source_path"])
    for entry in manifest["added"]:
        historical.update(entry.get("moved_labels", []))
        historical.update(entry.get("preserved_labels", []))
        # Only explicit AM2 migrations extend the old owner set; the
        # AF split lists ME-30 as a comparison source, not a transfer.
        if Path(entry["path"]).name.startswith("am2-"):
            for label in entry.get("preserved_labels", []):
                intended_origins[label].update(entry["source_paths"])

    bad_dest = {label: destinations.get(label, []) for label in sorted(historical)
                if len(destinations.get(label, [])) != 1}
    missing_origins = sorted(historical - intended_origins.keys())

    catalog = json.loads((source / "catalog/books.json").read_text(encoding="utf-8"))
    book_members = defaultdict(set)
    for book in catalog["books"]:
        if book.get("language") != "pl":
            continue
        for path in [book["entrypoint"], *book.get("chapters", [])]:
            book_members[path].add(book["id"])
    scanned = sorted({p.relative_to(source).as_posix()
                      for folder in ("chapters/pl", "books/pl", "shared/pl")
                      for p in (source / folder).rglob("*.tex")
                      if not p.relative_to(source).as_posix().startswith(CANDIDATE)})
    missing_catalog_files = sorted(p for p in book_members
                                   if not (source / p).is_file())

    owners = defaultdict(set)
    for path in scanned:
        for label in LABEL.findall(read(source / path)):
            label = label.strip()
            if label in historical:
                owners[label].add(path)

    mapping = []
    for label in sorted(historical):
        old = intended_origins.get(label, set())
        actual = owners.get(label, set())
        mapping.append({
            "label": label,
            "old_sources": sorted(old),
            "old_modules": sorted({m for p in old if (m := module(p))}),
            "destination": destinations.get(label, []),
            "confirmed_sources": sorted(old & actual),
            "missing_old_sources": sorted(old - actual),
            "other_owners": sorted(actual - old),
        })

    incoming, unrelated = [], []
    source_paths = set().union(*intended_origins.values())
    for path in scanned:
        content = read(source / path)
        membership = book_members.get(path, set())
        for match in REFERENCE.finditer(content):
            command = match.group(1) or match.group(3)
            raw = match.group(2) or match.group(4)
            for target in raw.split(","):
                target = target.strip()
                qualification, sep, label = target.partition("::")
                if not sep:
                    label = target
                if label not in historical:
                    continue
                old = intended_origins.get(label, set())
                actual = owners.get(label, set())
                if sep:
                    target_module = canonical_module(qualification)
                    matching_old = {p for p in old if module(p) == target_module}
                    matching_other = {p for p in actual - old if module(p) == target_module}
                    if matching_old and not matching_other:
                        status = "qualified_old_owner"
                    elif matching_other and not matching_old:
                        status = "qualified_other_owner"
                    else:
                        status = "qualified_review"
                else:
                    # An ordinary reference is scoped by the book in
                    # which it is compiled, not merely by its label.
                    same_book = {p for p in actual if membership & book_members.get(p, set())}
                    if same_book and same_book <= old:
                        status = "ordinary_old_owner"
                    elif same_book and not same_book & old:
                        status = "ordinary_other_owner"
                    elif actual and actual <= old and len(actual) == 1:
                        status = "ordinary_potential_old_owner"
                    else:
                        status = "ordinary_review"
                row = {
                    "path": path, "line": content.count("\n", 0, match.start()) + 1,
                    "command": command, "target": target, "label": label,
                    "status": status, "books": sorted(membership),
                    "source_itself_migrating": path in source_paths,
                    "destination": destinations.get(label, []),
                }
                (unrelated if status.endswith("_other_owner") else incoming).append(row)

    return {
        "candidate_revision": revision(candidate), "source_revision": revision(source),
        "chapters": len(paths), "historical_labels": len(historical),
        "candidate_labels": len(destinations),
        "scanned_files": len(scanned),
        "catalog_members": len(book_members), "missing_catalog_files": missing_catalog_files,
        "bad_destinations": bad_dest, "missing_origin_assignments": missing_origins,
        "missing_source_definitions": [r for r in mapping if r["missing_old_sources"]],
        "labels_with_other_owners": sum(bool(r["other_owners"]) for r in mapping),
        "mapping": mapping, "incoming": incoming, "unrelated": unrelated,
        "counts": dict(sorted(Counter(r["status"] for r in incoming + unrelated).items())),
        "scope": "Polish chapters, books and shared TeX sources; literal references only; no macro expansion.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = inventory(ROOT, args.source_root.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items()
                      if k not in {"mapping", "incoming", "unrelated"}}, ensure_ascii=False))
    if result["bad_destinations"] or result["missing_origin_assignments"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
