"""Preservation of GW-12 graph polynomials and planar duality."""
from pathlib import Path
import collections as C
import re
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('12-*.tex')).read_text()
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/12-wielomian-tuttego-i-wielomiany-grafowe.tex').read_text()
m=(p/'migration_parts/GW-12-TGRF-07-dualnosc-tutte.tex').read_text()
a=s.index("\\section{Dualność wielomianu Tutte'a}")
b=s.index(r'\section{Kolorowanie grafu dualnego a przepływy}')
c=s.index(r'\begin{twierdzenie}[Dualność kolorowań i przepływów]')
d=s.index(r'\section{Wielomian charakterystyczny matroidu i dalsze specjalizacje}')
assert m==s[a:b]+s[c:d]
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))==C.Counter(find(n)+find(m)),env
    print(env,[len(find(x)) for x in [s,n,m]])
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(s))==C.Counter(labels(n)+labels(m))
assert 'sec:tg-deletion-contraction' in n and 'sec:tg-deletion-contraction' not in m
assert 'thm:tg-kirchhoff' in labels(next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('08-*.tex')).read_text())
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('PASS: all original labels and proof content; staged labels',len(ls))
