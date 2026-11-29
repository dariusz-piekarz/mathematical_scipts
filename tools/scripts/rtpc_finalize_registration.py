"""Finalize RTPC ownership in an isolated cutover checkout.

Run only after the AM1, AM2, AF, ME and FSG transformations.
Preserve existing parser entries and curated aliases from the integration base.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
from collections import Counter

from rtpc_migration_references import ROOT, LABEL, masked_source, revision

PARSER = "application/backend/latex_parser.py"
ALIASES = "application/config/ALIASY_PO_SCALENIACH.json"
CATALOG = "catalog/books.json"
FSG = "catalog/function_space_geometry_migration.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def finalize(source, inventory):
    source = source.resolve()
    require(source != ROOT and ROOT in source.parents, "Use isolated checkout")
    require(revision(source) == inventory["source_revision"], "Source revision drift")
    catalog = json.loads((source / CATALOG).read_text(encoding="utf-8"))
    book = next(b for b in catalog["books"] if b["id"] == "extended_differentiation_integration")
    require(len(book["chapters"]) == 34, "Unexpected RTPC scope")
    owners = {}
    for i, path in enumerate(book["chapters"], 1):
        for label in LABEL.findall(masked_source((source / path).read_text(encoding="utf-8"))):
            require(label not in owners, f"Duplicate RTPC label: {label}")
            owners[label] = f"RTPC-{i:02}"
    require(len(owners) == 682, "Unexpected RTPC label count")
    source_owners = {}
    for b in catalog["books"]:
        if b.get("language") != "pl" or b["id"] == book["id"]:
            continue
        for path in b.get("chapters", []):
            for label in LABEL.findall(masked_source((source / path).read_text(encoding="utf-8-sig"))):
                if label in owners:
                    source_owners.setdefault(label, []).append(path)
    fsg = json.loads((source / FSG).read_text(encoding="utf-8"))
    require(len(fsg["chapters"]) == 2, "FSG duplicates not retired")
    for row in fsg["chapters"]:
        require(not (set(row["labels"]) & owners.keys()), "FSG duplicate owner")
    require(not source_owners, f"Active RTPC duplicate owners: {source_owners}")
    p = source / PARSER
    parser = p.read_text(encoding="utf-8")
    entries = [
        ('    "FA": "analiza funkcjonalna",', '    "RTPC": "rozszerzona teoria pochodnej i całki",'),
        ('    "functional_analysis": "FA",', '    "extended_differentiation_integration": "RTPC",'),
    ]
    for anchor, entry in entries:
        if entry not in parser:
            require(parser.count(anchor) == 1, f"Parser anchor changed: {anchor}")
            parser = parser.replace(anchor, anchor + "\n" + entry, 1)
    compile(parser, str(p), "exec")
    p.write_text(parser, encoding="utf-8")
    p = source / ALIASES
    aliases = json.loads(p.read_text(encoding="utf-8-sig"))
    rows = aliases.setdefault("qualified_label_aliases", [])
    existing = {}
    for row in rows:
        key = (row["old_document"], row["old_label"])
        target = (row["target_document"], row["target_label"])
        require(key not in existing or existing[key] == target, f"Existing alias conflict: {key}")
        existing[key] = target
    additions = []
    for row in inventory["mapping"]:
        label = row["label"]
        require(label in owners, f"Missing RTPC owner: {label}")
        for old_module in row["old_modules"]:
            key = (old_module, label)
            target = (owners[label], label)
            require(key not in existing or existing[key] == target, f"Migration alias conflict: {key}")
            if key not in existing:
                additions.append(dict(old_document=key[0], old_label=key[1],
                                      target_document=target[0], target_label=target[1]))
                existing[key] = target
    rows.extend(additions)
    p.write_text(json.dumps(aliases, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report = {"source_revision": revision(source), "canonical_chapters": len(book["chapters"]),
              "canonical_labels": len(owners), "added_aliases": len(additions),
              "active_duplicate_owners": source_owners, "fsg_remaining_chapters": len(fsg["chapters"]),
              "status": "isolated_integration_trial"}
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    p.add_argument("--inventory", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    report = finalize(a.source_root, json.loads(a.inventory.read_text(encoding="utf-8")))
    a.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
