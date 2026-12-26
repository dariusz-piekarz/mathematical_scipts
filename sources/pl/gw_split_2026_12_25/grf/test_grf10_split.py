"""Preservation of GW-10 general and planar coloring material."""
from pathlib import Path
import collections as C
import re
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('10-*.tex')).read_text()
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/10-kolorowania-wierzcholkow-krawedzi-i-listowe.tex').read_text()
m=(p/'migration_parts/GW-10-TGRF-05-planarity.tex').read_text()
o=(p/'migration_parts/GW-10-TGRF-05-planar-coloring.tex').read_text()
a=s.index(r'\section{Kolorowanie wierzchołków: twierdzenie o pięciu kolorach}')
b=s.index(r'\begin{definicja}[Poprawne kolorowanie]',a)
c=s.index(r'\begin{lemat}[Wierzchołek stopnia co najwyżej dwa]',b)
d=s.index(r'\section{Kolorowanie zachłanne i twierdzenie Brooksa}',c)
e=s.index(r'\begin{wniosek}[Kolorowania listowe grafów planarnych]',d)
f=s.index(r'\begin{przyklad}[Graf dwudzielny, który nie jest 2-wybieralny]',e)
assert m==s[:a] and o==s[a:b]+s[c:d]+s[e:f]
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))==C.Counter(find(n)+find(m)+find(o)),env
    print(env,[len(find(x)) for x in [s,n,m,o]])
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(s))+C.Counter(['ch:grf-coloring','sec:grf-vertex-coloring'])==C.Counter(labels(n)+labels(m)+labels(o))
for file,anchor,owner in [('gw_10_minor.html','lem:tg-kuratowski-model-minor',m),('gw_coloring.html','sec:tg-five-color',o),('gw_10_kuratowski.html','thm:tg-kuratowski',m)]:
    assert anchor in owner and sum(anchor in v for v in [n,m,o])==1,file
target=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('52-*.tex')).read_text()
assert 'ch:gw-graph-classes' in labels(target)
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('PASS: all original labels and proof content, three HTML owners; staged labels',len(ls))
