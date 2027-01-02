"""Non-active TWZ candidate, migration ownership and reference audit."""
from pathlib import Path
import collections, hashlib, json, re, subprocess

root=Path(__file__).resolve().parents[4]
stage=root/"sources/pl/gw_split_2026_12_25"
base=root/"audits/graph_and_knot_theory/migration_baseline_2026_12_25"
baseline={x["id"]:x for p in base.glob("units*.json") for x in json.loads(p.read_text())}
idx=json.loads((base/"index.json").read_text())
owners={lab["label"]:(x,lab) for x in baseline.values() for lab in x["labels"]}
assert len(owners)==idx["summary"]["labels"]
maps=[json.loads((stage/(d+"-migration-map.json")).read_text()) for d in ("grf","agrf","tgrf","dgr")]
prior={x["old_label"]:x for m in maps for x in m["migration_labels"]}
assert len(prior)==sum(len(m["migration_labels"]) for m in maps)

def blob(p):
    b=p.read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()

def extract_labels(s):
    return re.findall(r"\\label\{([^}]+)\}",s)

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

def tree_text(path):
    return subprocess.check_output(["git","show","HEAD:"+path],cwd=root,text=True)

def active_path(doc):
    prefixes={"AA":"abstract_algebra","AT":"algebraic_topology","DG":"differential_geometry_and_topology","PRMO":"mathematical_programming","PDE":"partial_differential_equations"}
    kind,num=doc.split("-")
    prefix=f"chapters/pl/{prefixes[kind]}/{num}-"
    paths=subprocess.check_output(["git","ls-tree","-r","HEAD","--name-only"],cwd=root,text=True).splitlines()
    matched=[p for p in paths if p.startswith(prefix) and p.endswith(".tex")]
    assert len(matched)==1,(doc,matched)
    return matched[0]

all_prior_labels={}
for m in maps:
    for ch in m["chapters"]:
        p=root/ch["path"]
        assert blob(p)==ch["blob"],p
        for label in extract_labels(p.read_text()):
            assert label not in all_prior_labels,label
            all_prior_labels[label]=ch

files=sorted((stage/"twz").glob("*.tex"));assert len(files)==20
labels={};texts={};chapters=[];integrals=[]
for p in files:
    d="TWZ-"+p.name[:2];s=p.read_text();texts[d]=s
    for m in re.finditer(r"\\label\{([^}]+)\}",s):
        lab=m[1];assert lab not in labels and lab not in all_prior_labels,lab
        labels[lab]={"document":d,"line":s[:m.start()].count("\n")+1,"blob":blob(p)}
    ints=list(re.finditer(r"\\(?:int|iint|iiint|oint)(?![A-Za-z])",s))
    for m in ints:
        integrals.append({"document":d,"line":s[:m.start()].count("\n")+1,"sample":s[m.start():m.start()+70]})
    counts={"sections":len(re.findall(r"^\\(?:sub)?section\*?\{",s,re.M)),
            "proofs":s.count("\\begin{proof}"),"examples":s.count("\\begin{przyklad}"),
            "tikz":s.count("\\begin{tikzpicture}"),"definitions":s.count("\\begin{definicja}"),
            "labels":len(extract_labels(s)),"local_refs":len(re.findall(r"\\(?:ref|eqref|pageref)\{",s)),
            "qualified_refs":len(re.findall(r"\\atlasref\{",s)),"integrals":len(ints)}
    report=root/"audits/graph_and_knot_theory"/f"2026-12-26-{d}-odbior-kandydata.md"
    assert report.exists(),report
    assert blob(p) in report.read_text(),(d,blob(p))
    chapters.append({"id":d,"path":str(p.relative_to(root)),"blob":blob(p),"counts":counts,
                     "evidence":str(report.relative_to(root))})

migration=[]
for lab,target in sorted(labels.items()):
    if lab in owners:
        x,_=owners[lab]
        migration.append({"old_document":x["id"],"old_label":lab,"old_blob":x["blob"],
                          "target_document":target["document"],"target_label":lab,
                          "target_blob":target["blob"]})
