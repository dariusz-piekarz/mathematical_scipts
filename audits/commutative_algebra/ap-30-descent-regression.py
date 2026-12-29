"""Finite exact checks of the Amitsur contraction and two-copy descent."""
from itertools import product
from fractions import Fraction
from collections import defaultdict
checks=0
def check(t):
    global checks
    assert t
    checks+=1

# B=F_p^r with idempotent coordinate basis e_i, multiplication
# e_i*e_j=delta_{ij}e_i and 1=sum e_i.  Cochain degree n has
# a tuple of n+1 idempotent indices; for D an extra index on the left.
def add(*vecs,p):
    c=defaultdict(int)
    for v in vecs:
        for x,a in v.items(): c[x]=(c[x]+a)%p
    return {x:a for x,a in c.items() if a}
def linear(v,f,p):
    return add(*({u:(a*b)%p for u,b in f(x).items()} for x,a in v.items()),p=p)
def differential(x,r,p,extra):
    out=[]
    for i in range(extra,len(x)+1):
        for j in range(r):
            out.append({x[:i]+(j,)+x[i:]:((-1)**(i-extra))%p})
    return add(*out,p=p)
def contraction(x):
    return {x[:1]+x[2:]:1} if x[0]==x[1] else {}
for p in (2,3,5,7,11):
    for r in (1,2,3,4):
        for n in range(-1,4):
            for x in product(range(r),repeat=n+1):
                d=differential(x,r,p,0)
                check(linear(d,lambda t:differential(t,r,p,0),p)=={})
            for x in product(range(r),repeat=n+2):
                d=differential(x,r,p,1)
                hd=linear(d,contraction,p)
                dh=linear(contraction(x),lambda t:differential(t,r,p,1),p) if n>=0 else {}
                check(add(hd,dh,p=p)=={x:1})
# Explicit fractions in localization gluing.
for n in range(7):
    for a in range(-150,151):
        x=Fraction(a,2**n)
        y=3*x/2
        # y denominator is a power of 2; it lies in Z[1/3] iff denominator 1.
        check((y.denominator==1)==(a%(2**(n+1))==0))
        if y.denominator==1: check(x/2==y/3 and (x/2).denominator==1)
# For two copies over finite fields check cocycle and invariant pairs.
for p in (2,3,5,7,11,13,17,19):
    for u in range(1,p):
        inv=pow(u,-1,p)
        U=((1,u),(inv,1))
        for i,j,k in product(range(2),repeat=3):
            check(U[i][j]*U[j][k]%p==U[i][k])
        sol={(a,b) for a,b in product(range(p),repeat=2) if a==u*b%p and b==inv*a%p}
        check(sol=={(u*t%p,t) for t in range(p)})
print(f"{checks} exact finite checks PASS")
