"""Preservation of GW-53 and exact small-graph checks for branch/treewidth."""
from pathlib import Path
import collections as C
import itertools as I
from functools import lru_cache
import re
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('53-*.tex')).read_text()
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/15-szerokosc-drzewowa-sciezkowa-i-galeziowa.tex').read_text()
m=(p/'migration_parts/GW-53-AGRF-13-programowanie-dynamiczne.tex').read_text()
assert m==s[s.index(r'\section{Programowanie dynamiczne na dekompozycji}'):]
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))<=C.Counter(find(n)+find(m)),env
    print(env,[len(find(x)) for x in [s,n,m]],'new',len(find(n)+find(m))-len(find(s)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert set(labels(s))<=set(labels(n)+labels(m)) and len(labels(n)+labels(m))==len(set(labels(n)+labels(m)))
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref

@lru_cache(None)
def branch_trees(m):
    if m==2:return (((0,1),),)
    out=[]
    k=m-1;v=-k
    for T in branch_trees(m-1):
        for i,(a,b) in enumerate(T):
            out.append(T[:i]+T[i+1:]+((a,v),(b,v),(v,k)))
    return tuple(out)
@lru_cache(None)
def cuts(m):
    out=[]
    for T in branch_trees(m):
        cuts=[]
        for a,b in T:
            reached={a};old=None
            while old!=len(reached):
                old=len(reached)
                for x,y in T:
                    if (x,y)==(a,b):continue
                    if x in reached:reached.add(y)
                    if y in reached:reached.add(x)
            left=sum(1<<j for j in reached if j>=0)
            cuts.append(left)
        out.append(tuple(cuts))
    return out
def tw(V,E):
    if not V:return -1
    best=len(V)-1
    for seq in I.permutations(V):
        adj={v:set() for v in V}
        for u,v in E:adj[u].add(v);adj[v].add(u)
        width=0
        for v in seq:
            N=adj[v];width=max(width,len(N))
            for u in N:adj[u].update(N-{u,v});adj[u].discard(v)
            adj[v]=set()
        best=min(best,width)
    return best
def bw(E):
    m=len(E)
    if m<=1:return 0
    size={}
    full=(1<<m)-1
    for mask in range(1,full):
        l=set();r=set()
        for i,(u,v) in enumerate(E):
            (l if mask>>i&1 else r).update([u,v])
        size[mask]=len(l&r)
    return min(max(size[mask] for mask in seq) for seq in cuts(m))
cases=0
for k in range(6):
    V=tuple(range(k));pairs=list(I.combinations(V,2))
    for mask in range(1<<len(pairs)):
        E=tuple(e for j,e in enumerate(pairs) if mask>>j&1)
        if len(E)>6:continue
        t=tw(V,E);b=bw(E)
        assert b<=t+1<=max(2,3*b//2),(V,E,t,b)
        cases+=1
print(cases,'exact graph-width comparisons PASS;',len(ls),'staged labels')
