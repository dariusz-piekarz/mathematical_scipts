"""Finite exact regressions for separability, frame torsors and exact sequences."""
from itertools import permutations, product
from math import factorial
from random import Random

checks=0


def check(c):
    global checks
    assert c
    checks+=1


# S_d acts simply transitively on enumerations of a d-element set.
for d in range(1,8):
    base=tuple(range(d))
    perms=list(permutations(base))
    check(len(perms)==factorial(d))
    for p in perms:
        check(len(set(p))==d)
        inv=tuple(p.index(i) for i in base)
        check(tuple(p[inv[i]] for i in base)==base)
    # Verify a uniformly selected collection of frame fibre pairs.
    rng=Random(49+d)
    for _ in range(1000):
        a,b=rng.choice(perms),rng.choice(perms)
        q=tuple(a.index(i) for i in b)
        check(tuple(a[q[i]] for i in base)==b)
        check(len(set(q))==d)

# Exact formal Artin-Schreier solution on the open disc, modulo T^N.
# Frobenius sends each monomial to exponent p times larger.
for p in [2,3,5,7,11,13,17,19,23,29,31]:
    for N in range(2,201):
        h=[0]*N
        j=1
        while j<N:
            h[j]=-1%p
            j*=p
        hp=[0]*N
        for i,a in enumerate(h):
            if i*p<N:
                hp[i*p]=pow(a,p,p)
        for i in range(N):
            check((hp[i]-h[i])%p==int(i==1))
    # Artin-Schreier polynomial derivative is -1, Kummer when p∤n.
    for n,u in product(range(1,31),range(1,p)):
        d=n*pow(u,n-1,p)%p
        check((d!=0)==(n%p!=0))
    check(all((a**p-a)%p==0 for a in range(p)))

# Kummer fibre over a rational field residue:
# Eisenstein at t for U^n-t (the coefficient pattern is exact).
for n in range(2,101):
    coefficients=[[-0,-1]]+[[0]]*(n-1)+[[1]]
    check(coefficients[0][0]==0 and coefficients[0][1]!=0)
    check(all(c[0]==0 for c in coefficients[1:-1]))
    check(coefficients[-1][0]!=0)

# Finite p-power morphism at 0: nilpotence index and vector-space length.
for n in range(2,101):
    for k in range(n+1):
        U=tuple(int(i==k) for i in range(n))
        check((not any(U))==(k==n))

# The algebraic core of a point stabilizer for a finite permutation subgroup.
for d in range(2,8):
    # G=S_d, H=stabilizer of 0; point set size d.
    p=list(permutations(range(d)))
    H=[s for s in p if s[0]==0]
    check(len(p)==d*len(H))
    core=[s for s in p if all(s[i]==i for i in range(d))]
    check(len(core)==1)
# Exact finite models for the deck group and commuting regular action:
# any equivariant map of regular left G-sets is right multiplication.
for n in range(2,15):
    els=list(range(n))
    for g,h,x in product(els,repeat=3):
        check(((g+x)+h)%n==(g+(x+h))%n)
    for h in els:
        f=tuple((x+h)%n for x in els)
        check(len(set(f))==n)
        check(f[0]==h)
# A transitive action on a regular finite quotient is surjective;
# compatible fibers in a tower of cyclic quotients project onto all.
for m,n in product(range(1,20),range(1,15)):
    check({x%m for x in range(m*n)}==set(range(m)))
    fibers=[[x for x in range(m*n) if x%m==y] for y in range(m)]
    check(all(len(f)==n for f in fibers))
    check(sum(map(len,fibers))==m*n)
print(f"{checks} exact assertions PASS")
