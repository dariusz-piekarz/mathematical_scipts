from pathlib import Path
import hashlib, json, shutil, subprocess

BASE = "fee81a36ec8ea981ca58868ff488cb5e0b27dcb5"
def git(*a):
    return subprocess.check_output(["git", *a], text=True).strip()
assert git("rev-parse","HEAD") == BASE
p14 = "chapters/pl/commutative_algebra/14-filtracje-algebra-reesa-i-przeciecie-krulla.tex"
p17 = "chapters/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex"
p18 = "chapters/pl/algebraic_geometry/18-rodziny-plaskie-degeneracje-deformacje.tex"
draft = p14.replace("chapters/", "drafts/")
preview = "ap14-migration-preview/"
audit = "audits/commutative_algebra/"
report = audit+"2026-12-13-AP-14-stacked-activation-15.md"
evidence = audit+"2026-12-13-AP-14-new-theory-skeptical-10.md"
expected = {
 draft: "8cd0d8359d7af5abfa8d8a4205bf11b3764311ad",
 p17: "197bf51d9babaae776fc688360c9be7131b655f4",
 p18: "5d156c4eefe8e6a74e3d9a3ed57e175801623ffb",
 preview+"ALG-17.tex.txt": "943ae94640f06a1a8903878f6c681a828af94297",
 preview+"ALG-18.tex.txt": "f785df6dc9a009a467b2663c41d32151d4564cca",
 "application/tests/test_algebraic_geometry_graph.py": "244bf1cd4cba669da54aa167c453a2a86a494095",
 "application/tests/canonical_migration_fixture.py": "259200722adb00890ebe90e5710898085dd700b4",
 "application/tests/test_ap_migration.py": "50ea932c0f7bf3be0a12221ce885394f0b0dfddb",
 "books/pl/commutative_algebra.tex": "b652ec2cc13367db135812a6f0d86ba18bf2ab2d",
 "catalog/books.json": "cdf2651e8c5a627f3bc539195bdde8c5d3a05f15",
 "application/config/ALIASY_PO_SCALENIACH.json": "bfe142bff7cfc8f2541f8bf15a1d687f44928a9f",
 "catalog/commutative_algebra_manifest.json": "dc2b2814f5ea575cefa50e3ab158e0302b2c5cff",
 "catalog/algebraic_geometry_volume_ii_manifest.json": "01abc1c9e14a46bac8bb97407593184b46e149c5",
 "catalog/audit_registry.json": "aaef20edaf8710ae6b09750ef628008ef48ea09b",
 "catalog/global_detail_audit.json": "1e0f60c2d8b610161f1235c4de184a08d5a9cbb7",
 "catalog/example_detail_audit.json": "30da4d485f6912a4dd215eb954abfc7ff62b42bd",
 "catalog/global_library_inventory.json": "5e7e3a6518a15ea43b25d7f71c25e81a9f66cda6",
 "docs/pl/plan_geometrii_algebraicznej.md":"a56023be17f9d7690dec71f836800a1dbea8be0c",
 "docs/pl/plan_algebry_przemiennej.md":"42ec7f58e51e2c14b371b01acce2d668a0fc7da8",
}
for path, sha in expected.items():
    assert git("hash-object",path)==sha, path
def read(p): return Path(p).read_text(encoding="utf-8")
def write(p,s):
    Path(p).parent.mkdir(parents=True,exist_ok=True)
    Path(p).write_text(s,encoding="utf-8")
def load(p): return json.loads(read(p))
def save(p,j): write(p,json.dumps(j,ensure_ascii=False,indent=2)+"\n")
def copy(src,dst):
    Path(dst).parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src,dst)
def manifest(p):
    b=Path(p).read_bytes()
    return {"path":p,"sha256":hashlib.sha256(b).hexdigest(),"size_bytes":len(b)}
donors=[p17,p18]
old=[expected[p] for p in donors]
new=[expected[preview+"ALG-17.tex.txt"],expected[preview+"ALG-18.tex.txt"]]
target=expected[draft]
for p,i in zip(donors,range(2)):
    archive="archive/pl/algebraic_geometry/pre-ap-14/"+Path(p).name
    assert not Path(archive).exists()
    copy(p,archive)
    assert git("hash-object",archive)==old[i]
    mm=load("catalog/algebraic_geometry_volume_ii_manifest.json")
    assert manifest(p) in mm["chapters"]
    copy(preview+["ALG-17.tex.txt","ALG-18.tex.txt"][i],p)
    assert git("hash-object",p)==new[i]
    mm["chapters"]=[manifest(p) if x["path"]==p else x for x in mm["chapters"]]
    save("catalog/algebraic_geometry_volume_ii_manifest.json",mm)
assert not Path(p14).exists()
copy(draft,p14)
assert git("hash-object",p14)==target
for name in ["test_algebraic_geometry_graph.py","canonical_migration_fixture.py","test_ap_migration.py"]:
    copy(preview+name+".txt","application/tests/"+name)