combined=set(prior)|{x["old_label"] for x in migration}
transfer={};consumed_transfers=set()
for p in sorted((stage/"migration_parts").glob("GW-*")):
    intended=re.match(r"GW-(\d+)-(DGR|TD3|TD4|DG3|DG4)-",p.name)
    if not intended:continue
    olddoc="GW-"+intended[1]
    for lab in extract_labels(p.read_text()):
        assert lab not in transfer,(p,lab)
        assert owners[lab][0]["id"]==olddoc,(p,lab)
        if lab in combined:
            assert intended[2]=="DGR" and lab in prior and prior[lab]["target_document"].startswith("DGR-"),(p,lab)
            consumed_transfers.add(lab)
            continue
        transfer[lab]={"old_document":olddoc,"old_label":lab,
                       "target_family":intended[2],"fragment":str(p.relative_to(root)),
                       "fragment_blob":blob(p),"state":"staged_not_active"}
assert len(consumed_transfers)==14,consumed_transfers
for num in [7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,34,50,51,54,55,56,57,58,59,60,61,62,63,64]:
    x=baseline[f"GW-{num:02}"]
    assert {l["label"] for l in x["labels"]} <= combined|set(transfer),x["id"]
    assert tree_blob(x["path"])==x["blob"],x["id"]

qualified=[]
for doc,s in texts.items():
    for m in re.finditer(r"\\(?:ref|eqref|pageref)\{([^}]+)\}",s):
        assert m[1] in labels,(doc,m[1])
    for m in re.finditer(r"\\atlasref\{([^}]+)\}",s):
        target=m[1];old,lab=target.split("::",1)
        if old.startswith("GW-"):
            x,_=owners[lab];assert x["id"]==old,(doc,target,x["id"])
            path=x["path"];source_blob=tree_blob(path);assert source_blob==x["blob"]
            planned=labels[lab]["document"] if lab in labels else prior.get(lab,{}).get("target_document")
            state="same_candidate" if lab in labels else "prior_candidate" if planned else "staged_transfer" if lab in transfer else "future_owner"
        elif old.startswith(("GRF-","AGRF-","TGRF-","DGR-")):
            ch=all_prior_labels[lab];assert ch["id"]==old,(doc,target,ch["id"])
            path=ch["path"];source_blob=blob(root/path);planned=old;state="prior_candidate"
        else:
            path=active_path(old);source_blob=tree_blob(path)
            assert lab in extract_labels(tree_text(path)),(doc,target,path)
            planned=None;state="external_active"
        item={"importer":doc,"line":s[:m.start()].count("\n")+1,
              "current_target":target,"state":state,"planned_target":planned,
              "source":path,"source_blob":source_blob}
        if state=="staged_transfer":item["staged_target"]=transfer[lab]
        qualified.append(item)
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
            q=tree_blob(h["paths"][0])
            html.append({"old_document":x["id"],"file":h["file"],"anchor":anchor,
                         "target_document":labels[anchor]["document"],"asset_blob":q})
        elif isinstance(anchor,dict) and h["file"] in {
            "gw_18_torus_knots_links_archive.html","gw_19_tait_duality_archive.html"}:
            target={"gw_18_torus_knots_links_archive.html":"TWZ-01",
                    "gw_19_tait_duality_archive.html":"TWZ-08"}[h["file"]]
            assert texts[target].count(anchor["environmentLine"])==1
            q=tree_blob(h["paths"][0])
            html.append({"old_document":x["id"],"file":h["file"],"anchor":anchor,
                         "target_document":target,"asset_blob":q})
prior_html={x["file"] for m in maps for x in m["html"]}
assert not prior_html&{x["file"] for x in html}
assert len({x["file"] for x in html})==len(html)
summary={key:sum(ch["counts"][key] for ch in chapters) for key in chapters[0]["counts"]}
summary.update(chapters=20,old_labels=len(migration),new_labels=len(labels)-len(migration),
               incoming_qualified=len(incoming),html=len(html),staged_transfer_labels=len(transfer),consumed_transfer_labels=len(consumed_transfers))
data={"stage":"non_active_candidate","book":"knot_theory","summary":summary,
      "chapters":chapters,"migration_labels":migration,"qualified_references":qualified,
      "incoming_qualified":incoming,"html":html,"staged_transfer_labels":list(transfer.values()),
      "integral_inventory":integrals,"consumed_transfer_labels":sorted(consumed_transfers)}
(stage/"twz-migration-map.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(summary,ensure_ascii=False))
print("qualified states",dict(collections.Counter(x["state"] for x in qualified)))
print("all old intended labels jointly mapped GRF/AGRF/TGRF/DGR/TWZ and remaining staged transfers, local/qualified references, historical source blobs, interactive assets PASS")
