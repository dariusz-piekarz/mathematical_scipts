"""Finite models for verification of topological and branch-set certificates."""
from itertools import combinations
from random import Random
r=Random(260501)

def edge(a,b):return tuple(sorted((a,b)))
def subdiv_verify(G,branch,pattern,paths):
    if len(set(branch))!=len(branch) or set(paths)!=set(pattern):return False
    used=set(branch)
    for (a,b),path in paths.items():
        if len(path)<2 or path[0]!=branch[a] or path[-1]!=branch[b]:return False
        if len(path)!=len(set(path)) or any(edge(u,v) not in G for u,v in zip(path,path[1:])):return False
        if used.intersection(path[1:-1]):return False
        used.update(path[1:-1])
    return True

def model_verify(G,sets,pattern):
    used=set()
    for B in sets:
        if not B or used&B:return False
        used|=B
        q=[next(iter(B))];seen=set(q)
        for u in q:
            for v in B-seen:
                if edge(u,v) in G:seen.add(v);q.append(v)
        if seen!=B:return False
    return all(any(edge(u,v) in G for u in sets[a] for v in sets[b]) for a,b in pattern)

for trial in range(1000):
    n=5 if trial%2 else 6
    es=list(combinations(range(5),2)) if n==5 else [(a,b) for a in range(3) for b in range(3,6)]
    paths={};k=n;G=set()
    for a,b in es:
        q=[a]
        for j in range(r.randrange(4)):q.append(k);k+=1
        q.append(b);paths[a,b]=q
        G.update(edge(u,v) for u,v in zip(q,q[1:]))
    # Add arbitrary extra edges; a subdivision need not be induced.
    X=set(G)
    for i in range(12):
        if k>=2:X.add(edge(*r.sample(range(k),2)))
    assert subdiv_verify(X,list(range(n)),es,paths)
    a,b=r.choice(es);p=paths[a,b];bad=X-{edge(p[0],p[1])}
    assert not subdiv_verify(bad,list(range(n)),es,paths)
    # A branch vertex used as interior of another path invalidates the witness.
    q=dict(paths);q[a,b]=[a,(a+1)%n,b]
    assert not subdiv_verify(X,list(range(n)),es,q)

    # Build disjoint connected branch sets with extra edges.
    sets=[];G=set();k=0
    for _ in range(n):
        B=set(range(k,k+1+r.randrange(4)));k=max(B)+1
        G.update(edge(a,b) for a,b in zip(sorted(B),sorted(B)[1:]));sets.append(B)
    for a,b in es:G.add(edge(r.choice(sorted(sets[a])),r.choice(sorted(sets[b]))))
    assert model_verify(G,sets,es)
    a,b=r.choice(es);bad={e for e in G if not (set(e)&sets[a] and set(e)&sets[b])}
    assert not model_verify(bad,sets,es)
    bad=list(sets);bad[b]=bad[b]|{next(iter(bad[a]))}
    assert not model_verify(G,bad,es)
print("1000 valid subdivisions and minor models, 4000 invalid witness mutations PASS")
