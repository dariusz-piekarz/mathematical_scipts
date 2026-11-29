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


def audit_active(plan, catalog, config, migration):
    """Check the activated layout and preserve the original migration invariants."""
    rows = [r for r in plan["chapters"] if r["target_path"]]
    historical = json.loads(read("catalog/distribution_theory_structure_plan.json"))
    moved = json.loads(read("catalog/distribution_harmonic_split_owners.json"))
    by_old = {r["old_document"]: r for r in plan["chapters"]}
    expected = {b["id"]: [r["target_path"] for r in rows
                           if r["new_document"].startswith(b["prefix"] + "-")]
                for b in plan["books"]}
    for book in plan["books"]:
        registered = next(b for b in catalog["books"] if b["id"] == book["id"])
        assert registered["entrypoint"] == book["entrypoint"]
        assert registered["chapters"] == expected[book["id"]]
        actual_paths = {str(p.relative_to(ROOT)) for p in
                        (ROOT / "chapters/pl" / book["id"]).glob("*.tex")}
        assert actual_paths == set(expected[book["id"]]), (book["id"], actual_paths)
        master = read(book["entrypoint"])
        actual = re.findall(r"\\setcounter\{section\}\{(\d+)\}\s*\\input\{\.\./\.\./([^}]+)\}", master)
        wanted = [(int(r["new_document"].split("-")[1]), r["target_path"])
                  for r in rows if r["new_document"].startswith(book["prefix"]+"-")]
        assert [(int(n)+1, p) for n, p in actual] == wanted
        assert master.count(r"\input{") == len(wanted)
        assert master.count(r"\begin{document}") == master.count(r"\end{document}") == 1
    owners, sources = {}, {}
    for row in rows:
        path, owner = row["target_path"], row["new_document"]
        text = read(path)
        sources[owner] = text
        labels = LABEL.findall(text)
        assert len(labels) == len(set(labels)), path
        assert len(re.findall(r"(?m)^\\section\{", text)) == 1, path
        assert not re.search(r"(?m)^\\setcounter\{section\}", text), path
        stack = []
        for hit in re.finditer(r"\\(begin|end)\{([^}]+)\}", text):
            if hit[1] == "begin":
                stack.append(hit[2])
            else:
                assert stack and stack.pop() == hit[2], (path, hit[2])
        assert not stack, path
        for label in labels:
            assert label not in owners, label
            owners[label] = owner
    # Preserve all historical labels, including later additions to HA.
    for row in historical["chapters"]:
        old = f"DT-{row['number']:02d}"
        assert all(owners.get(l) == by_old[old]["new_document"] for l in row["labels"]), old
    for row in moved:
        assert not (ROOT / row["source_path"]).exists(), row["source_path"]
        assert all(owners.get(l) == row["new_document"] for l in row["labels"]), row["old_document"]
    aliases = {}
    for a in config["qualified_label_aliases"]:
        key = (a["old_document"], a["old_label"])
        target = (a["target_document"], a["target_label"])
        assert key not in aliases, key
        aliases[key] = target
        if target[0].startswith(("DT-", "HA-")):
            assert owners.get(target[1]) == target[0], (key, target)
    assert not set(aliases).intersection(aliases.values()), "alias chain"
    assert not {(v,k) for k,v in owners.items()}.intersection(aliases)
    for a in historical["planned_qualified_aliases"]:
        key = (a["old_document"], a["old_label"])
        target = (owners[a["target_label"]], a["target_label"])
        assert aliases.get(key) == target, (key, target)
    for row in moved:
        for label in row["labels"]:
            assert aliases.get((row["old_document"], label)) == (row["new_document"], label)
    external = set(migration["external_unqualified_labels"])
    cross = defaultdict(set)
    ordinary_external = defaultdict(set)
    for source, text in sources.items():
        for hit in REF.finditer(text):
            label = hit.group(1) or hit.group(2)
            target = owners.get(label)
            if target is None:
                assert label in external, (source,label)
                ordinary_external[source].add(label)
            elif target.split("-")[0] == source.split("-")[0]:
                assert int(target.split("-")[1]) <= int(source.split("-")[1]), (source,label,target)
            else:
                assert source.startswith("HA-") and target.startswith("DT-"), (source,target,label)
                cross[source,target].add(label)
        for doc, label in QUAL.findall(text):
            if doc.startswith(("DT-", "HA-")):
                resolved = aliases.get((doc,label), (doc,label))
                assert owners.get(resolved[1]) == resolved[0], (source,doc,label)
    imports = set(re.findall(r"(?m)^\\importDTreference\{([^}]+)\}", read("books/pl/harmonic_analysis.tex")))
    assert imports == {l for labels in cross.values() for l in labels}, (imports, cross)
    assert not any(re.fullmatch(r"chapters/pl/functional_analysis/(1[789]|2[0-5])-[^/]+\.tex", p)
                   for book in catalog["books"] for p in book["chapters"])
    report = {
        "status": "active_pass",
        "active_counts": {prefix: sum(r["new_document"].startswith(prefix+"-") for r in rows)
                          for prefix in ("DT","HA")},
        "labels": len(owners),
        "cross_book_ordinary_references": [
            {"source": source, "target": target, "labels": sorted(labels)}
            for (source,target),labels in sorted(cross.items())],
        "ordinary_external_af_labels": {k: sorted(v) for k,v in ordinary_external.items()},
        "flat_alias_count": len(aliases),
        "new_or_retargeted_dt_aliases": [
            {"old_document":k[0], "old_label":k[1], "target_document":v[0], "target_label":v[1]}
            for k,v in sorted(aliases.items()) if v[0].startswith(("DT-","HA-"))],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


def main():
    plan = json.loads(read("catalog/distribution_harmonic_split_plan.json"))
    catalog = json.loads(read("catalog/books.json"))
    config = json.loads(read("application/config/ALIASY_PO_SCALENIACH.json"))
    migration = json.loads(read("catalog/distribution_theory_migration.json"))
    if plan["status"] == "active":
        audit_active(plan, catalog, config, migration)
        return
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
