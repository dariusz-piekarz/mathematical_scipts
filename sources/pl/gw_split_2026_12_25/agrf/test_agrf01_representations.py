"""Finite tests of adjacency and CSR conversion, and exact GW-37 split."""
from pathlib import Path
import itertools as I
import re
p=Path('sources/pl/gw_split_2026_12_25')
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('37-*.tex')).read_text()
a=s.index(r'\section{Model obliczeń i reprezentacja grafu}')
b=s.index(r'\begin{definicja}[Odkrycie, przetworzenie i rodzic]')
assert (p/'migration_parts/GW-37-AGRF-02-bfs-dfs.tex').read_text()==s[:a]+s[b:]
n=(p/'agrf/01-reprezentacje-grafow-i-model-zlozonosci.tex').read_text()
assert 'sec:tg-algo-model' in n
assert 'def:tg-algo-discovery' not in n
def convert(k,E,directed=False):
    L=[[] for _ in range(k)]
    A=[[0]*k for _ in range(k)]
    d=[0]*k
    for u,v in E:
        L[u].append(v);A[u][v]=1;d[u]+=1
        if not directed:L[v].append(u);A[v][u]=1;d[v]+=1
    o=[0]
    for du in d:o.append(o[-1]+du)
    q=o[:-1].copy();values=[None]*o[-1]
    for u,v in E:
        assert o[u]<=q[u]<o[u+1];values[q[u]]=v;q[u]+=1
        if not directed:
            assert o[v]<=q[v]<o[v+1];values[q[v]]=u;q[v]+=1
    assert q==o[1:]
    assert all(values[o[u]:o[u+1]]==L[u] for u in range(k))
    edge_list={(u,v) for u,li in enumerate(L) for v in li if directed or u<v}
    matrix_edges={(u,v) for u in range(k) for v in range(k) if A[u][v] and (directed or u<v)}
    assert edge_list==matrix_edges==set(E)
    assert len(values)==len(E)*(1 if directed else 2)
count=0
for k in range(6):
    ps=list(I.combinations(range(k),2))
    for mask in range(1<<len(ps)):
        E=[e for i,e in enumerate(ps) if mask>>i&1]
        convert(k,E);count+=1
print(count,'simple undirected graph conversions PASS')
count=0
for k in range(4):
    ps=[(u,v) for u in range(k) for v in range(k) if u!=v]
    for mask in range(1<<len(ps)):
        E=[e for i,e in enumerate(ps) if mask>>i&1]
        convert(k,E,directed=True);count+=1
print(count,'directed graph conversions PASS')
# Multigraph incidence with a loop plus parallel edges.
E=[(0,0,'a'),(0,1,'b'),(0,1,'c')]
L=[[],[]]
for u,v,e in E:L[u].append((v,e));L[v].append((u,e))
assert L==[[(0,'a'),(0,'a'),(1,'b'),(1,'c')],[(0,'b'),(0,'c')]]
assert len(L[0])+len(L[1])==2*len(E)
print('loop and parallel edge incidence PASS')
ls=re.findall(r'\\label\{([^}]+)\}',n);assert len(ls)==len(set(ls))
assert 'ch:tg-podstawy' in next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('01-*.tex')).read_text()
print(len(ls),'labels PASS')
