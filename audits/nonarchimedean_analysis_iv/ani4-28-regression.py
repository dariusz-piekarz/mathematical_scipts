"""Finite discrete models for quasi-net refinements and gluing."""
from random import Random
r=Random(28)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# On finite discrete spaces every set is open; finite covers are quasi-nets.
# Check cover refinements, pullbacks, and compatibility of sections over overlaps.
for _ in range(12000):
    n=r.randrange(1,18)
    universe=set(range(n))
    A=[{i for i in universe if r.randrange(2)} for j in range(4)]
    B=[{i for i in universe if r.randrange(2)} for j in range(5)]
    A.append(universe-set.union(*A))
    B.append(universe-set.union(*B))
    C={i for i in universe if r.randrange(2)}
    eq(set.union(*A),universe)
    eq(set.union(*B),universe)
    refinement=[a&b for a in A for b in B]
    eq(set.union(*refinement),universe)
    eq(set.union(*(a&C for a in A)),C)
    f={i:r.randrange(17) for i in universe}
    sections=[{i:f[i] for i in a} for a in A]
    ans={}
    for s in sections:
        for i,v in s.items():
            eq(ans.get(i,v),v)
            ans[i]=v
    eq(ans,f)
    # Independence of common refinement.
    ans2={}
    for u in refinement:
        for i in u:
            ans2[i]=f[i]
    eq(ans2,ans)
    # Unit germs in a finite discrete function algebra.
    w=r.choice(list(universe))
    stalk=f[w]
    if stalk: eq((stalk*pow(stalk,-1,17))%17,1)
    else: eq(stalk,0)
# A monomial in all Laurent subalgebras V_i has no negative exponent.
from itertools import product
for n in range(2,7):
    for e in product(range(-1,2),repeat=n):
        allowed=lambda i:all(e[j]>=0 for j in range(n) if j!=i)
        eq(all(allowed(i) for i in range(n)),all(k>=0 for k in e))
# Finite coefficient models of the equalizer for the shell.
for n in range(2,6):
    for _ in range(450):
        coeff={tuple(r.randrange(-2,3) for _ in range(n)):r.randrange(1,17) for j in range(40)}
        supports=[{e for e in coeff if all(e[j]>=0 for j in range(n) if j!=i)} for i in range(n)]
        eq(set.intersection(*supports),{e for e in coeff if min(e)>=0})
print(f'{checks} exact assertions PASS')
