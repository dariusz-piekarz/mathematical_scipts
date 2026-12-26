"""Preservation of GW-08 spectral Laplacian and integral notation."""
from pathlib import Path
import collections as C
import re
src=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('08-*.tex')).read_text()
root=Path('sources/pl/gw_split_2026_12_25/grf')
dst=(root/'19-laplasjan-kirchhoff-sieci-elektryczne.tex').read_text()
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(src))==C.Counter(find(dst)),env
    print(env,len(find(src)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(src))==C.Counter(labels(dst))
for num,label in re.findall(r'\\atlasref\{GW-(\d{2})::([^}]+)\}',dst):
    assert label in labels(next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob(num+'-*.tex')).read_text())
assert len(re.findall(r'\\int(?:_\{0\}|_0)\^\{?\\infty\}?',dst))==7
for match in re.finditer(r'\\int',dst):
    assert r'\,dt' in dst[match.start():match.start()+130],match.start()
alltext='\n'.join(q.read_text() for q in root.glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
for anchor in ['sec:tg-spectrum-tree','thm:tg-kirchhoff','thm:tg-hodge-harmonic']:assert anchor in labels(dst)
print('PASS: all proof content,',len(labels(dst)),'labels, seven explicit integrals; staged labels',len(ls))
