"""Preservation of GW-52 and transfer of the general minor definition."""
from pathlib import Path
import collections as C
import re
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('52-*.tex')).read_text()
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/13-klasy-grafow-cieciwowe-i-doskonale.tex').read_text()
m=(p/'migration_parts/GW-52-GRF-14-minory.tex').read_text()
assert m==s[s.index(r'\section{Twierdzenie Robertsona--Seymoura o minorach grafów}'):]
norm=n.replace(r'''Przez minor prosty rozumiemy wynik operacji
z definicji~\ref{def:grf-graph-minor}, z usuwaniem
pętli i nadmiarowych krawędzi równoległych.''',r'''Przez minor prosty rozumiemy wynik operacji
z rozdziału \ref{ch:tg-kuratowski}, z usuwaniem
pętli i nadmiarowych krawędzi równoległych.''').replace(r'''Klasa grafów planarnych jest zamknięta na minory
na mocy \atlasref{GW-10::thm:tg-wagner}{twierdzenia Wagnera}.''',r'''Klasa grafów planarnych jest zamknięta na minory
na mocy twierdzenia Wagnera
\ref{thm:tg-wagner}.''')
old10=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('10-*.tex')).read_text()
a=old10.index(r'\begin{definicja}[Minor grafu]')
b=old10.index(r'\end{definicja}',a)+len(r'\end{definicja}')
minor=old10[a:b].replace(r'\begin{definicja}[Minor grafu]',r'\begin{definicja}[Minor grafu]'+'\n'+r'\label{def:grf-graph-minor}',1)
assert minor in n
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))+C.Counter(find(minor))==C.Counter(find(norm)+find(m)),env
    print(env,[len(find(x)) for x in [s,n,m]])
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labels(s))+C.Counter(['def:grf-graph-minor'])==C.Counter(labels(n)+labels(m))
for num,label in re.findall(r'\\atlasref\{GW-(\d{2})::([^}]+)\}',n):
    assert label in labels(next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob(num+'-*.tex')).read_text())
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('PASS: all original blocks and labels; staged labels',len(ls))
