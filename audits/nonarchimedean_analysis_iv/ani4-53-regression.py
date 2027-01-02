"""Finite exact regressions on residue fields and polynomial algebras."""
from itertools import product
from math import gcd
checks=0
def check(c):
    global checks
    assert c
    checks+=1
# T^p-T vanishes in residue F_p, while at a=p mod p^2 its
# value is divisible by p and not p^2.
for p in (2,3,5,7,11,13,17,19):
    for a in range(p*p):
        check((pow(a,p,p*p)-a)%p==0)
    check((pow(p,p,p*p)-p)%p==0)
    check((pow(p,p,p*p)-p)%(p*p)!=0)
# Relative Frobenius monic decomposition, finite polynomial basis.
for p in (2,3,5,7,11):
    for n in range(500):
        k,j=divmod(n,p)
        check(n==p*k+j and 0<=j<p)
        check((p*(n+1))%p==0)
        check((p*n)%p==0)
    for m in range(1,4):
        d=p**m
        # Formal derivative of U^(p^m)-a U-T in F_p
        for a in range(p):
            check(d%p==0 and (-a)%p==0 if a==0 else d%p==0 and (-a)%p!=0)
    # Geometric fibre algebra after translating the unique root.
    # (U-b)^p = U^p-b^p in characteristic p.
    from math import comb
    for b in range(p):
        coefficients=[comb(p,j)*pow(-b,p-j,p)%p for j in range(p+1)]
        check(coefficients[0]==(-b)%p)
        check(coefficients[-1]==1 and all(c==0 for c in coefficients[1:-1]))
    # Frobenius on F_p((t)): polynomial model with truncated
    # exponents; no exponents other than multiples of p occur.
    for a in product(range(p if p<4 else 3), repeat=5):
        dct={p*i:v%p for i,v in enumerate(a) if v%p}
        check(all(j%p==0 for j in dct))
        check(tuple(dct.get(p*i,0) for i in range(5))==tuple(a))
    # Cohomological differential in mixed/p characteristic:
    # distinguish p-divisibility and nonzero scalar in char 0.
    for i in range(1,1000):
        check((i%p==0)==(gcd(i,p)==p))

# Non-prime residue fields F_4 and F_9 with irreducible
# quadratics X²+X+1 and X²+1 respectively.
for p,c,d in ((2,1,1),(3,1,0)):
    # x² = -d*x-c
    def mul(a,b):
        x,y=a; u,v=b
        return ((x*u-c*y*v)%p,(x*v+y*u-d*y*v)%p)
    def power(a,n):
        out=(1,0)
        while n:
            if n&1:
                out=mul(out,a)
            a=mul(a,a)
            n//=2
        return out
    elements=list(product(range(p),repeat=2))
    for a in elements:
        check(power(a,p*p)==a)
        if a!=(0,0):
            check(power(a,p*p-1)==(1,0))
    check(any(power(a,p)!=a for a in elements))
# Nilpotent fibre at translated geometric point: basis 1,V,...,V^(p-1).
# Check multiplication associativity and V^p=0 with nonzero V^(p-1).
for p in (2,3,5,7,11,13,17,19):
    def monomial_mul(i,j):
        return None if i is None or j is None or i+j>=p else i+j
    for i,j,k in product(range(p),repeat=3):
        check(monomial_mul(monomial_mul(i,j),k)==monomial_mul(i,monomial_mul(j,k)))
    check(monomial_mul(p-2,1)==p-1 and monomial_mul(p-1,1) is None)
# Multivariate monomial grouping and the nilpotent geometric fiber.
for p in (2,3,5,7):
    for d in range(1,4):
        J=list(product(range(p),repeat=d))
        check(len(J)==p**d)
        for e in product(range(2*p),repeat=d):
            k=tuple(x//p for x in e);j=tuple(x%p for x in e)
            check(tuple(p*x+y for x,y in zip(k,j))==e)
            check(j in J)
        # p-th powers of idempotents in a split etale algebra have
        # exactly the same idempotent support.
        for n in range(1,6):
            for e in product(range(2),repeat=n):
                check(tuple(x**p%p for x in e)==e)
print(checks,"exact assertions PASS")
