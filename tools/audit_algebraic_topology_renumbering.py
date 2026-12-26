#!/usr/bin/env python3
"""Read-only AT renumbering inventory. No source or registry mutations."""
import argparse
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path
from audit_algebraic_topology_global import mask_comments, chapter_sequence_errors

PLAN = "catalog/algebraic_topology_renumbering_preflight.json"
LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
QUAL = re.compile(r"\\atlasref\s*\{((?:AT|TOP)-(?:1[7-9]|2\d|30))::([^{}]+)\}")
ANY_QUAL = re.compile(r"(?<![\w-])((?:AT|TOP)-(?:1[7-9]|2\d|30))::([^{}\s\"',]+)")
ID = re.compile(r"(?<![\w-])(?:AT|TOP)-(?:1[7-9]|2\d|30)(?!\d)")
REF = re.compile(r"\\(?:ref|eqref|pageref|autoref|nameref|cref|Cref)\s*\{([^{}]+)\}")
SUFFIXES = {".tex",".py",".json",".md",".yml",".yaml",".toml",".txt",".js",".ts",".tsx",".html",".csv",".ps1",".sh",".ini",".cfg",".css",".jsx",".xml",".rst",".jl"}

def read(path):
    return Path(path).read_text(encoding="utf-8-sig")

def js(path):
    return json.loads(read(path))

def blob(path):
    data = Path(path).read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()

