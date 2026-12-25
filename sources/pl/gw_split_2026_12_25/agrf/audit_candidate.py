"""Non-active AGRF candidate cross-reference/ownership audit."""
from pathlib import Path
import json,re,hashlib,subprocess
root=Path(__file__).resolve().parents[4]
stage=root/"sources/pl/gw_split_2026_12_25"
base=root/"audits/graph_and_knot_theory/migration_baseline_2026_12_25"
baseline={x["id"]:x for p in base.glob("units*.json") for x in json.loads(p.read_text())}
idx=json.loads((base/"index.json").read_text())
grf=json.loads((stage/"grf-migration-map.json").read_text())
files=sorted((stage/"agrf").glob("*.tex"));assert len(files)==14
def blob(path):
    s=path.read_bytes()
    return hashlib.sha1(f"blob {len(s)}\0".encode()+s).hexdigest()
labels={};texts={};chapters=[]
for p in files:
    d="AGRF-"+p.name[:2];s=p.read_text();texts[d]=s
    for m in re.finditer(r"\\label\{([^}]+)\}",s):
        lab=m[1];assert lab not in labels,lab
        labels[lab]={"document":d,"line":s[:m.start()].count("\n")+1,"blob":blob(p)}
    counts={"sections":len(re.findall(r"^\\(?:sub)?section\*?\{",s,re.M)),
            "proofs":s.count("\\begin{proof}"),"examples":s.count("\\begin{przyklad}"),
            "tikz":s.count("\\begin{tikzpicture}"),"definitions":s.count("\\begin{definicja}"),
            "labels":len(re.findall(r"\\label\{",s)),
            "local_refs":len(re.findall(r"\\(?:ref|eqref|pageref)\{",s)),
            "qualified_refs":len(re.findall(r"\\atlasref\{",s)),
            "integrals":len(re.findall(r"\\(?:i?i?int|oint)\b",s))}
    assert counts["integrals"]==0,(d,counts)
    report=root/"audits/graph_and_knot_theory"/f"2026-12-26-{d}-odbior-kandydata.md"
    assert report.exists(),report
    assert blob(p) in report.read_text(),(d,blob(p))
    chapters.append({"id":d,"path":str(p.relative_to(root)),"blob":blob(p),"counts":counts,
                     "evidence":str(report.relative_to(root))})
    assert "." not in d
assert not set(labels)&{x["old_label"] for x in grf["migration_labels"]}
owners={lab["label"]:(x,lab) for x in baseline.values() for lab in x["labels"]}
assert len(owners)==idx["summary"]["labels"]
grfmap={x["old_label"]:x for x in grf["migration_labels"]}
migration=[]
for lab,target in sorted(labels.items()):
    if lab in owners:
        x,_=owners[lab]
        migration.append({"old_document":x["id"],"old_label":lab,"old_blob":x["blob"],
                          "target_document":target["document"],"target_label":lab,
                          "target_blob":target["blob"]})
combined=set(grfmap)|{x["old_label"] for x in migration}
for num in [2,37,38,39,40,44,46,47,48,49,53]:
    x=baseline[f"GW-{num:02}"]
    assert {l["label"] for l in x["labels"]} <= combined,x["id"]
    assert blob(root/x["path"])==x["blob"],x["id"]
qualified=[]
for doc,s in texts.items():
    for m in re.finditer(r"\\(?:ref|eqref|pageref)\{([^}]+)\}",s):
        assert m[1] in labels,(doc,m[1])
    for m in re.finditer(r"\\atlasref\{([^}]+)\}",s):
        target=m[1];old,lab=target.split("::",1)
        if old.startswith("GW-"):
            x,_=owners[lab];assert x["id"]==old
            path=root/x["path"];assert blob(path)==x["blob"]
            planned=labels[lab]["document"] if lab in labels else grfmap[lab]["target_document"]
            state="same_candidate" if lab in labels else "grf_candidate"
        else:
            assert old=="PRMO-40"
            path=next((root/"chapters/pl/mathematical_programming").glob("40-*.tex"))
            assert "\\label{"+lab+"}" in path.read_text()
            planned=None;state="external_active"
        qualified.append({"importer":doc,"line":s[:m.start()].count("\n")+1,
                          "current_target":target,"state":state,
                          "planned_target":planned,"active_source":str(path.relative_to(root)),
                          "active_blob":blob(path)})
incoming=[]
for ref in idx["incoming_qualified"]:
    lab=ref["target"].split("::",1)[1]
    if lab in labels:incoming.append({**ref,"planned_target":labels[lab]})
html=[]
for x in baseline.values():
    for h in x["html"]:
        anchor=h["anchor"]
        if isinstance(anchor,str) and anchor in labels:
            assert len(h["paths"])==1
            q=subprocess.check_output(["git","ls-tree","HEAD",h["paths"][0]],cwd=root,text=True).strip()
            assert q and " blob " in q
            html.append({"old_document":x["id"],"file":h["file"],"anchor":anchor,
                         "target_document":labels[anchor]["document"],"asset_blob":q.split()[2]})
assert len(html)==16
for h in grf["html"]:
    assert h["file"] not in {x["file"] for x in html}
summary={key:sum(ch["counts"][key] for ch in chapters) for key in chapters[0]["counts"]}
summary.update(chapters=14,old_labels=len(migration),new_labels=len(labels)-len(migration),incoming_qualified=len(incoming),html=len(html))
data={"stage":"non_active_candidate","book":"graph_algorithms","summary":summary,
      "chapters":chapters,"migration_labels":migration,"qualified_references":qualified,
      "incoming_qualified":incoming,"html":html}
(stage/"agrf-migration-map.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(summary,ensure_ascii=False))
print("all old intended labels jointly mapped GRF/AGRF, all current local/qualified references, historical source blobs, interactive assets PASS")
