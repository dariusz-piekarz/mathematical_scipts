"""Preservation of GW-47 theoretical matroids and greedy fragment."""
from pathlib import Path
import collections as C
import re
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('47-*.tex')).read_text()
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/11-matroidy-grafowe-liniowe-i-dualnosc.tex').read_text()
m=(p/'migration_parts/GW-47-AGRF-13-algorytm-zachlanny.tex').read_text()
a=s.index(r'\section{Twierdzenie o algorytmie zachłannym}')
assert m==s[a:]
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))==C.Counter(find(n)+find(m)),env
    print(env,[len(find(x)) for x in [s,n,m]])
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(s))==C.Counter(labels(n)+labels(m))
for num,label in re.findall(r'\\atlasref\{GW-(\d{2})::([^}]+)\}',n):
    assert label in labels(next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob(num+'-*.tex')).read_text()),(num,label)
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('PASS: all original labels and proof content; staged labels',len(ls))
