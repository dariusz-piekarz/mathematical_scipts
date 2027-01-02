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
# A nonsaturated relation lattice: radii formal p^(1/q), p^(1/s).
for q in range(2,10):
    for s in range(2,10):
        for i,j in product(range(-7,8),repeat=2):
            weight=Fraction(i,q)+Fraction(j,s)
            eq(weight.denominator==1,(i*s+j*q)%(q*s)==0)
            for a,b in ((1,0),(0,1),(-1,1)):
                other=Fraction(i+a,q)+Fraction(j+b,s)
                eq((other-weight).denominator==1,(a*s+b*q)%(q*s)==0)
# Vertex norm formula and exposing monomials, in additive log exponents.
for dim in range(1,5):
    for _ in range(250):
        lower=[r.randrange(-10,1) for i in range(dim)]
        upper=[x+r.randrange(0,8) for x in lower]
        vertices=list(set(product(*zip(lower,upper))))
        terms=[(r.randrange(-10,11),tuple(r.randrange(-6,7) for _ in range(dim))) for _ in range(9)]
        maximum=max(c+sum(max(a*l,a*u) for a,l,u in zip(z,lower,upper)) for c,z in terms)
        eq(max(max(c+sum(a*b for a,b in zip(z,v)) for c,z in terms) for v in vertices),maximum)
        for v in vertices:
            eps=[0 if l==u else (1 if b==u else -1) for b,l,u in zip(v,lower,upper)]
            target=sum(a*b for a,b in zip(eps,v))
            eq(sum(sum(a*b for a,b in zip(eps,w))==target for w in vertices),1)
print(f'{checks} exact assertions PASS')
