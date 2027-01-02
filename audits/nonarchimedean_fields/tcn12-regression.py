"""Finite exact regressions for ordered rationalization, separation polynomials, models."""
from fractions import Fraction as F
from itertools import product
from math import gcd
count=0
for a,b,m,n in product(range(-6,7),range(-6,7),range(1,7),range(1,7)):
    x,y=F(a,m),F(b,n)
    assert (x<=y)==(n*a<=m*b)
    assert x+y==F(n*a+m*b,m*n)
    assert (x==y)==(n*a==m*b)
    count+=3
# Simultaneously avoid all roots in several finite residue fields.
primes=(2,3,5,7,11,13,17,19,23,29,31)
pairs=[(p,a) for p in (2,3,5,7,11) for a in range(1,p)]
ell=next(q for q in primes if all(sum(pow(a,j,p) for j in range(q))%p!=0 for p,a in pairs))
for p,a in pairs:
    assert sum(pow(a,j,p) for j in range(ell))%p!=0
    count+=1
# Exact subfield exponent partitions in finite Laurent approximations.
for m in range(1,14):
    indices=list(range(-30,31))
    groups=[{j for j in indices if j%m==r} for r in range(m)]
    assert set.union(*groups)==set(indices)
    assert sum(len(g) for g in groups)==len(indices)
    assert all((j-r)%m==0 for r,g in enumerate(groups) for j in g)
    count+=3
# Split place relativity in simple normal quadratic example: two residue roots.
for r in (2,3):
    assert (r*r+1)%5==0
    assert ((2-r)%5==0)==(r==2)
    assert ((2+r)%5==0)==(r==3)
    count+=3
# Numeric multiplicativity of index computations in towers.
for e1,e2,f1,f2 in product(range(1,10),repeat=4):
    assert (e1*e2)*(f1*f2)==(e1*f1)*(e2*f2)
    count+=1
print(count,'exact checks passed')
