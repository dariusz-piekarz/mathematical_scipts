"""Finite exact regressions for AP-23; not a substitute for its proofs."""
from itertools import product
from math import gcd

checks = 0

def check(ok):
    global checks
    assert ok
    checks += 1

# In Z/p^m, ideals and submodules are p^a R.
# Compare the actual quotient kernel with N/(N intersection I^n M).
for p in (2, 3, 5):
    for m in range(1, 5):
        mod = p**m
        for a,b,n in product(range(m+1),range(m+1),range(1,m+2)):
            d = p**min(a*n,m)
            e = p**b
            N = set(range(0,mod,e))
            In = set(range(0,mod,d))
            kernel = {x % d for x in N}
            dP = gcd(d,e)
            actual = {x for x in range(d) if x % dP == 0}
            check(kernel == actual)
            check(len(kernel)*len(N & In) == len(N))
            check(len(actual)*dP == d)
        # Truncated geometric-series inverse for every u in the maximal ideal.
        for u in range(0,mod,p):
            s = sum(pow(u,k,mod) for k in range(m))
            check((1-u)*s % mod == 1)
        # Every unit has compatible residues of its inverse.
        for a in range(1,mod):
            if a % p:
                inv = pow(a,-1,mod)
                for n in range(1,m+1):
                    q=p**n
                    check(inv%q == pow(a,-1,q))

# Coefficients of products of truncated formal series are compatible.
def trunc_product(a,b,n,p):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1))%p for j in range(n))

for p,n in ((2,4),(3,3),(5,2)):
    coeff=list(product(range(p),repeat=n))
    for a,b in product(coeff,repeat=2):
        prod=trunc_product(a,b,n,p)
        for k in range(1,n+1):
            check(prod[:k] == trunc_product(a[:k],b[:k],k,p))

# Two-factor Artinian ring: powers of a principal ideal stabilize to whole
# factors exactly where their generators are units; completion keeps the others.
for p,q in ((2,3),(3,5)):
    modp,modq=p**2,q**2
    R=list(product(range(modp),range(modq)))
    for a,b in R:
        stable={((a**2*x)%modp,(b**2*y)%modq) for x,y in R}
        expected=set(product(range(modp) if a%p else (0,),
                             range(modq) if b%q else (0,)))
        check(stable==expected)
        check((len(stable)==1)==(a%p==0 and b%q==0))
print(f"AP-23: {checks} exact checks PASS")
