"""Preservation of GW-06, plus external qualified target validation."""
from pathlib import Path
import collections as C
import re
src=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('06-*.tex')).read_text()
root=Path('sources/pl/gw_split_2026_12_25/grf')
dst=(root/'09-macierze-incydencji-cykle-i-przekroje.tex').read_text()
norm=dst.replace(r'w \atlasref{GW-40::ch:tg-flow-algorithms}{rozdziale o algorytmach przepływowych} używaliśmy',r'w rozdziale \ref{ch:tg-flow-algorithms} używaliśmy')
norm=norm.replace('Niech $G$ będzie grafem prostym.\nZakładamy, że $G$ jest skończony i nieskierowany oraz\nże $R\\in\\{\\mathbb Z,\\mathbb Q,\\mathbb R\\}$.','Niech $G$ będzie skończonym grafem prostym nieskierowanym,\na $R\\in\\{\\mathbb Z,\\mathbb Q,\\mathbb R\\}$.')
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(src))==C.Counter(find(norm)),env
    print(env,len(find(src)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(src))==C.Counter(labels(dst))
refs=re.findall(r'\\atlasref\{GW-(\d{2})::([^}]+)\}',dst)
assert len(refs)==6
for num,label in refs:
    text=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob(num+'-*.tex')).read_text()
    assert label in labels(text),(num,label)
alltext='\n'.join(q.read_text() for q in root.glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('PASS: all content,',len(labels(dst)),'labels and six external references; staged labels',len(ls))
