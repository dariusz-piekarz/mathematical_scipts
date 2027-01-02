"""Lossless accounting of labels, legacy fragments and interactive assets."""
from pathlib import Path
import json,re,subprocess,collections,hashlib
root=Path(__file__).resolve().parents[3]
stage=root/"sources/pl/gw_split_2026_12_25"
base=root/"audits/graph_and_knot_theory/migration_baseline_2026_12_25"
baseline={x["id"]:x for p in base.glob("units*.json") for x in json.loads(p.read_text())}
families=("grf","agrf","tgrf","dgr","twz")
maps=[json.loads((stage/(d+"-migration-map.json")).read_text()) for d in families]
def blob(p):
    b=p.read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def tree_blob(path):
    if path.startswith("chapters/pl/graph_and_knot_theory/"):
        archived=str((stage/"legacy"/path).relative_to(root))
        archived_entry=subprocess.check_output(["git","ls-tree","HEAD",archived],cwd=root,text=True).strip()
        if archived_entry:
            return archived_entry.split()[2]
    if path.startswith("application/frontend/plots/"):
        archived=str((stage/"legacy/plots"/Path(path).name).relative_to(root))
        archived_entry=subprocess.check_output(["git","ls-tree","HEAD",archived],cwd=root,text=True).strip()
        if archived_entry:return archived_entry.split()[2]
    out=subprocess.check_output(["git","ls-tree","HEAD",path],cwd=root,text=True).strip()
    assert " blob " in out,(path,out)
    return out.split()[2]
def labels(s):
    return re.findall(r"\\label\{([^}]+)\}",s)

candidate={}
legacy={l["label"]:(x,l) for x in baseline.values() for l in x["labels"]}
assert len(legacy)==1642
chapters={}
for m in maps:
    for c in m["chapters"]:
        p=root/c["path"];assert blob(p)==c["blob"]
        assert c["id"] not in chapters
        chapters[c["id"]]=c
        for label in labels(p.read_text()):
            assert label not in candidate,(label,c)
            candidate[label]=c["id"]
assert len(chapters)==87
mapped={}
for m in maps:
    for item in m["migration_labels"]:
        label=item["old_label"]
        assert label not in mapped and label in legacy
        assert item["target_document"]==candidate[label]
        assert item["old_document"]==legacy[label][0]["id"]
        mapped[label]=item
assert set(mapped)==set(candidate)&set(legacy)
staged={x["old_label"]:x for x in maps[-1]["staged_transfer_labels"]}
assert not (set(staged)&set(mapped))
for label,x in staged.items():
    assert blob(root/x["fragment"])==x["fragment_blob"]
    assert label in labels((root/x["fragment"]).read_text())
residual={}
for x in baseline.values():
    assert tree_blob(x["path"])==x["blob"],x["id"]
    missing=[l["label"] for l in x["labels"] if l["label"] not in mapped]
    if missing:
        residual[x["id"]]={"historical_source":x["path"],"historical_blob":x["blob"],
           "staged_labels":[staged[l] for l in missing if l in staged],
           "unmigrated_labels":[l for l in missing if l not in staged]}
        if residual[x["id"]]["unmigrated_labels"]:
            # Entire untouched legacy unit: preserve it in residual routing.
            assert len(missing)==len(x["labels"]), x["id"]
            residual[x["id"]]["state"]="retain_full_unit_until_owner_verified"
        else:
            residual[x["id"]]["state"]="retain_exact_fragments_until_owner_verified"
            assert set(missing)=={l["old_label"] for l in residual[x["id"]]["staged_labels"]}
assets={}
for m in maps:
    for h in m["html"]:
        name=h["file"];assert name not in assets
        assets[name]=h
environment_owners={
 "gw_18_torus_knots_links_archive.html":"TWZ-01",
 "gw_19_tait_duality_archive.html":"TWZ-08",
 "gw_23_plumbing_chain_archive.html":"TGRF-16",
}
for x in baseline.values():
    for h in x["html"]:
        path=h["paths"][0];name=h["file"];anchor=h["anchor"]
        actual=tree_blob(path)
        if name in assets:
            assert assets[name].get("asset_blob",actual)==actual; assets[name]["asset_blob"]=actual
            if isinstance(anchor,dict):
                owner=assets[name]["target_document"]
                target_anchor=assets[name]["anchor"]
                assert isinstance(target_anchor,dict)
                assert (root/chapters[owner]["path"]).read_text().count(target_anchor["environmentLine"])==1
            else:
                assert anchor in candidate
                assert assets[name]["target_document"]==candidate[anchor]
        else:
            if isinstance(anchor,dict):
                owner=environment_owners[name]
                p=root/chapters[owner]["path"]
                assert p.read_text().count(anchor["environmentLine"])==1
            else:
                assert anchor in staged
                owner=x["id"]
            assets[name]={"old_document":x["id"],"file":name,"anchor":anchor,
                         "target_document":owner,"asset_blob":actual}
assert len(assets)==70
assert sum(len(x["staged_labels"])+len(x["unmigrated_labels"]) for x in residual.values())+len(mapped)==len(legacy)
summary=dict(chapters=len(chapters),candidate_labels=len(candidate),old_labels=len(legacy),
 migrated_old=len(mapped),staged_old=len(staged),retained_full_old=len(legacy)-len(mapped)-len(staged),
 interactive_total=len(assets),interactive_new=sum(not a["target_document"].startswith("GW-") for a in assets.values()))
data={"status":"pre_activation","summary":summary,
 "volume_maps":[{"file":d+"-migration-map.json","blob":blob(stage/(d+"-migration-map.json"))}
                for d in families],
 "residual":residual,"html":list(assets.values())}
(stage/"full-migration-map.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(summary,ensure_ascii=False))
print("All historical labels, source blobs and 70 unique HTML assets accounted for; no active routing changed.")
