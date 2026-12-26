"""Preservation and qualified GW-40 references for GRF-05."""
from pathlib import Path
import collections as C
import re
src=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('04-*.tex')).read_text()
root=Path('sources/pl/gw_split_2026_12_25/grf')
dst=(root/'05-spojnosc-separatory-bloki-i-twierdzenie-mengera.tex').read_text()
normalized=dst.replace(r'''ścieżek jednostkowych (por. także
\atlasref{GW-40::thm:tg-flow-integral-paths}{twierdzenie o rozkładzie przepływu całkowitoliczbowego}).''',r'''ścieżek jednostkowych (por. także twierdzenie
\ref{thm:tg-flow-integral-paths}).''')
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(src))==C.Counter(find(normalized)),env
    print(env,len(find(src)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(src))==C.Counter(labels(dst))
flow=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('40-*.tex')).read_text()
refs=re.findall(r'\\atlasref\{GW-40::([^}]+)\}',dst)
assert C.Counter(refs)==C.Counter(['cor:tg-flow-real-mincut','ch:tg-flow-algorithms','thm:tg-flow-integral-paths','thm:tg-flow-integral-paths'])
assert set(refs)<=set(labels(flow))
alltext='\n'.join(q.read_text() for q in root.glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('PASS: all proof content,',len(labels(dst)),'labels, 4 qualified refs; 5 staged chapters',len(ls),'unique labels.')
