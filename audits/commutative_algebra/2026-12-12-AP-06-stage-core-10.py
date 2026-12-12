"""Reproducible isolated AP-06 staging, only on AP-01–04 + applied AP-05 patch.
No network, no production write, no formal status changes.
"""
import json
import pathlib
import re
import subprocess
import sys

root = pathlib.Path.cwd()
draft = pathlib.Path(sys.argv[1]).resolve()
def read(path):
    return (root/path).read_bytes().decode("utf-8")
def write(path, value):
    p = root/path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(value.encode("utf-8"))
def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()
def verify(path, expected):
    assert git("hash-object", path) == expected, path
def once(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a,b)
def block(s, key):
    pattern = r"\\begin\{(?:twierdzenie|lemat)\}[^\n]*\n\\label\{"+re.escape(key)+r"\}.*?\\end\{proof\}"
    matches = list(re.finditer(pattern,s,re.S))
    assert len(matches)==1, key
    return matches[0].group()
def examples(s):
    return re.findall(r"\\begin\{przyklad\}.*?\\end\{przyklad\}", s, re.S)
def labels(s):
    return re.findall(r"\\label\{([^}]+)\}",s)
def archive(path, doc, sha):
    verify(path,sha)
    dest="sources/pl/commutative_algebra_migration_archive/"+doc+"-before-AP-06-"+sha[:7]+".tex"
    assert not (root/dest).exists()
    write(dest,read(path))
    verify(dest,sha)
    return read(path)
def ref(key):
    return r"\atlasref{AP-06::"+key+"}{AP-06}"

ap="chapters/pl/commutative_algebra/06-plaskosc-modulow-i-wierna-plaskosc.tex"
ap05="chapters/pl/commutative_algebra/05-moduly-skonczenie-prezentowane-i-idealy-fittinga.tex"
src=draft/ap.replace("chapters/","drafts/",1)
assert subprocess.check_output(["git","hash-object",str(src)],text=True).strip()=="a11cc8e9980e8f3ed2e63b0873dfb8f77647e850"
assert (root/ap05).exists() and not (root/ap).exists()
source=src.read_bytes().decode("utf-8")
aptext="% AP-06 | Algebra przemienna | kandydat migracji\n% Odbiór matematyczny: 2+1 oraz cztery zachowane odbiory historyczne.\n% Formalne E3/DG-01 i odbiór techniczny pozostają otwarte.\n"+"\n".join(source.split("\n")[3:])
write(ap,aptext)
assert aptext.split("\n")[3:]==source.split("\n")[3:]
assert len(labels(aptext))==20 and aptext.count(r"\begin{proof}")==18

alg04="chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex"
alg12="chapters/pl/algebraic_geometry/12-morfizmy-schematow.tex"
alg18="chapters/pl/algebraic_geometry/18-rodziny-plaskie-degeneracje-deformacje.tex"
s=archive(alg04,"ALG-04","be9292f020830905dbe1733eb1735faa3c497120")
old=s
definition=re.findall(r"\\begin\{definicja\}\[Moduł płaski\].*?\\end\{definicja\}",s,re.S)
assert len(definition)==1
s=once(s,definition[0],r"Pojęcie modułu płaskiego przyjmujemy zgodnie z definicją w \atlasref{AA-18::aa:def:flat-module}{AA-18}.")
key="tw:lokalizacja-plaska"
s=once(s,block(s,key),"Płaskość lokalizacji i naturalny izomorfizm iloczynu tensorowego z lokalizacją modułu wynikają z twierdzenia w "+ref(key)+".")
assert examples(s)==examples(old)
assert set(labels(old))-set(labels(s))=={key}
write(alg04,s)

s=archive(alg18,"ALG-18","974c9e0b9f9134f498789319f0b907cd36e4335d")
old=s
notes={
 "ga:thm:family-pid-flat":"Kryterium bezskrętności modułu nad dziedziną ideałów głównych, również bez skończonego generowania, wraz z dowodem znajduje się w ",
 "ga:lem:family-flat-complex":"Lemat o ograniczonym kompleksie modułów płaskich i zmianie pierścienia współczynników wraz z dowodem znajduje się w ",
 "ga:thm:family-dual-flat":"Kryteria płaskości modułów nad pierścieniem R_1 oraz równoważność z wolnością znajdują się w ",
 "ga:thm:family-higher-flat":"Kryteria płaskości modułów nad pierścieniem R_n oraz równoważność z wolnością znajdują się w ",
}
for k,note in notes.items():
    s=once(s,block(s,k),note.replace("R_1","$R_1$").replace("R_n","$R_n$")+ref(k)+".")
