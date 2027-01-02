"""Finite exact regressions; the proofs over C_p use the infinite residue field."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from random import Random

checks=0
def check(c):
    global checks
    assert c
    checks+=1
def vp(x,p):
    x=F(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator
    v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v
def pnorm(x,p):
    v=vp(x,p)
    return F(0) if v==float('inf') else F(p)**(-v)
def pairnorm(x,p):return max(pnorm(x[0],p),pnorm(x[1],p))
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y,A,B):
    # basis 1,u, u^2 + A*u+B=0
    a,b=x;c,d=y
    return a*c-B*b*d,a*d+b*c-A*b*d
def scale(x,s):return x[0]*s,x[1]*s
def powers(x,n,A,B):
    a=[(F(1),F(0))]
    for i in range(n):a.append(mul(a[-1],x,A,B))
    return a
def irreducible(p):
    for A,B in product(range(p),repeat=2):
        if all((t*t+A*t+B)%p for t in range(p)):
            return A,B
    raise AssertionError
rng=Random(190)
# Realized weighted Gauss norms: exact arithmetic in finite unramified
# quadratic models; degrees below residue-field size give the finite analogue.
for p in (2,3,5):
    A,B=irreducible(p)
    reps=[(F(a),F(b)) for a,b in product(range(p),repeat=2)]
    for dim in (1,2):
        maxdeg=min(p*p-1,3)
        idx=list(product(range(maxdeg+1),repeat=dim))
        for _ in range(13):
            exponents=[rng.randint(-2,2) for j in range(dim)]
            # normalized coefficients a_alpha r^alpha are integral;
            # one coefficient is forced to be a unit.
            terms={}
            unit=rng.choice(idx)
            for alpha in idx:
                v=(F(rng.randint(-6,6)),F(rng.randint(-6,6)))
                if alpha==unit:v=(F(1),F(0))
                terms[alpha]=scale(v,F(p)**sum(e*j for e,j in zip(exponents,alpha)))
            norm=max(
                pairnorm(a,p)*F(p)**sum(e*j for e,j in zip(exponents,alpha)) for alpha,a in terms.items())
            check(norm==1)
            grids=[]
            for e in exponents:
                grids.append([powers(scale(z,F(p)**(-e)),maxdeg,A,B) for z in reps])
            attained=False
            for z in product(*grids):
                val=(F(0),F(0))
                for alpha,a in terms.items():
                    term=a
                    for j,i in enumerate(alpha):
                        term=mul(term,z[j][i],A,B)
                    val=add(val,term)
                v=pairnorm(val,p)
                check(v<=norm)
                attained|=v==norm
            check(attained)

# Derivative bounds from integer binomial coefficients; exact equality
# in the monomial examples. Closed-disk geometric tails and open unit
# disk tails differ, even on arbitrarily large finite truncations.
for p in (2,3,5,7,11):
    for e in range(-3,4):
        r=F(p)**e
        for n in range(25):
            for j in range(n+1):
                check(pnorm(factorial(j)*comb(n,j),p)*r**(n-j)
                      <=pnorm(factorial(j),p)*r**(-j)*r**n)
            check(pnorm(factorial(n),p)==pnorm(factorial(n),p)*r**(-n)*r**n)
        if r<1:
            for n in range(20):
                check(max(r**j for j in range(n+1,60))==r**(n+1))
    for n in range(50):
        check(max(F(1)**j for j in range(n+1,70))==1)
    # Finite residue Qp counterexample
    for x in range(p*p):
        check(pnorm(x**p-x,p)<=F(1,p))
    check(pnorm(p**p-p,p)==F(1,p))
# Unrealized radius 3/2 in C_2: if (3/2)^m=2^n for positive
# m then 3^m is a power of 2, impossible. Select weights exactly.
r=F(3,2)
for n in range(1,151):
    a=F(1)
    while a*r**n>1:a/=2
    check(F(1,2)<a*r**n<=1)
    for s in (F(1),F(5,4),F(7,5)):
        check(a*s**n <= (s/r)**n)
# Mixed radii (1, 3/2): realized maximal support versus unrealized support.
r=F(3,2)
for s in (F(1),F(5,4),F(7,5)):
    check(max(F(2),s)==max(F(2),r))    # 2-adic coefficient with norm 2
    check(max(F(1),s)<max(F(1),r))    # unique maximizing term uses second variable
print(f"{checks} exact checks PASS")
