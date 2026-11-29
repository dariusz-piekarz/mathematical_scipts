"""Read-only preflight for the staged DT/HA split. Run from repository root."""
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABEL = re.compile(r"\\label\{([^}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|autoref|pageref)\{([^}]+)\}|\\hyperref\[([^\]]+)\]")
QUAL = re.compile(r"\\atlasref\{([^}]+)::([^}]+)\}")

def read(path):
    return (ROOT / path).read_text(encoding="utf-8")

def main():
    plan = json.loads(read("catalog/distribution_harmonic_split_plan.json"))
    catalog = json.loads(read("catalog/books.json"))
    config = json.loads(read("application/config/ALIASY_PO_SCALENIACH.json"))
    migration = json.loads(read("catalog/distribution_theory_migration.json"))
    rows = plan["chapters"]
    old_ids = [r["old_document"] for r in rows]
    assert len(old_ids) == len(set(old_ids)) == 58
    for book in plan["books"]:
        ids = [r["new_document"] for r in rows if r["new_document"] and
               r["new_document"].startswith(book["prefix"] + "-")]
        assert ids == [f"{book['prefix']}-{i:02d}" for i in
                       range(1, book["planned_count"] + 1)]
    active = [r for r in rows if r["source_path"]]
    live = next(b["chapters"] for b in catalog["books"]
                if b["id"] == "distribution_theory")
    assert [r["source_path"] for r in active] == live
    assert len({r["target_path"] for r in active}) == len(active)
    owners, old_owners, sources = {}, {}, {}
    for r in active:
        src = read(r["source_path"])
        sources[r["old_document"]] = src
        for label in LABEL.findall(src):
            assert label not in owners, label
            owners[label] = r["new_document"]
            old_owners[label] = r["old_document"]
    external = set(migration["external_unqualified_labels"])
    cross = defaultdict(set)
    unresolved = []
    ordinary_external = defaultdict(set)
    for r in active:
        old, new = r["old_document"], r["new_document"]
        for hit in REF.finditer(sources[old]):
            label = hit.group(1) or hit.group(2)
            target = owners.get(label)
            if target is None:
                if label in external:
                    ordinary_external[new].add(label)
                else:
                    unresolved.append((old, label))
            elif target.split("-")[0] != new.split("-")[0]:
                cross[(new, target)].add(label)
    assert not unresolved, unresolved
    # Retarget all existing historical aliases that currently refer to DT.
    aliases = {}
    canonical = {(owner, label) for label, owner in owners.items()}
    for a in config["qualified_label_aliases"]:
        key = (a["old_document"], a["old_label"])
        target = (a["target_document"], a["target_label"])
        if target[0].startswith("DT-"):
            assert old_owners.get(target[1]) == target[0], (key, target)
            target = (owners[target[1]], target[1])
        if key == target:
            continue
        if key in aliases:
            assert aliases[key] == target, (key, target, aliases[key])
        aliases[key] = target
    for label, new in owners.items():
        key = (old_owners[label], label)
        target = (new, label)
        if key == target:
            continue
        if key in aliases:
            assert aliases[key] == target, (key, target, aliases[key])
        aliases[key] = target
    assert not canonical.intersection(aliases), "historical alias collides with new canonical label"
    assert not set(aliases).intersection(aliases.values()), "alias chain detected"
    incoming = defaultdict(set)
    # Inspect literal atlasref references in all currently catalogued chapters.
    for book in catalog["books"]:
        for path in book["chapters"]:
            for doc, label in QUAL.findall(read(path)):
                if not doc.startswith("DT-"):
                    continue
                target = aliases.get((doc, label), (doc, label))
                if target != (doc, label):
                    incoming[path].add((doc, label, *target))
    summary = {
        "status": "preflight_pass",
        "active_counts": {prefix: sum(r["new_document"].startswith(prefix + "-")
                                      for r in active) for prefix in ("DT", "HA")},
        "labels": len(owners),
        "cross_book_ordinary_references": [
            {"source": source, "target": target, "labels": sorted(labels)}
            for (source, target), labels in sorted(cross.items())],
        "ordinary_external_af_labels": {k: sorted(v) for k, v in ordinary_external.items()},
        "qualified_reference_rewrites": {k: sorted(v) for k, v in incoming.items()},
        "flat_alias_count": len(aliases),
        "new_or_retargeted_dt_aliases": [
            {"old_document": k[0], "old_label": k[1],
             "target_document": v[0], "target_label": v[1]}
            for k, v in sorted(aliases.items()) if k[0].startswith("DT-") or
            v[0].startswith(("DT-", "HA-"))],
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
