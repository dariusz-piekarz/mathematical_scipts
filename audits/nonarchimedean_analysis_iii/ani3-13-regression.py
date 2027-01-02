"""Finite models of weak evaluations and dual ball constraints, not compactness proofs."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(cond):
    global count
    assert cond
    count+=1

def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)

vals=(Q(0),Q(1),Q(-1),Q(3),Q(1,3))
def ev(a,x):return sum(u*v for u,v in zip(a,x))
def nrm(x):return max(map(a3,x))
xs=list(product(vals,repeat=2))
# Weakly continuous finite-coordinate linear combination and its domination.
for a,b in product(vals, repeat=2):
    C=max(a3(a),a3(b))
    for x in xs:
        f=ev((1,1),x);g=ev((1,-1),x)
        h=ev((a+b,a-b),x)
        check(h==a*f+b*g)
        check(a3(h)<=C*max(a3(f),a3(g)))
# Finite linear constraints for evaluation embedding of dual ball.
fs=[f for f in xs if nrm(f)<=1]
for f in fs:
    for x,y in product(xs,repeat=2):
        check(a3(ev(f,x))<=nrm(x))
        check(ev(f,tuple(u+v for u,v in zip(x,y)))==ev(f,x)+ev(f,y))
    for a,x in product(vals,xs):
        check(ev(f,tuple(a*u for u in x))==a*ev(f,x))
# Difference of two norm-bounded functions remains bounded by the same radius.
for f,g,x in product(fs,fs,xs):
    check(a3(ev(f,x)-ev(g,x))<=nrm(x))
# Exact norm of coordinate evaluation maps over finite models.
for n,m in product(range(8),repeat=2):
    fn=tuple(int(i==n) for i in range(8))
    fm=tuple(int(i==m) for i in range(8))
    check(nrm(fn)==1)
    check(nrm(tuple(a-b for a,b in zip(fn,fm)))==(0 if n==m else 1))
    x=tuple(Q(3)**i for i in range(8))
    check(a3(ev(fn,x))==Q(1,3)**n)
# Finite model of Laurent leading residue separation: distinct residues in
# an unbounded-size finite initial subset, distance one.
def tnorm(poly):
    return next((Q(1,3)**j for j,c in enumerate(poly) if c),Q(0))
for a,b,u,v in product(range(10),repeat=4):
    p=(a,u,1); q=(b,v,0)
    distance=tnorm(tuple(x-y for x,y in zip(p,q)))
    if a!=b:check(distance==1)
    else:check(distance<=Q(1,3))
# Finite norm-bounded evaluation reconstruction: finite spanning tests suffice.
for f,g,x in product(fs,fs,xs):
    df=tuple(a-b for a,b in zip(f,g))
    check(a3(ev(df,x))<=max(a3(x[j])*a3(df[j]) for j in range(2)))
    if all(ev(df,e)==0 for e in ((1,0),(0,1))):check(f==g)
print(f"ANI3-13: {count} exact assertions PASS")