master="books/pl/commutative_algebra.tex"
s=read(master)
assert s.count(r"\date{13 rozdziałów}")==1
last=next(x for x in s.splitlines() if "/13-algebry-z-gradacja" in x)
write(master,s.replace(r"\date{13 rozdziałów}",r"\date{14 rozdziałów}").replace(last,last+"\n"+r"\input{../../"+p14+"}"))
def book(j,id): return next(b for b in j["books"] if b["id"]==id)
def ap(j): return book(j,"commutative_algebra")
p="catalog/books.json";j=load(p);assert len(ap(j)["chapters"])==13;ap(j)["chapters"].append(p14);save(p,j)
p="application/config/ALIASY_PO_SCALENIACH.json";j=load(p);a=load(audit+"2026-12-13-AP-14-migration-map-11.json")["qualified_label_aliases"];assert len(a)==16
keys={(x["old_document"],x["old_label"]) for x in j["qualified_label_aliases"]}
assert not any((x["old_document"],x["old_label"]) in keys for x in a)
j["qualified_label_aliases"].extend(a);save(p,j)
p="catalog/commutative_algebra_manifest.json";j=load(p);assert len(j["chapters"])==13;j["chapters"].append(manifest(p14));save(p,j)
scope="AP-14: migracja 16 jednostek ALG-17/18; historyczne dowody zachowane, odbiór techniczny i formalny otwarte."
remaining="Migracja AP-14; CI/PDF/resolver/provenance, formalizacja i integracja otwarte."
date="2026-12-13"
def donor_records(j):
    b=book(j,"algebraic_geometry_volume_ii")
    return [next(x for x in b["chapters"] if x["path"]==p) for p in donors]
def meta(i): return dict(source_blob=old[i],candidate_blob=new[i],report=report,material_status="historical_coverage_preserved",technical_status="pending",scope=scope,retained_proofs=[52,28][i],retained_examples=[12,13][i])
p="catalog/audit_registry.json";j=load(p)
for i,x in enumerate(donor_records(j)):
    for k in ["R","CI","PDF"]:
        x[k]=dict(status="in_progress" if k=="R" else "stale",pending_source_blob=new[i],date=date,evidence=report,scope=scope,previous=x[k])
ap(j)["chapters"].append(dict(path=p14,M="linked",E="linked",J="unknown",R=dict(status="in_progress",pending_source_blob=target,date=date,evidence=report,scope=remaining),O="unknown",CI="unknown",PDF="unknown",S="unknown"));save(p,j)
p="catalog/global_detail_audit.json";j=load(p)
for i,x in enumerate(donor_records(j)):
    x.update(ap14_migration=meta(i),pending_source_blob=new[i],detail_status="in_progress",stage="migration_technical_pending",remaining=remaining)
ap(j)["chapters"].append(dict(path=p14,baseline_blob=target,detail_status="in_progress",candidate_blob=target,evidence=evidence,coverage="16 historycznych jednostek, 10 dowodów, 3 przykłady, R3/S3 i dwie nowe jednostki po 2+1; odbiór techniczny otwarty.",stage="migration_technical_pending",remaining=remaining,material_audit_reconciliation=dict(state="documented_material_coverage",current_blob=target,report=evidence,date=date,scope=scope,technical_status="pending",independent_scope="documented")));save(p,j)
p="catalog/example_detail_audit.json";j=load(p)
for i,x in enumerate(donor_records(j)):
    x.update(ap14_migration=dict(**meta(i),previous_examples_total=x["examples_total"],previous_examples_reviewed=x["examples_reviewed"]),pending_source_blob=new[i],stage="migration_technical_pending",remaining=remaining,examples_total=[12,13][i],examples_reviewed=[12,13][i])
ap(j)["chapters"].append(dict(path=p14,status="E0",review_scope="historical_examples_preserved_pending_migration_technical",examples_total=3,examples_reviewed=3,candidate_blob=target,report=evidence,stage="migration_technical_pending",remaining=remaining));save(p,j)
p="catalog/global_library_inventory.json";j=load(p)
for i,x in enumerate(donor_records(j)):
    assert x["blob"]==old[i]
    x.update(ap14_migration=meta(i),blob=new[i],audit_status="unverified_at_snapshot")
b=ap(j);b["chapter_count"]=14;b["chapters"].append(dict(display_order=14,path=p14,blob=target,audit_status="unverified_at_snapshot",historical_source_path=draft,historical_source_blob=target,audit_candidates=[evidence,report,audit+"2026-12-13-AP-14-historical-revalidation-07.md"]));save(p,j)
for plan in ["docs/pl/plan_geometrii_algebraicznej.md","docs/pl/plan_algebry_przemiennej.md"]:
    write(plan,read(plan)+"\n\nAP-14 — ograniczony kandydat migracji: 13 jednostek ALG-17 i 3 ALG-18, zachowane konteksty i historyczne odbiory, 16 aliasów, metadane, archiwa oraz trzy testy. Osobna gałąź ap-14-stacked-migration-2026-12-13 oparta na kandydacie AP-13, bez zmian ITER6 lub PR #46. Pozostałe przydziały zachowane. Odbiór techniczny i centralne uzgodnienie bazy otwarte.\n")
write(report,"# AP-14 — kandydat zależny, partia 15\n\nBaza "+BASE+" zawiera niescalony AP-13 (PR #46). Nie jest to uzgodniona baza produkcyjna. Ograniczony zakres z partii 14, bez zmian matematyki. AP-14 "+target+", ALG-17 "+new[0]+", ALG-18 "+new[1]+". Dokładne archiwa "+old[0]+" i "+old[1]+". Master i katalog AP 14/14; 16 aliasów, dwa manifesty z hashami rzeczywistych treści, cztery rejestry, trzy testy. Formalne statusy, aktualne CI/PDF i resolver otwarte. Nie scalać ani nie przenosić rejestrów na ITER6 bez centralnego uzgodnienia z AP-13. Bez ponawiania matematyki.\n")
print("Prepared migration",manifest(p14),flush=True)
