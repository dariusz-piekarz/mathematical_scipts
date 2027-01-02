"""Production integration contract for the graph/knot split, including archives."""
from pathlib import Path
import collections,json,re,hashlib,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"application"))
from backend.latex_parser import parse_document,read_curated_aliases
from backend.generator import PROJECT_TEMPLATE_KEYS
from backend.label_registry import Owner,resolve
stage=ROOT/"sources/pl/gw_split_2026_12_25"
routing=json.loads((stage/"activation-routing.json").read_text())
reference_migration=json.loads((stage/"canonical-reference-migration.json").read_text())
full=json.loads((stage/"full-migration-map.json").read_text())
maps=[json.loads((stage/(d+"-migration-map.json")).read_text()) for d in ("grf","agrf","tgrf","dgr","twz")]
base={x["id"]:x for p in (ROOT/"audits/graph_and_knot_theory/migration_baseline_2026_12_25").glob("units*.json") for x in json.loads(p.read_text())}
def blob(path):
    data=path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
catalog=json.loads((ROOT/"catalog/books.json").read_text())["books"]
active={b["id"]:b for b in catalog if b["language"]=="pl"}
docs={};labels={}
for book in [m["book"] for m in maps]+["graph_and_knot_theory"]:
    b=active[book]
    book_text=(ROOT/b["entrypoint"]).read_text()
    assert re.findall(r"\\input\{\.\./\.\./(chapters/pl/[^{}]+)\}",book_text)==b["chapters"]
    assert sorted(b["chapters"])==sorted(str(p.relative_to(ROOT)) for p in (ROOT/"chapters/pl"/book).glob("*.tex"))
    for rel in b["chapters"]:
        p=ROOT/rel;s=p.read_text();doc=parse_document(s,rel)
        assert not doc.warnings,(rel,doc.warnings)
        assert doc.id not in docs;docs[doc.id]=doc
        meta=routing["canonical_chapters"].get(doc.id) or routing["residual"][doc.id]
        migration=reference_migration["changes"].get(rel)
        if migration:
            assert migration["id"]==doc.id and migration["before_blob"]==meta["blob"]
            assert blob(p)==migration["after_blob"]
        else:
            assert blob(p)==meta["blob"]
        if doc.id in routing["canonical_chapters"]:assert blob(ROOT/meta["candidate"])==meta["blob"]
        for l in doc.labels:
            assert l.name not in labels,(doc.id,l.name)
            labels[l.name]=doc.id
        assert (ROOT/"application/config/preambles"/(PROJECT_TEMPLATE_KEYS[doc.id.split("-")[0]]+".tex")).is_file()
assert len(docs)==103 and len(labels)==2111
aliases=read_curated_aliases(ROOT/"application/config/ALIASY_PO_SCALENIACH.json")
owners=[Owner(d.id,l.name,l.entity_id) for d in docs.values() for l in d.labels]
for m in maps:
    for x in m["migration_labels"]:
        old=x["old_document"]+"::"+x["old_label"]
        assert aliases[("",old)]==(x["target_document"],x["target_label"])
        decision=resolve("GRF-01",old,owners,aliases=aliases)
        assert decision.status=="alias_resolved" and decision.owner.document_id==x["target_document"],old
for x in base.values():
    assert blob(ROOT/routing["archived_legacy_root"]/x["path"])==x["blob"]
    for l in x["labels"]:assert l["label"] in labels,(x["id"],l["label"])

# Verify the exact post-activation editorial delta. Reconstruct the prior bytes
# (including the PRMO importer) and check every rewritten target against the
# already-reviewed alias and its actual physical owner. Candidate/archive blobs
# remain immutable; this is not a blanket exception for changed sources.
def text_blob(source):
    data=source.encode()
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
ref_pattern=re.compile(r"\\atlasref\{(GW-\d+::[^{}]+)\}\{([^{}]*)\}")
# parse_document.path may be a Path or a string; use the catalog's known paths.
canonical_targets={d.id+"::"+l.name:rel for rel in
    (p for b in active.values() if b["id"] in [m["book"] for m in maps]+["graph_and_knot_theory"] for p in b["chapters"])
    for d in [parse_document((ROOT/rel).read_text(),rel)] for l in d.labels}
