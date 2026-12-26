"""Preservation gate for the three staged owners of GW-02."""
from pathlib import Path
import collections as C
import re
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('02-*.tex')).read_text()
root=Path('sources/pl/gw_split_2026_12_25')
ps=[root/'grf/02-drzewa-lasy-mosty-i-cykle-fundamentalne.tex',root/'migration_parts/GW-02-AGRF-03-bst.tex',root/'migration_parts/GW-02-AGRF-04-red-black.tex']
vals=[p.read_text() for p in ps]
# Only a display conversion in one proof is allowed; mathematical content unchanged.
inline='$F=E(C)\\triangle\\bigtriangleup_{e\\in E(C)\\setminus E(T)} E(C_e)$.'
display='\\[\nF=E(C)\\triangle\\bigtriangleup_{e\\in E(C)\\setminus E(T)} E(C_e).\n\\]'
assert vals[0].count(display)==1
vals[0]=vals[0].replace(display,inline)
a=s.index(r'\subsection{Binarne drzewa poszukiwań}')
b=s.index(r'\subsection{Drzewa czerwono-czarne i ograniczenie wysokości}')
c=s.index(r'\section{Mosty i przekroje krawędziowe}')
assert vals[1]==s[a:b]
assert vals[2]==s[b:c]
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))==sum((C.Counter(find(v)) for v in vals),C.Counter()),env
    print(env,len(find(s)),[len(find(v)) for v in vals])
def labs(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert C.Counter(labs(s))==sum((C.Counter(labs(v)) for v in vals),C.Counter())
print('labels',len(labs(s)),[len(labs(v)) for v in vals])
html=[('gw_02_prufer.html','sec:tg-prufer',0),('gw_bst.html','sec:tg-bst',1),('gw_02_red_black.html','sec:gw-rb-insertion',2),('gw_02_fundamental_cycles_archive.html',r'\begin{definicja}[Cykl fundamentalny]',0),('gw_02_trees_forests.html','sec:tg-def-drzewo',0),('gw_02_rooted_tree.html','sec:tg-ukorzenione',0),('gw_02_bridges.html','sec:tg-mosty',0)]
for plot,anchor,i in html:
    assert [j for j,v in enumerate(vals) if anchor in v]==[i],plot
local='\n'.join(p.read_text() for p in root.glob('grf/*.tex'))
all_labels=labs(local)
assert len(all_labels)==len(set(all_labels))
for r in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',local):
    assert r in all_labels,r
print('PASS: exact split, all labels and seven figure anchors, local refs')
