"""Finite exact regressions for rational domain thresholds, graded weights
and the monomial independence calculation; not a proof of density or
Abhyankar inequality."""
from fractions import Fraction
from itertools import product
from random import Random
r=Random(25)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Exponents in |pi|^Q reverse the ordering of absolute values.
for _ in range(12000):
    low=Fraction(r.randrange(-300,301),r.randrange(1,81))
    high=low+Fraction(r.randrange(1,100),r.randrange(1,301))
    q=(low+high)/2
    eq(low<q<high,True)
    eq(Fraction(q.numerator,q.denominator),q)
    # exact conditions on exponents for f^n/pi^m and pi^m/g^n
    eq(q.denominator*low<q.numerator<q.denominator*high,True)
    eq(q.denominator*high-q.numerator>0,True)
    eq(q.numerator-q.denominator*low>0,True)
# Model independent valuation classes by integer coefficient vectors.
# No two distinct monomials can have identical grade modulo base.
for d in range(1,5):
    xs=list(product(range(-3,4),repeat=d))
    grades={x:(r.randrange(-100,101),)+x for x in xs}
    eq(len(set(g[1:] for g in grades.values())),len(xs))
    for _ in range(4000):
        x,y=r.choice(xs),r.choice(xs)
        eq(grades[x][1:]==grades[y][1:],x==y)
        z=tuple(a+b for a,b in zip(x,y))
        eq(tuple(a+b for a,b in zip(grades[x][1:],grades[y][1:])),z)
# Leading residue of coefficients at maximum mod powers of p:
# after rescaling at least one coefficient has nonzero reduction.
for p in (2,3,5,7,11,13,17):
    for _ in range(1500):
        coeff=[r.randrange(1,p)*p**r.randrange(7) for _ in range(10)]
        def v(c):
            n=0
            while c%p==0:c//=p;n+=1
            return n
        k=min(map(v,coeff))
        res=[(c//p**k)%p for c in coeff]
        eq(any(res),True)
        eq(sum(a!=0 for a in res),sum(v(c)==k for c in coeff))
print(f'{checks} exact assertions PASS')