actual_counts=collections.Counter()
for rel,record in reference_migration["changes"].items():
    source=(ROOT/rel).read_text()
    assert text_blob(source)==record["after_blob"],rel
    shift=0; positions=[]
    for edit in record["edits"]:
        pos=edit["start"]+shift
        assert source[pos:pos+len(edit["after"])]==edit["after"],(rel,edit)
        positions.append((pos,edit))
        shift+=len(edit["after"])-len(edit["before"])
        old=ref_pattern.fullmatch(edit["before"])
        if old:
            key,title=old.groups()
            target_doc,target_label=aliases[("",key)]
            target=target_doc+"::"+target_label
            assert canonical_targets[target]==edit["target_path"],(key,target)
            expected=r"\atlasref{"+target+"}{"+title.replace(key.split("::")[0],target_doc)+"}"
            assert edit["after"]==expected
            actual_counts[rel.split("/")[2]]+=1
        else:
            assert rel.endswith("mathematical_programming/40-programowanie-sieciowe-i-kombinatoryczne.tex")
            assert edit["before"]=="na mocy powołanego twierdzenia GW-06, a zbiór jest"
            assert edit["after"]=="na mocy powołanego twierdzenia GRF-09, a zbiór jest"
            assert canonical_targets["GRF-09::thm:tg-incidence-tu"]==edit["target_path"]
    prior=source
    for pos,edit in reversed(positions):
        prior=prior[:pos]+edit["before"]+prior[pos+len(edit["after"]):]
    assert text_blob(prior)==record["before_blob"],rel
    if record["id"] in routing["canonical_chapters"]:
        assert prior==(ROOT/routing["canonical_chapters"][record["id"]]["candidate"]).read_text()
assert dict(actual_counts)==reference_migration["summary"]["counts_by_book"]
assert sum(actual_counts.values())==208 and len(reference_migration["changes"])==47
# Scan all active Polish books, not only the split volumes. Historical aliases
# stay valid for external links, but no current source may use a migrated GW key.
remaining=collections.Counter()
for book in active.values():
    for rel in book["chapters"]:
        source=(ROOT/rel).read_text()
        for m in ref_pattern.finditer(source):
            key=m[1]
            assert ("",key) not in aliases,(rel,key)
            assert key in canonical_targets and key.startswith("GW-"),(rel,key)
            remaining[rel,key]+=1
        assert not re.search(r"\bGW-\d+\b",ref_pattern.sub("",source)),rel
expected=collections.Counter((x["source"],x["target"]) for x in reference_migration["residual_references"])
assert remaining==expected and sum(remaining.values())==20
print("208 canonical reference replacements, one bare reference and 20 live residual links PASS")

# Read the exact registration objects from the live front end, not a duplicate map.
preview=(ROOT/"application/frontend/preview.js").read_text()
def extract(name):
    block=preview.split("const "+name+"=Object.freeze({",1)[1].split("\n});",1)[0]
    return {m[1]:json.loads(m[2].rstrip(",")) for m in re.finditer(r'^\s*"((?:GRF|AGRF|TGRF|DGR|TWZ|GW)-\d\d)":(.*)$',block,re.M)}
plot_ids=extract("ATLAS_AM2_PLOTS");anchors=extract("ATLAS_LOCAL_PLOT_ANCHORS")
expected=collections.defaultdict(dict)
transport={x["file"]:x for x in json.loads((stage/"plot-transport-migration.json").read_text())}
for x in full["html"]:
    doc=x["target_document"];asset=x["file"];anchor=x["anchor"]
    expected[doc][asset]=anchor
    active_asset=ROOT/"application/frontend/plots"/asset
    if asset in transport:
        t=transport[asset]
        archived=ROOT/t["archived_original"]
        assert blob(archived)==t["original_blob"]==x["asset_blob"]
        assert blob(active_asset)==t["active_blob"]
        assert active_asset.read_bytes()==re.sub(rb'https://cdn\.plot\.ly/plotly-(?:2\.35\.2|3\.3\.1)\.min\.js',b'plotly-3.3.1.min.js',archived.read_bytes())
    else:
        assert blob(active_asset)==x["asset_blob"]
    token=anchor["environmentLine"] if isinstance(anchor,dict) else r"\label{"+anchor+"}"
    assert docs[doc].source.count(token)==1,(doc,asset,token)
assert set(plot_ids)==set(anchors)==set(expected)
for doc,data in expected.items():
    assert set(plot_ids[doc])==set(data) and len(plot_ids[doc])==len(data)
    assert anchors[doc]==data
assert sum(map(len,plot_ids.values()))==70
print("103 production chapters, exact archive/label aliases, 70 plot registrations and source anchors PASS")
