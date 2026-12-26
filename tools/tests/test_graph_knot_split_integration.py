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
