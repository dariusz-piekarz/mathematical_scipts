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


def reconcile_neumann(source, catalog):
    """AM2's general Banach-algebra theorem retains its own canonical label."""
    path = "chapters/pl/mathematical_analysis_ii/07-algebry-banacha-i-szereg-neumanna.tex"
    old, new = "lem:neumann15", "ma2:thm:neumann"
    p = source / path
    body = p.read_text(encoding="utf-8")
    marker = r"\label{" + old + "}" + "\n"
    require(body.count(marker) == 1 and LABEL.findall(masked_source(body)).count(new) == 1,
            "Unexpected AM2 Neumann labels")
    body = body.replace(marker, "", 1)
    old_prose = ("Twierdzenie w przypadku zespolonej algebry Banacha\n"
                 "i jego wersja operatorowa zostały udowodnione\n"
                 "w AF (odpowiednio rozdziały 31 i 15).")
    new_prose = ("Wersję operatorową wykorzystywaną w rachunku różniczkowym\n"
                 "przedstawiono w " + r"\atlasref{RTPC-18::lem:neumann15}{RTPC-18}.")
    require(body.count(old_prose) == 1, "AM2 Neumann prose changed")
    p.write_text(body.replace(old_prose, new_prose, 1), encoding="utf-8")
    am2 = next(b for b in catalog["books"] if b["id"] == "mathematical_analysis_ii")
    pattern = re.compile(r"\\(?:ref|eqref|pageref|autoref|nameref|cref|Cref|vref|Vref)\s*\{([^{}]+)\}|\\hyperref\s*\[([^\[\]]+)\]")
    rewrites = 0
    for name in [am2["entrypoint"], *am2["chapters"]]:
        p = source / name
        original = p.read_text(encoding="utf-8")
        masked = masked_source(original)
        edits = []
        for m in pattern.finditer(masked):
            group = 1 if m[1] is not None else 2
            raw = m[group]
            if old not in [x.strip() for x in raw.split(",")]:
                continue
            revised = re.sub(r"(?<![^,\s])" + re.escape(old) + r"(?![^,\s])", new, raw)
            require(revised != raw, f"Failed Neumann rewrite: {name}")
            edits.append((m.start(group), m.end(group), revised))
        for a, b, value in reversed(edits):
            original = original[:a] + value + original[b:]
        if edits:
            p.write_text(original, encoding="utf-8")
            rewrites += len(edits)
    return rewrites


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
    neumann_rewrites = reconcile_neumann(source, catalog)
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
    # Preserve the historical AM2-qualified target separately from FA-15.
    key = ("AM2-07", "lem:neumann15")
    target = ("AM2-07", "ma2:thm:neumann")
    require(key not in existing or existing[key] == target, f"Neumann alias conflict: {key}")
    if key not in existing:
        additions.append(dict(old_document=key[0], old_label=key[1],
                              target_document=target[0], target_label=target[1]))
    rows.extend(additions)
    p.write_text(json.dumps(aliases, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report = {"source_revision": revision(source), "canonical_chapters": len(book["chapters"]),
              "canonical_labels": len(owners), "added_aliases": len(additions),
              "am2_neumann_reference_rewrites": neumann_rewrites,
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
