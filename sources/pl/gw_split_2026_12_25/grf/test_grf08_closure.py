"""Preservation of GW-05 Hamilton material and exhaustive closure tests."""
from pathlib import Path
import collections as C
import itertools as I
from functools import lru_cache
import re
p=Path('sources/pl/gw_split_2026_12_25')
s=(p/'migration_parts/GW-05-GRF-08-hamilton.tex').read_text()
n=(p/'grf/08-hamiltonowskosc.tex').read_text()
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))<=C.Counter(find(n)),env
    print(env,len(find(s)),len(find(n)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert set(labels(s))<=set(labels(n))
assert len(labels(n))==len(set(labels(n)))
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
cases=0;single=0
for k in range(3,6):
    ps=list(I.combinations(range(k),2));index={p:i for i,p in enumerate(ps)}
    def edge(u,v):
        return 1<<index[tuple(sorted((u,v)))]
    cycles=[sum(edge(a,b) for a,b in zip((0,)+tail,tail+(0,))) for tail in I.permutations(range(1,k))]
    def ham(mask):return any(mask&c==c for c in cycles)
    @lru_cache(None)
    def terminal(mask):
        ds=[0]*k
        for i,(u,v) in enumerate(ps):
            if mask>>i&1:ds[u]+=1;ds[v]+=1
        moves=[mask|(1<<i) for i,(u,v) in enumerate(ps) if not mask>>i&1 and ds[u]+ds[v]>=k]
        if not moves:return mask
        endpoints={terminal(m) for m in moves}
        assert len(endpoints)==1,(k,mask,endpoints)
        assert all(ham(mask)==ham(m) for m in moves),(k,mask)
        return next(iter(endpoints))
    for mask in range(1<<len(ps)):
        t=terminal(mask)
        assert mask&t==mask and ham(mask)==ham(t)
        cases+=1
    print('order independence checked for',k,'vertices',1<<len(ps),'graphs')
print(cases,'graphs PASS;',len(ls),'staged labels')
