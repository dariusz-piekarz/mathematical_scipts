"""Execute the candidate listing, verify independently partition, rank proof invariants."""
from pathlib import Path
from random import Random
import re
r=Path(__file__).parent
s=(r/"09-minimalne-drzewa-rozpinajace-i-dsu.tex").read_text()
code,=re.findall(r"\\begin\{lstlisting\}\[style=python\]\n(.*?)\\end\{lstlisting\}",s,re.S)
ns={};exec(compile(code,"<AGRF-09 listing>","exec"),ns);DSU=ns["DSU"]
rng=Random(26092026)
count=0
for n in [1,2,3,4,8,16,31,64,127]:
    for j in range(10):
        d=DSU(n);model=[{i} for i in range(n)];frozen={}
        for i in range(100):
            u,v=rng.randrange(n),rng.randrange(n)
            if rng.random()<.7:
                a,b=d.find(u),d.find(v)
                su,sv=len(model[u]),len(model[v])
                new=d.union(u,v)
                assert new==(model[u] is not model[v])
                if new:
                    child=b if d.parent[b]==a else a
                    frozen[child]=(su if child==a else sv).bit_length()-1
                    joined=model[u]|model[v]
                    for w in joined:model[w]=joined
            else:
                root=d.find(u);assert root in model[u]
            roots=[];rank=[]
            for v in range(n):
                seen=set();w=v
                while d.parent[w]!=w:
                    assert w not in seen;seen.add(w);w=d.parent[w]
                roots.append(w)
                assert w in model[v]
                if w==v:
                    assert d.size[v]==len(model[v])
                    rank.append(d.size[v].bit_length()-1)
                else:rank.append(frozen[v])
            for v in range(n):
                if v!=d.parent[v]:assert rank[v]<rank[d.parent[v]]
                assert all((roots[w]==roots[v])==(w in model[v]) for w in range(n))
            for k in set(rank):assert rank.count(k)*2**k<=n
            count+=1
print(count,"mixed partition and independent rank/count invariants PASS")
assert DSU(0).parent==[]
print("empty initialization PASS")
