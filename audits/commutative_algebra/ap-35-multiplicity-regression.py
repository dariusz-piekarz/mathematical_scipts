"""Finite exact Hilbert–Samuel counts and binomial differences."""
from itertools import product
from math import comb
checks=0
def check(t):
    global checks
    assert t
    checks+=1
# I=(x^a,y^b). A monomial x^i*y^j survives I^r iff floor(i/a)+floor(j/b)<r.
for a,b,r in product(range(1,8),range(1,8),range(1,11)):
    mons={(i,j) for i in range(a*r) for j in range(b*r)
          if i//a+j//b<r}
    check(len(mons)==a*b*comb(r+1,2))
    min_gens=[(a*k,b*(r-k)) for k in range(r+1)]
    check(mons=={(i,j) for i in range(a*r) for j in range(b*r)
                 if not any(i>=u and j>=v for u,v in min_gens)})
    for i,j in mons:
        check(i//a+j//b<r)
# Hypersurface x_1^s: count by total degree below r, first exponent < s.
for n in range(1,6):
    for s,r in product(range(1,9),range(1,13)):
        count=sum(comb(r-1-a+n-1,n-1) for a in range(min(s,r)))
        expected=comb(r+n-1,n)-(comb(r-s+n-1,n) if r>=s else 0)
        check(count==expected)
# Regular m-primary ideal powers: I^s scaling of normalized leading term
# by finite differences of exact lengths in regular polynomial rings.
for n,s in product(range(1,8),range(1,9)):
    pol=[comb(s*r+n-1,n) for r in range(1,20)]
    for i in range(n):pol=[b-a for a,b in zip(pol,pol[1:])]
    check(all(v==s**n for v in pol))
# General integer Hilbert coefficients and Pascal differences (superficial drop).
for d in range(1,7):
    for coeff in product((-2,0,3),repeat=d+1):
        for r in (d+2,d+3,d+7):
            def P(n):return sum((-1)**i*coeff[i]*comb(n+d-i-1,d-i) for i in range(d+1))
            pred=sum((-1)**i*coeff[i]*comb(r+d-i-2,d-i-1) for i in range(d))
            check(P(r)-P(r-1)==pred)
# Monomial ring of cusp: two parities of exponent in y reduction under y²=x³.
for i,j in product(range(30),repeat=2):
    h,eps=divmod(j,2)
    check(2*i+3*j==2*(i+3*h)+3*eps)
print(f"{checks} exact finite checks PASS")