count=0
for k in notes:
    raw=r"\ref{"+k+"}"
    count+=s.count(raw)
    s=s.replace(raw,ref(k))
assert count==10, count
assert set(labels(old))-set(labels(s))==set(notes)
# Examples may contain updated references; all other example bytes must match.
expected=examples(old)
for k in notes:
    expected=[e.replace(r"\ref{"+k+"}",ref(k)) for e in expected]
assert examples(s)==expected
write(alg18,s)

s=archive(alg12,"ALG-12","4c9b9f130002c6e953c67ecc10573cfe143dc91c")
old=s
key="ga:lem:affine-flat"
b=block(s,key)
prefix=b.split("\n\nZałóżmy, że $A$ jest płaski nad $R$.")[0]
assert prefix.endswith("jest to homomorfizm na źdźbłach badanego morfizmu.")
new=prefix+"\n\n"+r"""Z definicji płaskości morfizmu badany morfizm jest płaski
wtedy i tylko wtedy, gdy dla każdego ideału pierwszego
$\mathfrak q$ pierścienia $A$ moduł $A_{\mathfrak q}$
jest płaski nad $R_{\mathfrak p}$ względem powyższego
homomorfizmu. Pierścienie $R,A$ są przemienne z jedynką,
a $\varphi$ zachowuje jedynkę, więc lokalne kryterium
płaskości homomorfizmu pierścieni
(\atlasref{AP-06::ap:thm:flat-local-ring-map}{AP-06})
utożsamia ten warunek z płaskością $A$ nad $R$.
Jeżeli $A=0$, oba warunki również zachodzą: schemat
$\Spec A$ jest pusty, a moduł zerowy jest płaski.
\end{proof}"""
s=once(s,b,new)
assert labels(s)==labels(old) and examples(s)==examples(old)
write(alg12,s)

# Update the three explicit qualified importers, preserving all other text.
for path,key,owner in [
 ("chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex","tw:lokalizacja-plaska","ALG-04"),
 ("chapters/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex","tw:lokalizacja-plaska","ALG-04"),
 ("chapters/pl/algebraic_geometry/23-schematy-hilberta-i-quot.tex","ga:thm:family-dual-flat","ALG-18"),
]:
    s=read(path)
    old=r"\atlasref{"+owner+"::"+key+"}{"+owner
    new=r"\atlasref{AP-06::"+key+"}{AP-06"
    write(path,once(s,old,new))

# Catalog and master; preserve formatting by replacing only unique anchors.
p="catalog/books.json"; s=read(p)
assert len(next(b for b in json.loads(s)["books"] if b["id"]=="commutative_algebra")["chapters"])==5
s=once(s,'"'+ap05+'"','"'+ap05+'",\n        "'+ap+'"')
assert len(next(b for b in json.loads(s)["books"] if b["id"]=="commutative_algebra")["chapters"])==6
write(p,s)
p="books/pl/commutative_algebra.tex";s=read(p)
s=once(s,r"\date{5 rozdziałów}",r"\date{6 rozdziałów}")
s=once(s,r"\input{../../"+ap05+"}",r"\input{../../"+ap05+"}\n"+r"\input{../../"+ap+"}")
write(p,s)

proposal=json.loads((draft/"audits/commutative_algebra/2026-12-12-AP-06-preintegration-proposal-09.json").read_text())
p="application/config/ALIASY_PO_SCALENIACH.json";s=read(p);data=json.loads(s)
rows=proposal["qualified_label_aliases_add"]
assert len(rows)==5
for row in rows:
    assert not any((x["old_document"],x["old_label"])==(row["old_document"],row["old_label"]) for x in data["qualified_label_aliases"])
