"""Preservation gate for GW-03 and GW-45 when reorganized into GRF-03/04."""
from pathlib import Path
import collections as C
import re
g=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('45-*.tex')).read_text()
e=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('03-*.tex')).read_text()
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/03-grafy-skierowane-kondensacja-i-turnieje.tex').read_text()
stage=p/'migration_parts/GW-03-GRF-04-euler.tex'
if not stage.exists(): stage=p/'grf/04-szlaki-i-cykle-eulera.tex'
m=stage.read_text()
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(e)+find(g))==C.Counter(find(n)+find(m)),env
    print(env,[len(find(x)) for x in [e,g,n,m]])
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(e)+labels(g))+C.Counter(['sec:grf-directed-euler'])==C.Counter(labels(n)+labels(m))
for file,anchor,owner in [('gw_03_euler_hamilton.html','sec:tg-euler-def',m),('gw_03_hierholzer.html','ex:tg-hierholzer-multigraf',m),('gw_45_tournament_path.html','sec:gw-tournament-hamilton',n)]:
    assert anchor in owner and sum(anchor in text for text in [n,m])==1,file
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('PASS: proof, example, TikZ, label and HTML owner conservation; all staged GRF local refs valid',len(ls))
