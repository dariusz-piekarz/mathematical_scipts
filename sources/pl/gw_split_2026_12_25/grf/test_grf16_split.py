"""Preservation of GW-41 extreme graph and Ramsey material."""
from pathlib import Path
import collections as C
import re
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('41-*.tex')).read_text()
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/16-ekstremalna-teoria-grafow.tex').read_text()
m=(p/'migration_parts/GW-41-GRF-17-ramseya.tex').read_text()
a=s.index(r'\section{Liczby Ramseya i skończone twierdzenie Ramseya}')
b=s.index(r'\section{Zakaz grafów dwudzielnych i twierdzenie Kőváriego--Sósa--Turána}')
c=s.index('Ramseyowskie oszacowanie\ndwumianowe ma charakter')
d=s.index('W kolejnym osobnym\nmodule rozpatrzymy',c)
assert m==s[a:b]+s[c:d]
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))==C.Counter(find(n)+find(m)),env
    print(env,[len(find(x)) for x in [s,n,m]])
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(s))==C.Counter(labels(n)+labels(m))
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('PASS: all original blocks and labels; staged labels',len(ls))
