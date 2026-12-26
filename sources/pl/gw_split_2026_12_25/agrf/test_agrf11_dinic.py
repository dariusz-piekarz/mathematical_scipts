"""Execute candidate listing and verify against exhaustive cuts."""
from pathlib import Path
from itertools import product
from random import Random
from fractions import Fraction
import re
r=Path(__file__).parent
s=(r/"11-maksymalny-przeplyw-i-cyrkulacje.tex").read_text()
code,=re.findall(r"\\begin\{lstlisting\}\[style=python\]\n(.*?)\\end\{lstlisting\}",s,re.S)
ns={};exec(compile(code,"<AGRF-11 listing>","exec"),ns);dinic=ns["dinic"]

def check(n,arcs,s,t):
    v,flows,S=dinic(n,arcs,s,t)
    assert len(flows)==len(arcs)
    b=[0]*n
    for (u,w,c),f in zip(arcs,flows):
        assert 0<=f<=c;b[u]+=f;b[w]-=f
    assert b[s]==v and b[t]==-v
    assert all(b[i]==0 for i in range(n) if i not in (s,t))
    assert s in S and t not in S
    cut=lambda A:sum(c for u,w,c in arcs if u in A and w not in A)
    assert cut(S)==v
    middle=[i for i in range(n) if i not in (s,t)]
    best=min(cut({s}|{w for i,w in enumerate(middle) if mask>>i&1}) for mask in range(1<<len(middle)))
    assert best==v

count=0
for n in range(2,4):
    es=[(u,v) for u in range(n) for v in range(n) if u!=v]
    for caps in product((0,1,2),repeat=len(es)):
        arcs=[(u,v,c) for (u,v),c in zip(es,caps)]
        for s in range(n):
            for t in range(n):
                if s!=t:check(n,arcs,s,t);count+=1
print(count,"exhaustive cuts, non-negative capacity networks PASS")
rng=Random(26112026)
for _ in range(2000):
    n=rng.randrange(2,9);s,t=rng.sample(range(n),2)
    arcs=[]
    for i in range(rng.randrange(30)):
        u,v=rng.sample(range(n),2)
        c=Fraction(rng.randrange(20),rng.randrange(1,9)) if _%2 else rng.randrange(20)
        arcs.append((u,v,c))
    check(n,arcs,s,t)
print("2000 random multigraphs including opposite arcs and rational capacities PASS")
