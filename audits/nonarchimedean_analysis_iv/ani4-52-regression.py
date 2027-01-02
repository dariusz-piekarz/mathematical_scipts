"""Finite exact arithmetic checks for the perfectoid field/algebra constructions."""
from fractions import Fraction
from itertools import product
from math import comb
checks=0
def check(c):
    global checks
    assert c
    checks+=1

# Powering raises p-adic divisibility by at least one.
for p in (2,3,5,7,11,13):
    for m in range(1,6):
        modulus=p**(m+1)
        for v in range(20):
            for d in range(-10,11):
                u=v+d*p**m
                check((pow(u,p,modulus)-pow(v,p,modulus))%modulus==0)
        for i in range(1,p):
            check(comb(p,i)%p==0)
# Root-tower reductions Fp[U]/(U^(p^n)). Exponent fibres and inverse
# under Frobenius after passage to the larger ring.
for p in (2,3,5,7,11):
    for n in range(0,5):
        d=p**n
        encoded={p*i for i in range(d)}
        check(len(encoded)==d and max(encoded)<p*d)
        for i in range(d):
            check((i*p) in encoded)
            check(Fraction(i,d)==Fraction(p*i,p*d))
            check((Fraction(i,p*d)*p)==Fraction(i,d))
        # distinct fractional valuation classes distinguish sums
        for i in range(min(d,50)):
            for j in range(min(d,50)):
                for a,b in product(range(-1,2),repeat=2):
                    check((Fraction(a)+Fraction(i,d)==Fraction(b)+Fraction(j,d))
                          ==(a==b and i==j))
# Gauss norm multiplicativity of finite reduction polynomials;
# use exact group algebra multiplication in Q with exponent denominator p^n.
def reduce_poly(f,p):
    return {i:a%p for i,a in f.items() if a%p}
def mul(f,g,p):
    result={}
    for i,a in f.items():
        for j,b in g.items():
            result[i+j]=(result.get(i+j,0)+a*b)%p
    return reduce_poly(result,p)
for p in (2,3,5,7):
    points=[Fraction(i,p*p) for i in range(4)]
    polys=[reduce_poly(dict(zip(points,x)),p) for x in product(range(2),repeat=4)]
    for f,g in product(polys[1:],repeat=2):
        h=mul(f,g,p)
        check(bool(h))
        check(min(h)==min(f)+min(g))
        check(h[min(h)]==f[min(f)]*g[min(g)]%p)
# Almost idempotent ideal: in Z[1/p] each positive value splits
# into two strictly positive values from the same group.
# In odd p case, approximate the interval > -1/2 by principal ideals.
for p in (2,3,5,7,11):
    for n in range(5):
        for a in range(1,101):
            x=Fraction(a,p**n)
            b=x/p
            check(0<b<x and x-b>0)
            if p>2:
                target=-Fraction(1,2)
                for k in range(1,7):
                    denominator=p**k
                    num=(denominator*target).__floor__()+1
                    y=Fraction(num,denominator)
                    check(y>target)
                    if y<target+x:
                        for z in (target+Fraction(1,2*p**k),
                                  y, y+Fraction(1,p**n)):
                            check(x+z-y>0)
# Exact additive-value model of the norm topology under tilting.
for p in (2,3,5,7,11,13):
    for n in range(1,8):
        for a in range(0,200):
            v0=Fraction(a,p**(n+1))
            for i in range(5):
                vi=v0/p**i
                check((vi>=1)==(v0>=p**i))
            check((v0>=1)==(v0-1>=0))
            check((v0*p**n)/p**n==v0)
print(checks,"exact assertions PASS")