def post_cutover(plan, book, out):
    """Validate the actual migration without re-running the pre-migration inventory."""
    paths = book["chapters"]
    assert plan["new_chapter_count"] == 32, "historical AT-17 migration size"
    sequence_errors = chapter_sequence_errors(Path.cwd(), paths, minimum=plan["new_chapter_count"])
    assert not sequence_errors, sequence_errors
    inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/algebraic_topology/[^}]+)\}", read(book["entrypoint"]))
    assert inputs == paths, "book entrypoint order"
    owners = {f"TOP-{Path(p).name[:2]}": set(LABEL.findall(mask_comments(read(p)))) for p in paths}
    candidate = plan["candidate"]
    assert candidate["to"] in paths and not Path(candidate["from"]).exists()
    assert set(candidate["current_label_names"]) <= owners["TOP-17"]
    cfg = js("application/config/ALIASY_PO_SCALENIACH.json")
    aliases = {}
    for a in cfg.get("qualified_label_aliases", []):
        key = (a["old_document"], a["old_label"])
        target = (a["target_document"], a["target_label"])
        assert key not in aliases or aliases[key] == target, ("conflicting alias", key)
        aliases[key] = target
    preserved = alias_count = 0
    for row in plan["renames"]:
        assert row["to"] in paths and not Path(row["from"]).exists(), row
        target = row["new_document"].replace("AT-", "TOP-")
        old = row["old_document"].replace("AT-", "TOP-")
        for label in row["labels"]:
            assert label in owners[target] and label not in owners[old], (target, label)
            for prefix in ("AT-", "TOP-"):
                key = (row["old_document"].replace("AT-", prefix), label)
                assert aliases.get(key) == (target, label), key
                alias_count += 1
            preserved += 1
    assert preserved == sum(len(r["labels"]) for r in plan["renames"]) == 201
    assert alias_count == 402
    registers = {}
    for rel in ("catalog/books.json", "catalog/audit_registry.json", "catalog/example_detail_audit.json",
                "catalog/global_detail_audit.json", "catalog/global_library_inventory.json"):
        item = next(b for b in js(rel)["books"] if b.get("id") == "algebraic_topology")
        regpaths = [r if isinstance(r, str) else r["path"] for r in item["chapters"]]
        # Evidence registries are keyed by stable source path, not display position.
        assert len(regpaths) == len(paths) and set(regpaths) == set(paths), rel
        registers[rel] = len(regpaths)
    qualified = 0
    for path in Path("chapters/pl").rglob("*.tex"):
        for doc, label in re.findall(r"\\atlasref\s*\{(TOP-\d{2,})::([^{}]+)\}", mask_comments(read(path))):
            if int(doc[4:]) < 18:
                continue  # preserve the historical migration endpoint scope
            assert doc in owners and label in owners[doc], (str(path), doc, label)
            qualified += 1
    report = {"stage": "post_cutover_validation", "source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
              "chapters": len(paths), "preserved_labels": preserved, "qualified_aliases": alias_count,
              "qualified_references": qualified, "registers": registers, "errors": [],
              "scope": "Read-only structural migration verification; no mathematical re-audit or PDF acceptance."}
    Path(out).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="at-renumbering-preflight.json")
    args = parser.parse_args()
    plan = js(PLAN)
    rows = plan["renames"]
    by_id = {r["old_document"]:r for r in rows}
    by_path = {r["from"]:r for r in rows}
    candidate = plan["candidate"]
    book = next(b for b in js("catalog/books.json")["books"] if b["id"]=="algebraic_topology" and b["language"]=="pl")
    paths = book["chapters"]
    errors = []
    assert len(rows)==len(by_id)==len(by_path)==14
    if len(paths) >= plan["new_chapter_count"]:
        return post_cutover(plan, book, args.out)
    assert len(paths)==31
    assert [Path(p).name[:2] for p in paths]==[f"{i:02}" for i in range(31)]
    assert set(paths)=={p.as_posix() for p in Path("chapters/pl/algebraic_topology").glob("*.tex")}
    for row in rows:
        assert row["from"] in paths and not Path(row["to"]).exists(), row
        assert blob(row["from"])==row["blob"], ("changed baseline",row["from"])
    assert blob(candidate["from"])==candidate["blob"]
    assert not Path(candidate["to"]).exists()
    old_owners = {f"AT-{Path(p).name[:2]}":LABEL.findall(mask_comments(read(p))) for p in paths}
    candidate_labels = LABEL.findall(mask_comments(read(candidate["from"])))
    assert len(candidate_labels)==candidate["labels"]==28
    new_owners = {by_id.get(doc,{}).get("new_document",doc):ls for doc,ls in old_owners.items()}
    new_owners["AT-17"]=candidate_labels
    assert len(new_owners)==32
    all_labels = [l for ls in new_owners.values() for l in ls]
    duplicates = sorted(l for l,n in collections.Counter(all_labels).items() if n>1)
    if duplicates: errors.append({"duplicate_book_labels":duplicates})
    cfg = js("application/config/ALIASY_PO_SCALENIACH.json")
    existing = cfg.get("qualified_label_aliases",[])
    old_aliases = collections.defaultdict(list)
    for a in existing:
        old_aliases[(a["old_document"],a["old_label"])].append(a)
    proposals = []
    conflicts = []
    for doc,row in by_id.items():
        for label in old_owners[doc]:
            a={"old_document":doc,"old_label":label,"target_document":row["new_document"],"target_label":label}
            if label in new_owners[doc]:
                conflicts.append({"shadow":a})
            for prior in old_aliases.get((doc,label),[]):
                target=by_id.get(prior["target_document"],{}).get("new_document",prior["target_document"])
                if (target,prior["target_label"])!=(a["target_document"],a["target_label"]):
                    conflicts.append({"existing":prior,"candidate":a})
            proposals.append(a)
    retarget=[a for a in existing if a["target_document"] in by_id]
    if conflicts: errors.append({"alias_conflicts":conflicts})
    for a in retarget:
        if a["target_label"] not in old_owners[a["target_document"]]:
            errors.append({"unresolved_existing_alias":a})
    # Record all active occurrences, retaining historical reports without editing them.
    tracked=subprocess.check_output(["git","ls-files","-z"]).decode().split("\0")
    path_rx=re.compile("|".join(re.escape(p) for p in by_path))
    filename_rx=re.compile("|".join(re.escape(Path(p).name) for p in by_path))
    hits=[]
    qualified=[]
    unqualified=[]
    candidate_collisions=[]
    counts=collections.Counter()
    label_set=set(candidate_labels)
    moved_labels={l for doc in by_id for l in old_owners[doc]}
    for rel in tracked:
        if not rel or rel in {PLAN,"tools/audit_algebraic_topology_renumbering.py",".github/workflows/algebraic-topology-renumbering-preflight.yml"}:
            continue
        p=Path(rel)
        if not p.is_file() or p.suffix.lower() not in SUFFIXES:
            continue
        try: raw=read(p)
        except UnicodeDecodeError: continue
        historical=rel.startswith(("audits/","archive/","archives/","sources/","drafts/"))
        area="historical" if historical else ("active_tex" if rel.startswith(("chapters/pl/","books/pl/")) else "catalog" if rel.startswith("catalog/") else "application" if rel.startswith("application/") else "other")
        counts["scanned_"+area]+=1
        src=mask_comments(raw) if p.suffix==".tex" else raw
        if area=="active_tex":
            overlap=sorted(label_set.intersection(LABEL.findall(src)))
            if overlap: candidate_collisions.append({"path":rel,"labels":overlap})
        for i,line in enumerate(src.splitlines(),1):
            ids=sorted(set(ID.findall(line)))
            names=sorted(set(filename_rx.findall(line)))
            full=sorted(set(path_rx.findall(line)))
            if ids or names or full:
                counts["hits_"+area]+=1
                hits.append({"path":rel,"line":i,"area":area,"ids":ids,"paths":full,"filenames":names,"text":line[:400]})
            if area=="active_tex":
                for m in QUAL.finditer(line):
                    doc,label=m.groups()
                    # TOP historically appears in several tools; do not assume it
                    # denotes AT without checking the label and the alias config.
                    canonical=doc.startswith("AT-") and label in old_owners.get(doc,[])
                    old=old_aliases.get((doc,label),[])
                    alias_target=old[0]["target_document"] if len(old)==1 else None
                    qualified.append({"path":rel,"line":i,"document":doc,"label":label,
                        "canonical_old_owner":canonical,"existing_alias":alias_target,
                        "proposed_owner":by_id[doc]["new_document"] if canonical else None})
                for m in REF.finditer(line):
                    for label in m.group(1).split(","):
                        if label.strip() in moved_labels:
                            unqualified.append({"path":rel,"line":i,"label":label.strip()})
    if candidate_collisions: errors.append({"candidate_global_label_collisions":candidate_collisions})
    unresolved=[q for q in qualified if q["document"].startswith("AT-") and not q["canonical_old_owner"] and not q["existing_alias"]]
    if unresolved: errors.append({"unresolved_active_qualified":unresolved})
    registers={}
    for rel in ("catalog/books.json","catalog/audit_registry.json","catalog/example_detail_audit.json","catalog/global_detail_audit.json","catalog/global_library_inventory.json"):
        data=js(rel)
        item=next(b for b in data["books"] if b.get("id")=="algebraic_topology")
        regpaths=[r if isinstance(r,str) else r["path"] for r in item["chapters"]]
        registers[rel]={"rows":len(regpaths),"same_paths":set(regpaths)==set(paths),"same_order":regpaths==paths}
        if set(regpaths)!=set(paths): errors.append({"register_path_mismatch":rel})
    report={"stage":"read_only_inventory","source_commit":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
      "old_chapters":len(paths),"new_chapters":len(new_owners),"preserved_labels":len(proposals),
      "candidate_labels":len(candidate_labels),"candidate_qualified_aliases":proposals,
      "existing_aliases_to_retarget":retarget,"active_qualified_references":qualified,
      "active_unqualified_references_to_moved_labels":unqualified,"registers":registers,
      "counts":dict(counts),"reference_hits":hits,"errors":errors,
      "scope":"Inventory only; no cutover, no mathematical re-audit, no PDF, no global dependency-cycle acceptance."}
    Path(args.out).write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k not in {"candidate_qualified_aliases","active_qualified_references","active_unqualified_references_to_moved_labels","reference_hits"}},ensure_ascii=False,indent=2))
    # Compact review output: enough to inspect active references from CI logs
    # without rewriting any historical report or inferring bare numeric IDs.
    print("AT_ACTIVE_QUALIFIED_BEGIN")
    for item in qualified:
        print(json.dumps(item,ensure_ascii=False))
    print("AT_ACTIVE_QUALIFIED_END")
    active_by_file=collections.defaultdict(list)
    for hit in hits:
        if hit["area"]!="historical":
            active_by_file[hit["path"]].append(hit)
    print("AT_ACTIVE_FILES_BEGIN")
    for rel, items in sorted(active_by_file.items()):
        print(json.dumps({"path":rel,"hits":len(items),
            "ids":sorted({v for h in items for v in h["ids"]}),
            "filenames":sorted({v for h in items for v in h["filenames"]})},
            ensure_ascii=False))
    print("AT_ACTIVE_FILES_END")
    print("AT_ACTIVE_TEX_LINES_BEGIN")
    for hit in hits:
        if hit["area"]=="active_tex":
            print(json.dumps(hit,ensure_ascii=False))
    print("AT_ACTIVE_TEX_LINES_END")
    print("qualified refs",len(qualified),"unqualified refs",len(unqualified),"errors",len(errors))
    return int(bool(errors))

if __name__=="__main__":
    raise SystemExit(main())
