"""Preservation of GW-43 and explicit Lebesgue notation."""
from pathlib import Path
import collections as C
import re
src=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('43-*.tex')).read_text()
root=Path('sources/pl/gw_split_2026_12_25/grf')
dst=(root/'20-ekspandery-cheeger-i-spacery-losowe.tex').read_text()
norm=dst.replace(r'''miarę Lebesgue'a na prostej przez $\lambda_1$ (w zapisie
całkowym, w odróżnieniu od wartości własnej), otrzymujemy''',r'''miarę Lebesgue'a na prostej przez $\lambda_{\mathbb R}$ (aby nie
mylić jej z wartością własną $\lambda_1$), otrzymujemy''')
norm=norm.replace(r'\mathrm d\lambda_1(t)',r'\mathrm d\lambda_{\mathbb R}(t)').replace(r'''miary Lebesgue'a $\lambda_1$''',r'''miary Lebesgue'a $\lambda_{\mathbb R}$''')
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(src))==C.Counter(find(norm)),env
    print(env,len(find(src)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(src))==C.Counter(labels(dst))
assert dst.count(r'\int_0^\infty')==4 and dst.count(r'\mathrm d\lambda_1(t)')==4
assert r'\lambda_{\mathbb R}' not in dst
alltext='\n'.join(q.read_text() for q in root.glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
assert 'sec:tg-expander-irregular' in labels(dst)
print('PASS: all content,',len(labels(dst)),'labels and 4 explicit Lebesgue integrals; staged labels',len(ls))
