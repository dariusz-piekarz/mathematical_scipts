"""Finite models for graph realization and 0/1-manifold local criteria."""
from itertools import product,combinations_with_replacement
from random import Random
from pathlib import Path
import re

def components(V,E):
    adj={v:set() for v in V}
    for u,v in E:adj[u].add(v);adj[v].add(u)
    remaining=set(V);out=[]
    while remaining:
        a=remaining.pop();seen={a};q=[a]
        for u in q:
            for v in adj[u]-seen:seen.add(v);q.append(v)
        remaining-=seen;out.append(seen)
    return out,adj

def check(n,edges):
    V=set(range(n));deg=[0]*n
    for u,v in edges:deg[u]+=1;deg[v]+=1
    # Subdivide each edge by two distinct internal vertices; even a
    # loop becomes a simple triangle, parallel edges separate.
    divE=[];divV=set(V)
    for i,(u,v) in enumerate(edges):
        a,b=n+2*i,n+2*i+1;divV.update((a,b))
        divE += [(u,a),(a,b),(b,v)]
    assert len({frozenset(e) for e in divE})==len(divE)
    comps,adj=components(divV,divE)
    assert all(len(adj[v])==deg[v] for v in V)
    assert all(len(adj[v])==2 for v in divV-V)
    origComps,_=components(V,edges)
    assert {frozenset(c&V) for c in comps}=={frozenset(c) for c in origComps}
    # Euler characteristic preserved exactly by subdivision.
    for c in comps:
        old=c&V
        old_m=sum(u in old for u,v in edges)
        new_m=sum(u in c for u,v in divE)
        assert len(old)-old_m==len(c)-new_m
        if all(deg[v]<=2 for v in old):
            if len(c)==1: assert old_m==0
            elif any(deg[v]==1 for v in old):
                assert sum(len(adj[v])==1 for v in c)==2 and new_m==len(c)-1
                assert all(len(adj[v]) in (1,2) for v in c)
            else:
                assert all(len(adj[v])==2 for v in c) and new_m==len(c)
    assert (all(len(adj[v]) in (1,2) for v in divV))==(all(d in (1,2) for d in deg))
    assert (all(len(adj[v])==2 for v in divV))==(all(d==2 for d in deg))

count=0
for n in range(4):
    es=list(combinations_with_replacement(range(n),2))
    for mult in product(range(3),repeat=len(es)):
        edges=[e for e,a in zip(es,mult) for _ in range(a)]
        check(n,edges);count+=1
print(count,"exhaustive multigraph realization/subdivision cases PASS")
r=Random(260101)
for _ in range(1000):
    n=r.randrange(1,8)
    edges=[tuple(r.randrange(n) for _ in range(2)) for i in range(r.randrange(20))]
    check(n,edges)
print("1000 random loops/parallel-edge realizations, local degrees and Euler characteristic PASS")
root=Path(__file__).parent.parent
a=(root/"tgrf/01-realizacja-geometryczna-grafu-i-kompleks-cw.tex").read_text()
o=next((root.parents[2]/"sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory").glob("07-*.tex")).read_text()
start=o.index("\\section{Kompleks CW")
end=o.index("\\section{Grupa fundamentalna grafu}")
def proofs(s):return re.findall(r"\\begin\{proof\}.*?\\end\{proof\}",s,re.S)
normal=a.replace("homotopii (\\atlasref{AT-06::lem:hep-cw}{lemat o przedłużaniu homotopii par CW}):","homotopii:")
assert set(proofs(o[start:end]))<=set(proofs(normal))
assert set(re.findall(r"\\label\{([^}]+)\}",o[:end]))<=set(re.findall(r"\\label\{([^}]+)\}",a))
print("historical collapse/tree proof invariants and labels PASS")
