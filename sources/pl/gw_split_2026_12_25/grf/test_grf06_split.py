"""Preservation of GW-05 matching and Hamiltonian blocks."""
from pathlib import Path
import collections as C
import re
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('05-*.tex')).read_text()
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/06-skojarzenia-i-twierdzenia-halla-koniga.tex').read_text()
m=(p/'migration_parts/GW-05-GRF-08-hamilton.tex').read_text()
a=s.index(r'\section{Ścieżki i cykle Hamiltona}')
b=s.index(r'\section*{Od kombinatoryki do algebry i topologii}')
assert m==s[a:b]
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))==C.Counter(find(n)+find(m)),env
    print(env,[len(find(x)) for x in [s,n,m]])
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(s))==C.Counter(labels(n)+labels(m))
for file,anchor,owner in [('gw_05_konig.html','thm:tg-konig',n),('gw_05_hamilton.html','sec:tg-hamilton',m),('gw_05_dirac.html','thm:tg-dirac',m),('gw_matching.html','thm:tg-berge',n),('gw_05_hall.html','thm:tg-hall',n)]:
    assert anchor in owner and sum(anchor in v for v in [n,m])==1,file
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('PASS: 19 labels and 5 HTML anchors mapped; local refs resolved',len(ls))