# Insert rows at start, avoiding a rewrite of unrelated JSON.
anchor='"qualified_label_aliases": ['
addition=",\n".join("    "+json.dumps(row,ensure_ascii=False,indent=2).replace("\n","\n    ") for row in rows)
s=once(s,anchor,anchor+"\n"+addition+",")
after=json.loads(s)
assert after["qualified_label_aliases"]==rows+data["qualified_label_aliases"]
assert all(after[k]==v for k,v in data.items() if k!="qualified_label_aliases")
write(p,s)

p="application/tests/test_ap_migration.py";s=read(p)
s=once(s,'self.assertEqual(len(self.ap["chapters"]), 5)','self.assertEqual(len(self.ap["chapters"]), 6)')
s=once(s,' | {"AA-13"}',' | {"AA-13", "ALG-04", "ALG-18"}')
method='''
    def test_ap06_historical_labels(self):
        rows = '''+repr(rows)+'''
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("DA-01", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))

'''
s=once(s,'if __name__ == "__main__":',method+'if __name__ == "__main__":')
write(p,s)
for p,source_id in [("application/tests/test_algebraic_geometry_graph.py","ALG-17"),("application/tests/test_graph_coverage.py","AA-18")]:
    s=read(p)
    write(p,once(s,'("'+source_id+'", "ALG-04", "tw:lokalizacja-plaska")','("'+source_id+'", "AP-06", "tw:lokalizacja-plaska")'))

# Dependencies of transferred proofs follow their new owner, with exact multiplicities.
p="application/tests/test_algebraic_geometry_graph.py"
s=read(p)
moved_dependencies=[
 ("AA-18","aa:tw:tensor-right-exact",2),
 ("KAT-24","cat:thm:derived-les",3),
 ("KAT-24","cat:thm:tor-balanced",3),
 ("KAT-24","cat:cor:tor-flat",3),
]
for target,key,n in moved_dependencies:
    assert read(ap).count(r"\atlasref{"+target+"::"+key+"}")==n
    assert (r"\atlasref{"+target+"::"+key+"}") not in read(alg18)
    s=once(s,'("ALG-18", "'+target+'", "'+key+'"),','("AP-06", "'+target+'", "'+key+'"),')
edges=[
 ("ALG-04","AP-06","tw:lokalizacja-plaska",1),
 ("ALG-12","AP-06","ap:thm:flat-local-ring-map",1),
 ("ALG-18","AP-06","ga:thm:family-pid-flat",4),
 ("ALG-18","AP-06","ga:lem:family-flat-complex",4),
 ("ALG-18","AP-06","ga:thm:family-dual-flat",3),
 ("ALG-18","AP-06","ga:thm:family-higher-flat",3),
 ("ALG-23","AP-06","ga:thm:family-dual-flat",1),
]
for source_id,target,key,n in edges:
    owner={"ALG-04":alg04,"ALG-12":alg12,"ALG-18":alg18,"ALG-23":"chapters/pl/algebraic_geometry/23-schematy-hilberta-i-quot.tex"}[source_id]
    assert read(owner).count(r"\atlasref{"+target+"::"+key+"}")==n, (owner,key,n)
anchor='        needed = {canonical_owner(source) for source, _, _ in expected}'
s=once(s,'        )\n'+anchor,''.join('            '+repr((src,tgt,key))+',\n' for src,tgt,key,n in edges)+'        )\n'+anchor)
anchor='                        expected_counts = {\n'
s=once(s,anchor,anchor+''.join('                            '+repr((src,tgt,key))+': '+str(n)+',\n' for src,tgt,key,n in [("AP-06",tgt,key,n) for tgt,key,n in moved_dependencies]+edges if n!=1))
write(p,s)

# All moved owners unique within active catalog; no bare refs to moved labels remain.
active=[p for b in json.loads(read("catalog/books.json"))["books"] for p in b["chapters"]]
for row in rows:
    k=row["old_label"]
    owners=[p for p in active if r"\label{"+k+"}" in read(p)]
    assert owners==[ap],(k,owners)
    bare=[p for p in active if p!=ap and r"\ref{"+k+"}" in read(p)]
    assert not bare,(k,bare)
print("AP06_CORE_PRESERVATION_PASS: five unique targets, 10 raw refs rewritten, 3 qualified importers, exact archives, AP-06 body unchanged")
