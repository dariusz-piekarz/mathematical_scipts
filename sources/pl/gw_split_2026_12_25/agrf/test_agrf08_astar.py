"""Execute exact A* listing with admissible (possibly inconsistent) heuristics."""
from itertools import product
from random import Random
from pathlib import Path
import re
r=Path(__file__).parent
s=(r/"08-astar-i-wyszukiwanie-tras.tex").read_text()
code,=re.findall(r"\\begin\{lstlisting\}\[style=python\]\n(.*?)\\end\{lstlisting\}",s,re.S)
ns={};exec(compile(code,"<AGRF-08 listing>","exec"),ns);astar=ns["astar"]

def graph(n,edges):
    adj=[[] for _ in range(n)]
    A=[[None]*n for _ in range(n)]
    for i in range(n):A[i][i]=0
    for u,v,w in edges:adj[u].append((v,w));A[u][v]=w
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if A[i][k] is None or A[k][j] is None:continue
                cand=A[i][k]+A[k][j]
                if A[i][j] is None or cand<A[i][j]:A[i][j]=cand
    return adj,A

def check(adj,A,s,t,h):
    assert h[t]==0 and all(x>=0 for x in h)
    assert all(A[v][t] is None or h[v]<=A[v][t] for v in range(len(adj)))
    dist,route=astar(adj,s,t,h)
    assert dist==A[s][t]
    if dist is None:assert route==[]
    else:
        assert route[0]==s and route[-1]==t
        assert len(set(route))==len(route)
        cost=0
        for u,v in zip(route,route[1:]):
            w,=tuple(w for j,w in adj[u] if j==v);cost+=w
        assert cost==dist
    return any(h[u]>w+h[v] for u,row in enumerate(adj) for v,w in row)

count=inc=0
for n in range(1,4):
    arcs=[(u,v) for u in range(n) for v in range(n) if u!=v]
    for weights in product((None,0,1),repeat=len(arcs)):
        adj,A=graph(n,[(u,v,w) for (u,v),w in zip(arcs,weights) if w is not None])
        for t in range(n):
            ranges=[range(A[v][t]+1) if A[v][t] is not None else range(3) for v in range(n)]
            for h in product(*ranges):
                for s in range(n):
                    inc+=check(adj,A,s,t,h);count+=1
print(count,"exhaustive small graph/heuristic/source/target cases;",inc,"inconsistent cases PASS")

rng=Random(26082026)
count=inc=0
for _ in range(1000):
    n=rng.randrange(1,10)
    es=[(u,v,rng.randrange(12)) for u in range(n) for v in range(n) if u!=v and rng.random()<.35]
    adj,A=graph(n,es)
    for t in range(n):
        h=[rng.randrange(A[v][t]+1) if A[v][t] is not None else rng.randrange(20) for v in range(n)]
        for s in range(n):
            inc+=check(adj,A,s,t,h);count+=1
print(count,"random graph/heuristic/source/target cases;",inc,"inconsistent cases PASS")

es=[(0,1,4),(0,2,2),(2,1,1),(1,3,10),(2,3,30)]
adj,A=graph(4,es)
assert check(adj,A,0,3,[0,0,10,0])
assert astar(adj,0,3,[0,0,10,0])==(13,[0,2,1,3])
print("explicit inconsistent heuristic reopening and optimal reconstructed route PASS")
