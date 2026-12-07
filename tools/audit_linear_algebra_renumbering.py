"""Read-only preflight for the approved AL chapter renumbering.

No checkout files are edited. The report inventories current references, alias
targets, and active register paths before a separately committed cutover.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

PLAN = "catalog/linear_algebra_renumbering_preflight.json"
ID = re.compile(r"(?<![\w-])(?:AL|LA)-(?:1[6-9]|2[0-7])(?!\d)")
LABEL = re.compile(r"\\label\{([^{}]+)\}")
QUALIFIED = re.compile(r"\\atlasref\{((?:AL|LA)-(?:1[6-9]|2[0-7]))::([^{}]+)\}")
TEXT_SUFFIXES = {".tex", ".py", ".json", ".md", ".yml", ".yaml", ".toml",
                 ".txt", ".js", ".ts", ".tsx", ".html", ".csv", ".ps1", ".sh",
                 ".ini", ".cfg", ".css", ".jsx", ".xml", ".rst", ".jl"}

def read_json(root, path):
    return json.loads((root / path).read_text(encoding="utf-8"))

def git_blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def inspect(root):
    plan = read_json(root, PLAN)
    rows = plan["renames"]
    by_id = {r["old_document"]: r for r in rows}
    by_path = {r["from"]: r for r in rows}
    assert len(rows) == len(by_id) == len(by_path) == 12
    assert {r["new_document"] for r in rows} == set(by_id)
    assert len({r["to"] for r in rows}) == 12
    labels_by_old_id = {}
    manifest = read_json(root, "catalog/linear_algebra_manifest.json")
    canonical = {r["path"]: r for r in manifest["chapters"]}
    book = next(b for b in read_json(root, "catalog/books.json")["books"]
                if b["id"] == "linear_algebra" and b["language"] == "pl")
    assert len(book["chapters"]) == len(canonical) == 27
    assert list(canonical) == book["chapters"]
    for row in rows:
        path = row["from"]
        data = (root / path).read_bytes()
        assert git_blob(data) == row["blob"], ("changed chapter", path)
        assert hashlib.sha256(data).hexdigest() == canonical[path]["sha256"]
        assert len(data) == canonical[path]["size_bytes"]
        assert not (root / row["to"]).exists(), ("destination exists", row["to"])
        labels = LABEL.findall(data.decode("utf-8"))
        assert len(labels) == len(set(labels)), ("duplicate label", path)
        labels_by_old_id[row["old_document"]] = labels
    assert sum(map(len, labels_by_old_id.values())) == 310
    new_owners = {r["new_document"]: set(labels_by_old_id[r["old_document"]])
                  for r in rows}
    # Reused chapter numbers are ambiguous without a label. Historical aliases
    # are qualified and must not shadow a new canonical label.
    candidate_aliases = []
    for row in rows:
        for label in labels_by_old_id[row["old_document"]]:
            assert label not in new_owners[row["old_document"]], (
                "historical alias shadows canonical label", row["old_document"], label)
            candidate_aliases.append({
                "old_document": row["old_document"], "old_label": label,
                "target_document": row["new_document"], "target_label": label})
    cfg = read_json(root, "application/config/ALIASY_PO_SCALENIACH.json")
    existing = cfg.get("qualified_label_aliases", [])
    old_aliases = { (a["old_document"], a["old_label"]): a for a in existing }
    conflicts = []
    for a in candidate_aliases:
        prior = old_aliases.get((a["old_document"], a["old_label"]))
        if prior:
            new_target = by_id.get(prior["target_document"], {}).get(
                "new_document", prior["target_document"])
            if (new_target, prior["target_label"]) != (a["target_document"], a["target_label"]):
                conflicts.append({"existing": prior, "candidate": a})
    retarget = [a for a in existing if a["target_document"] in by_id]
    hits = []
    qualified = []
    counts = Counter()
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    path_rx = re.compile("|".join(re.escape(p) for p in by_path))
    for rel in tracked:
        if not rel or rel in {PLAN, "tools/audit_linear_algebra_renumbering.py"}:
            continue
        p = root / rel
        if not p.is_file() or p.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            content = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        history = rel.startswith(("audits/", "archive/", "archives/"))
        area = ("historical" if history else "active_tex"
                if rel.startswith(("chapters/pl/", "books/pl/"))
                else "catalog" if rel.startswith("catalog/")
                else "application" if rel.startswith("application/")
                else "other")
        for number, line in enumerate(content.splitlines(), 1):
            ids = sorted(set(ID.findall(line)))
            paths = sorted(set(path_rx.findall(line)))
            if ids or paths:
                counts[area] += 1
                hits.append({"path": rel, "line": number, "area": area,
                             "ids": ids, "paths": paths, "text": line[:500]})
            if area == "active_tex":
                for m in QUALIFIED.finditer(line):
                    doc = "LA-" + m.group(1).split("-")[1]
                    label = m.group(2)
                    qualified.append({"path": rel, "line": number, "target": doc,
                                      "label": label,
                                      "new_target": by_id[doc]["new_document"],
                                      "label_in_old_chapter": label in labels_by_old_id[doc]})
    registers = {}
    for rel in ("catalog/books.json", "catalog/linear_algebra_manifest.json",
                "catalog/audit_registry.json", "catalog/example_detail_audit.json",
                "catalog/global_detail_audit.json", "catalog/global_library_inventory.json"):
        content = (root / rel).read_text(encoding="utf-8")
        registers[rel] = {p: content.count(p) for p in by_path}
    return {
        "stage": "preflight_no_source_changes",
        "source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
        "renames": rows,
        "preserved_labels": sum(map(len, labels_by_old_id.values())),
        "candidate_qualified_aliases": candidate_aliases,
        "existing_aliases_to_retarget": retarget,
        "alias_conflicts": conflicts,
        "active_qualified_references": qualified,
        "active_qualified_references_not_canonical": [q for q in qualified if not q["label_in_old_chapter"]],
        "register_path_counts": registers,
        "reference_line_counts": dict(counts),
        "reference_hits": hits,
    }


def verify_cutover(root):
    plan = read_json(root, PLAN)
    rows = plan["renames"]
    changes = {r["from"]: r for r in plan["changed_sources"]}
    by_old = {r["old_document"]: r for r in rows}
    assert len(rows) == len(by_old) == 12
    book = next(b for b in read_json(root, "catalog/books.json")["books"]
                if b["id"] == "linear_algebra" and b["language"] == "pl")
    manifest = read_json(root, "catalog/linear_algebra_manifest.json")
    paths = book["chapters"]
    assert len(paths) == 27 and len(set(paths)) == 27
    assert paths == [r["path"] for r in manifest["chapters"]]
    assert [Path(p).name[:2] for p in paths] == [f"{i:02}" for i in range(1, 28)]
    assert set(paths) == {p.relative_to(root).as_posix()
                          for p in (root / "chapters/pl/linear_algebra").glob("*.tex")}
    book_text = (root / book["entrypoint"]).read_text(encoding="utf-8")
    assert re.findall(r"\\input\{\.\./\.\./(chapters/pl/linear_algebra/[^}]+)\}", book_text) == paths
    labels_by_id = {}
    all_labels = []
    for row in manifest["chapters"]:
        p = row["path"]
        data = (root / p).read_bytes()
        assert hashlib.sha256(data).hexdigest() == row["sha256"], p
        assert len(data) == row["size_bytes"], p
        labels = LABEL.findall(data.decode("utf-8"))
        all_labels.extend(labels)
        labels_by_id["LA-" + Path(p).name[:2]] = set(labels)
    assert len(all_labels) == len(set(all_labels))
    for row in rows:
        assert not (root / row["from"]).exists(), row["from"]
        assert row["to"] in paths
        expected = changes.get(row["from"], {}).get("new_blob", row["blob"])
        assert git_blob((root / row["to"]).read_bytes()) == expected, row["to"]
    for row in changes.values():
        assert git_blob((root / row["to"]).read_bytes()) == row["new_blob"], row["to"]
    for file in ("abstract_algebra_manifest.json", "lie_algebras_manifest.json",
                 "representation_theory_manifest.json"):
        for row in read_json(root, "catalog/" + file)["chapters"]:
            data = (root / row["path"]).read_bytes()
            assert hashlib.sha256(data).hexdigest() == row["sha256"], row["path"]
            assert len(data) == row["size_bytes"], row["path"]
    aliases = read_json(root, "application/config/ALIASY_PO_SCALENIACH.json")
    by_key = {}
    for alias in aliases["qualified_label_aliases"]:
        key = (alias["old_document"], alias["old_label"])
        assert key not in by_key or by_key[key] == alias, ("ambiguous alias", key)
        by_key[key] = alias
    count = 0
    for row in rows:
        for label in labels_by_id[row["new_document"]]:
            a = by_key[(row["old_document"], label)]
            assert a["target_document"] == row["new_document"]
            assert a["target_label"] == label
            assert label not in labels_by_id[row["old_document"]], ("shadow", row, label)
            count += 1
    assert count == 310
    legacy = [
        ("LA-29", "def:lin29-grass-taut", "LA-24"),
        ("LA-29", "thm:lin29-grass-atlas", "LA-24"),
        ("LA-30", "thm:lin30-cliff-baza", "LA-25"),
        ("LA-31", "def:lin31-struktura-spinowa", "LA-26"),
        ("LA-31", "prz:lin31-spin3", "LA-26"),
    ]
    for old, label, owner in legacy:
        a = by_key[(old, label)]
        assert (a["target_document"], a["target_label"]) == (owner, label)
        assert label in labels_by_id[owner]
    refs = []
    for file in (root / "chapters/pl").rglob("*.tex"):
        for m in re.finditer(r"\\atlasref\{(LA-(?:1[6-9]|2[0-7]|29|3[012]))::([^{}]+)\}",
                             file.read_text(encoding="utf-8")):
            doc, label = m.groups()
            alias = by_key.get((doc, label))
            owner = doc if label in labels_by_id.get(doc, set()) else (
                alias["target_document"] if alias else None)
            assert owner and label in labels_by_id.get(owner, set()), (
                "unresolved", file.as_posix(), doc, label)
            refs.append({"path": file.relative_to(root).as_posix(), "document": doc,
                         "label": label, "owner": owner})
    registers = {}
    for file in ("audit_registry.json", "example_detail_audit.json",
                 "global_detail_audit.json", "global_library_inventory.json"):
        source = (root / "catalog" / file).read_text(encoding="utf-8")
        assert not any(row["from"] in source for row in rows), file
        data = json.loads(source)
        item = next(b for b in data["books"]
                    if any(c.get("path", "").startswith("chapters/pl/linear_algebra/")
                           for c in b.get("chapters", [])))
        assert [c["path"] for c in item["chapters"]] == paths, file
        registers[file] = len(item["chapters"])
    return {
        "stage": "post_cutover_structural_verification",
        "source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
        "chapters": len(paths), "labels": len(all_labels),
        "preserved_labels": count, "legacy_aliases_retargeted": len(legacy),
        "verified_qualified_references": refs, "registers": registers,
        "technical_scope": "structure, source identity, manifests and alias endpoints; not PDF or full application tests"
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, default=Path("al-renumbering-preflight.json"))
    args = parser.parse_args()
    root = args.root.resolve()
    subsequent = root / 'catalog/linear_algebra_matrix_norms_migration.json'
    if subsequent.exists() and json.loads(subsequent.read_text(encoding='utf-8'))['stage'].startswith('cutover'):
        from audit_al_matrix_norms_migration import verify_after_cutover
        verify_after_cutover(json.loads(subsequent.read_text(encoding='utf-8')))
        args.out.write_text((root / 'al-matrix-norms-migration-preflight.json').read_text(encoding='utf-8'), encoding='utf-8')
        return
    plan = read_json(root, PLAN)
    if plan["stage"].startswith("cutover"):
        report = verify_cutover(root)
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: v for k, v in report.items() if k != "verified_qualified_references"}, ensure_ascii=False))
        print("verified qualified references:", len(report["verified_qualified_references"]))
        return
    report = inspect(root)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("stage", "source_commit", "preserved_labels", "reference_line_counts")}, ensure_ascii=False))
    print("qualified references:", len(report["active_qualified_references"]))
    print("existing alias targets:", len(report["existing_aliases_to_retarget"]))
    print("candidate historical aliases:", len(report["candidate_qualified_aliases"]))
    print("alias conflicts:", len(report["alias_conflicts"]))
    print("qualified references requiring manual review:", len(report["active_qualified_references_not_canonical"]))
    if report["alias_conflicts"]:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
