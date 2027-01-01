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
print(f'{checks} exact assertions PASS')
