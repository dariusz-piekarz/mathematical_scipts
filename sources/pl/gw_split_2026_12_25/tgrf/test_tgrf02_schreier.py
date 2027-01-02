"""Finite permutation actions independently verify right-coset cover convention."""
from itertools import permutations,product
from random import Random

def mul(a,b):return tuple(b[x] for x in a)  # act right by a, then b
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def trial(gens):
    n=len(gens[0]);one=tuple(range(n));G={one};q=[one]
    for g in q:
        for s in gens:
            h=mul(g,s)
            if h not in G:G.add(h);q.append(h)
    H={g for g in G if g[0]==0}
    cosets={frozenset(mul(h,g) for h in H) for g in G}
    assert len(cosets)*len(H)==len(G)
    endpoints={next(iter(c))[0]:c for c in cosets}
    assert len(endpoints)==len(cosets)==len({g[0] for g in G})
    for c in cosets:
        v=next(iter(c))[0]
        assert all(g[0]==v for g in c)
        for s in gens:
            d=frozenset(mul(g,s) for g in c)
            assert d==endpoints[s[v]]
            assert frozenset(mul(g,inv(s)) for g in d)==c
    for g in G:
        for gp in G:
            assert (g[0]==gp[0])==(mul(g,inv(gp)) in H)
    for s in gens:
        assert set(s[v] for v in endpoints)==set(endpoints)
    return len(cosets)

count=0
for n in range(1,5):
    perms=list(permutations(range(n)))
    for a,b in product(perms,repeat=2):
        trial([a,b]);count+=1
print(count,"exhaustive finite two-generator permutation actions PASS")
r=Random(260201)
for _ in range(100):
    n=5;gens=[]
    for i in range(3):
        p=list(range(n));r.shuffle(p);gens.append(tuple(p))
    trial(gens)
print("100 random 3-generator actions: coset/orbit, incidence, and stabilizer equivalence PASS")
