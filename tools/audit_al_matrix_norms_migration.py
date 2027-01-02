"""Read-only inventory for insertion of AL-18 and subsequent chapter migration."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = "catalog/linear_algebra_matrix_norms_migration.json"
OUT = ROOT / "al-matrix-norms-migration-preflight.json"
LABEL = re.compile(r"\\label\{([^{}]+)\}")
QUALIFIED = re.compile(r"\\atlasref\{((?:AL|LA)-\d{2})::([^{}]+)\}")
ID = re.compile(r"(?<![\w-])(?:AL|LA)-(?:1[89]|2[0-8])(?!\d)")
SUFFIXES = {".tex", ".py", ".json", ".md", ".yml", ".yaml", ".toml",
            ".txt", ".js", ".ts", ".tsx", ".html", ".csv", ".ps1", ".sh",
            ".ini", ".cfg", ".css", ".jsx", ".xml", ".rst", ".jl"}

def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def content(path):
    return (ROOT / path).read_text(encoding="utf-8")

def main():
    plan = read(PLAN)
    if plan["stage"].startswith("cutover"):
        return verify_after_cutover(plan)
    rows = plan["renames"]
    by_id = {r["old_document"]: r for r in rows}
    by_path = {r["from"]: r for r in rows}
    assert len(rows) == len(by_id) == len(by_path) == 10
    assert [r["old_document"] for r in rows] == [f"LA-{i:02}" for i in range(18, 28)]
    assert [r["new_document"] for r in rows] == [f"LA-{i:02}" for i in range(19, 29)]
    chapter = plan["new_chapter"]
    books = read("catalog/books.json")["books"]
    book = next(b for b in books if b["id"] == "linear_algebra" and b["language"] == "pl")
    paths = book["chapters"]
    assert len(paths) == 27 and paths[17:] == list(by_path)
    assert plan["approved_order"] == paths[:17] + [chapter["to"]] + [r["to"] for r in rows]
    assert set(paths) == {p.relative_to(ROOT).as_posix()
                         for p in (ROOT / "chapters/pl/linear_algebra").glob("*.tex")}
    assert re.findall(r"\\input\{\.\./\.\./(chapters/pl/linear_algebra/[^}]+)\}",
                      content(book["entrypoint"])) == paths
    manifest = read("catalog/linear_algebra_manifest.json")["chapters"]
    assert [m["path"] for m in manifest] == paths
    old_owners, all_labels = {}, []
    for path, meta in zip(paths, manifest):
        data = (ROOT / path).read_bytes()
        assert hashlib.sha256(data).hexdigest() == meta["sha256"], path
        assert len(data) == meta["size_bytes"], path
        labels = LABEL.findall(data.decode("utf-8"))
        assert len(labels) == len(set(labels)), path
        old_owners["LA-" + Path(path).name[:2]] = set(labels)
        all_labels.extend(labels)
    assert len(all_labels) == len(set(all_labels))
    for row in rows:
        data = (ROOT / row["from"]).read_bytes()
        assert blob(data) == row["blob"], row["from"]
        assert hashlib.sha256(data).hexdigest() == row["sha256"]
        assert len(data) == row["size_bytes"]
        assert not (ROOT / row["to"]).exists(), row["to"]
    draft = (ROOT / chapter["from"]).read_bytes()
    assert blob(draft) == chapter["blob"]
    assert not (ROOT / chapter["to"]).exists()
    for path, expected in chapter["dependencies"].items():
        assert blob((ROOT / path).read_bytes()) == expected, path
    new_labels = LABEL.findall(draft.decode("utf-8"))
    assert len(new_labels) == len(set(new_labels)) == 12
    assert not set(new_labels).intersection(all_labels)
    new_owners = {doc: labels for doc, labels in old_owners.items() if doc not in by_id}
    new_owners.update({r["new_document"]: old_owners[r["old_document"]] for r in rows})
    new_owners["LA-18"] = set(new_labels)
    cfg = read("application/config/ALIASY_PO_SCALENIACH.json")
    aliases = cfg.get("qualified_label_aliases", [])
    key = lambda a: (a["old_document"], a["old_label"])
    retargets, candidates, conflicts = [], [], []
    projected = {}
    for a in aliases:
        updated = dict(a)
        doc = a["target_document"]
        if doc in by_id:
            if a["target_label"] not in old_owners[doc]:
                conflicts.append({"reason": "target not owned by current canonical chapter", "alias": a})
            else:
                updated["target_document"] = by_id[doc]["new_document"]
                retargets.append({"before": a, "after": updated})
        k = key(updated)
        if k in projected and projected[k] != updated:
            conflicts.append({"reason": "duplicate alias key", "alias": updated, "prior": projected[k]})
        projected[k] = updated
    for row in rows:
        for label in sorted(old_owners[row["old_document"]]):
            candidate = {"old_document": row["old_document"], "old_label": label,
                         "target_document": row["new_document"], "target_label": label}
            k = key(candidate)
            if label in new_owners.get(row["old_document"], set()):
                conflicts.append({"reason": "alias shadows new canonical label", "alias": candidate})
            if k in projected:
                prior = projected[k]
                if (prior["target_document"], prior["target_label"]) != (candidate["target_document"], label):
                    conflicts.append({"reason": "alias target collision", "alias": candidate, "prior": prior})
            else:
                candidates.append(candidate)
                projected[k] = candidate
    for k, alias in projected.items():
        doc, label = k
        if doc in new_owners and label in new_owners[doc]:
            if (alias["target_document"], alias["target_label"]) != (doc, label):
                conflicts.append({"reason": "existing alias shadows canonical label", "alias": alias})
    # All text files in the exact checkout; histories counted separately.
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    path_rx = re.compile("|".join(re.escape(Path(p).name) for p in by_path))
    current_aliases = {key(a): a for a in aliases}
    counts = Counter()
    hits, refs, unresolved = [], [], []
    skipped = []
    for rel in tracked:
        if not rel or rel in {PLAN, "tools/audit_al_matrix_norms_migration.py",
                              "al-matrix-norms-migration-preflight.json"}:
            continue
        file = ROOT / rel
        if file.suffix.lower() not in SUFFIXES and file.name not in {"Dockerfile", "Makefile"}:
            continue
        if not file.is_file():
            skipped.append(rel)
            continue
        try:
            src = content(rel)
        except UnicodeDecodeError:
            skipped.append(rel)
            continue
        history = rel.startswith(("audits/", "archive/", "archives/"))
        area = ("historical" if history else "active_tex"
                if rel.startswith(("chapters/pl/", "books/pl/"))
                else "catalog" if rel.startswith("catalog/")
                else "application" if rel.startswith("application/")
                else "other")
        for number, line in enumerate(src.splitlines(), 1):
            ids = sorted(set(ID.findall(line)))
            names = sorted(set(path_rx.findall(line)))
            if ids or names:
                counts[area] += 1
                if not history:
                    hits.append({"path": rel, "line": number, "area": area, "ids": ids,
                                 "filenames": names, "text": line[:700]})
            if area != "active_tex" or line.lstrip().startswith("%"):
                continue
            for match in QUALIFIED.finditer(line):
                doc, label = match.groups()
                canonical_doc = "LA-" + doc.split("-")[1]
                if canonical_doc not in old_owners and (canonical_doc, label) not in current_aliases:
                    continue
                alias = current_aliases.get((canonical_doc, label))
                if label in old_owners.get(canonical_doc, set()):
                    owner, target_label = canonical_doc, label
                elif alias:
                    owner, target_label = alias["target_document"], alias["target_label"]
                else:
                    unresolved.append({"path": rel, "line": number, "document": doc, "label": label})
                    continue
                if owner not in by_id and canonical_doc not in by_id:
                    continue
                new_owner = by_id.get(owner, {}).get("new_document", owner)
                refs.append({"path": rel, "line": number, "document": doc, "label": label,
                             "current_owner": owner, "new_owner": new_owner,
                             "target_label": target_label, "canonical": canonical_doc == owner and label == target_label})
                if target_label not in new_owners.get(new_owner, set()):
                    unresolved.append(refs[-1])
    registers = {}
    for rel in ("catalog/audit_registry.json", "catalog/example_detail_audit.json",
                "catalog/global_detail_audit.json", "catalog/global_library_inventory.json"):
        data = read(rel)
        item = next(b for b in data["books"]
                    if any(c.get("path", "").startswith("chapters/pl/linear_algebra/")
                           for c in b.get("chapters", [])))
        assert [c["path"] for c in item["chapters"]] == paths, rel
        registers[rel] = {"chapters": len(item["chapters"]),
                          "path_counts": {p: content(rel).count(p) for p in by_path}}
    report = {"stage": "preflight_no_source_changes",
              "source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
              "renames": rows, "new_chapter": chapter,
              "current_labels": len(all_labels), "new_labels": new_labels,
              "preserved_moved_labels": sum(len(old_owners[r["old_document"]]) for r in rows),
              "candidate_qualified_aliases": candidates, "existing_aliases_to_retarget": retargets,
              "alias_conflicts": conflicts, "active_qualified_references": refs,
              "unresolved_qualified_references": unresolved, "registers": registers,
              "reference_line_counts": dict(counts), "active_reference_hits": hits,
              "skipped_text_files": skipped}
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("stage", "source_commit", "current_labels",
                                            "preserved_moved_labels", "reference_line_counts")}, ensure_ascii=False))
    print("new labels:", len(new_labels), "new aliases:", len(candidates),
          "retargeted aliases:", len(retargets), "qualified references:", len(refs),
          "alias conflicts:", len(conflicts), "unresolved:", len(unresolved),
          "skipped text files:", len(skipped))
    if conflicts or unresolved or skipped:
        raise SystemExit(1)


def verify_after_cutover(plan):
    paths = plan["approved_order"]
    book = next(b for b in read("catalog/books.json")["books"] if b["id"] == "linear_algebra" and b["language"] == "pl")
    assert book["chapters"] == paths
    assert len(paths) == len(set(paths)) == 28
    assert set(paths) == {p.relative_to(ROOT).as_posix() for p in (ROOT / "chapters/pl/linear_algebra").glob("*.tex")}
    assert re.findall(r"\\input\{\.\./\.\./(chapters/pl/linear_algebra/[^}]+)\}", content(book["entrypoint"])) == paths
    owners = {}
    manifest = read("catalog/linear_algebra_manifest.json")["chapters"]
    assert [r["path"] for r in manifest] == paths
    for row in manifest:
        data = (ROOT / row["path"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == row["sha256"]
        assert len(data) == row["size_bytes"]
        ls = LABEL.findall(data.decode("utf-8"))
        assert len(ls) == len(set(ls))
        owners["LA-" + Path(row["path"]).name[:2]] = set(ls)
    all_labels = [l for ls in owners.values() for l in ls]
    assert len(all_labels) == len(set(all_labels))
    cfg = read("application/config/ALIASY_PO_SCALENIACH.json")
    aliases = {}
    for a in cfg["qualified_label_aliases"]:
        k = (a["old_document"], a["old_label"])
        assert k not in aliases or aliases[k] == a
        aliases[k] = a
        if a["target_document"] in owners:
            assert a["target_label"] in owners[a["target_document"]], a
            if a["old_label"] in owners.get(a["old_document"], set()):
                assert (a["old_document"], a["old_label"]) == (a["target_document"], a["target_label"]), a
    count = 0
    for row in plan["renames"]:
        assert not (ROOT / row["from"]).exists()
        data = (ROOT / row["to"]).read_bytes()
        assert blob(data) == row.get("new_blob", row["blob"])
        for label in owners[row["new_document"]]:
            a = aliases[(row["old_document"], label)]
            assert (a["target_document"], a["target_label"]) == (row["new_document"], label)
            count += 1
    assert count == 249
    assert blob((ROOT / plan["new_chapter"]["to"]).read_bytes()) == plan["new_chapter"]["blob"]
    assert len(owners["LA-18"]) == 12
    refs = 0
    for p in (ROOT / "chapters/pl").rglob("*.tex"):
        for doc, label in QUALIFIED.findall(p.read_text(encoding="utf-8")):
            doc = "LA-" + doc.split("-")[1]
            if label in owners.get(doc, set()):
                refs += 1
            else:
                a = aliases.get((doc, label))
                assert a is not None, (p, doc, label)
                if a["target_document"] in owners:
                    assert a["target_label"] in owners[a["target_document"]], a
                refs += 1
    for rel in ("catalog/audit_registry.json", "catalog/example_detail_audit.json", "catalog/global_detail_audit.json", "catalog/global_library_inventory.json"):
        item = next(b for b in read(rel)["books"] if b["id"] == "linear_algebra")
        assert [c["path"] for c in item["chapters"]] == paths, rel
    report = {"stage": "post_cutover_structural_verification", "chapters": len(paths), "labels": len(all_labels), "preserved_moved_labels": count, "qualified_references_checked": refs}
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(report)

if __name__ == "__main__":
    main()
