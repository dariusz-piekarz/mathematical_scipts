"""FSG-04 source drift and incoming references, before activation.

Read an isolated RTPC cutover checkout. Never write the active catalogue here.
"""
import argparse
import json
from pathlib import Path
import re
from collections import Counter

from rtpc_migration_references import ROOT, LABEL, masked_source, revision


def inspect(source):
    source = source.resolve()
    if source == ROOT or ROOT not in source.parents:
        raise ValueError("Use an isolated checkout")
    manifest = json.loads((source / "catalog/function_space_geometry_migration.json").read_text())
    rows = manifest["chapters"]
    if [r["id"] for r in rows] != ["FSG-03", "FSG-04"]:
        raise ValueError("Unexpected FSG inventory")
    old = rows[1]["source_paths"][0]
    active = (source / old).read_text(encoding="utf-8")
    staged = (source / rows[1]["staged_path"]).read_text(encoding="utf-8")
    # Only the obsolete section counter and explicit Lebesgue notation differ.
    normalized = active.replace(r"\setcounter{section}{15}", "").replace(r"\mathrm d\lambda_1(t)", r"\mathrm dt")
    staged_normalized = staged.replace(r"\mathrm d\lambda_1(t)", r"\mathrm dt")
    if normalized.split() != staged_normalized.split():
        raise ValueError("AF16/FSG04 content drift needs review")
    owners = {label: row["id"] for row in rows for label in row["labels"]}
    if len(owners) != 54:
        raise ValueError("Unexpected FSG label inventory")
    for row in rows:
        labels = LABEL.findall(masked_source((source / row["staged_path"]).read_text(encoding="utf-8")))
        if Counter(labels) != Counter(row["labels"]):
            raise ValueError(f"FSG label drift: {row['id']}")
    catalogue = json.loads((source / "catalog/books.json").read_text())
    files = {path: book["id"] for book in catalogue["books"] if book.get("language") == "pl"
             for path in [book["entrypoint"], *book["chapters"]]}
    incoming, collisions = [], []
    pattern = re.compile(r"\\(atlasref|ref|eqref|pageref|autoref|nameref|cref|Cref)\s*\{([^{}]+)\}|\\(hyperref)\s*\[([^\[\]]+)\]")
    for path, book in sorted(files.items()):
        if path == old:
            continue
        text = masked_source((source / path).read_text(encoding="utf-8-sig"))
        for label in LABEL.findall(text):
            if label in owners:
                collisions.append({"path": path, "label": label})
        for m in pattern.finditer(text):
            command, target = (m[1], m[2]) if m[1] else (m[3], m[4])
            prefix, sep, label = target.partition("::")
            if not sep:
                label = target
            if label in owners:
                incoming.append({"path": path, "book": book, "line": text.count("\n", 0, m.start())+1,
                                 "command": command, "target": target, "successor": owners[label] + "::" + label})
    if collisions:
        raise ValueError(f"FSG labels with unexpected active owners: {collisions}")
    return {"source_revision": revision(source), "chapters": 2, "labels": 54,
            "historical_af16_labels": len(rows[1]["labels"]), "semantic_source_match": True,
            "incoming": incoming, "counts": dict(Counter(r["command"] for r in incoming)),
            "decision": "use current AF16 with explicit Lebesgue notation; remove only old section counter",
            "status": "preactivation_review"}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    result = inspect(a.source_root)
    a.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
