"""Execute the candidate's exact Dijkstra listing, use independent Floyd oracle."""
from itertools import product
from pathlib import Path
from random import Random
import re
r=Path(__file__).parent
s=(r/"07-najkrotsze-drogi-wazone.tex").read_text()
code,=re.findall(r"\\begin\{lstlisting\}\[style=python\]\n(.*?)\\end\{lstlisting\}",s,re.S)
ns={};exec(compile(code,"<AGRF-07 listing>","exec"),ns);dijkstra=ns["dijkstra"]

def check(n,edges):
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
    for src in range(n):
        dist,parent=dijkstra(adj,src)
        assert dist==A[src]
        assert parent[src] is None
        for t in range(n):
            if dist[t] is None:
                assert parent[t] is None;continue
            u=t;seen=set();total=0
            while u!=src:
                assert u not in seen;seen.add(u)
                p=parent[u];assert p is not None
                w,=tuple(w for v,w in adj[p] if v==u)
                total+=w;u=p
            assert total==dist[t]

count=0
for n in range(1,4):
    arcs=[(u,v) for u in range(n) for v in range(n) if u!=v]
    for weights in product((None,0,1),repeat=len(arcs)):
        check(n,[(u,v,w) for (u,v),w in zip(arcs,weights) if w is not None])
        count+=1
print(count,"exhaustive weighted digraphs through 3 vertices PASS")
rng=Random(26072026)
for _ in range(1000):
    n=rng.randrange(1,10)
    es=[(u,v,rng.randrange(12)) for u in range(n) for v in range(n) if u!=v and rng.random()<.35]
    check(n,es)
print("1000 random weighted digraphs, every source and parent path PASS")
