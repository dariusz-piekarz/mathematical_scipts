"""Finite exact regressions; full convergence arguments are in the chapter."""
from fractions import Fraction as Q
from math import comb,factorial
from itertools import product
import random
rng=random.Random(29)
checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
def add(a,b):
    c=a.copy()
    for q,z in b.items():
        c[q]=c.get(q,0)+z
    return {q:z for q,z in c.items() if z}
def scale(a,c):
    return {q:z*c for q,z in a.items() if z*c}
def mul(a,b,cut=None):
    c={}
    for q,z in a.items():
        for r,w in b.items():
            if cut is None or q+r<=cut:
                c[q+r]=c.get(q+r,0)+z*w
    return {q:z for q,z in c.items() if z}
one={Q(0):Q(1)}
def trunc(a,s):
    return {q:z for q,z in a.items() if q<=s}
def powers(a,N,cut):
    b=[one]
    for _ in range(N):
        b.append(mul(b[-1],a,cut))
    return b
def v(a):
    return min(a,default=float("inf"))
def sample(lo=-6,hi=10):
    a={}
    for _ in range(4):
        q=Q(rng.randrange(lo,hi),rng.randrange(1,5))
        z=Q(rng.randrange(-4,5),rng.randrange(1,5))
        if z:a[q]=z
    return a
def polysum(b,x,s,m):
    xp=powers(x,len(b)-1,s-m)
    out={}
    for a,P in zip(b,xp):
        out=add(out,mul(a,P,s))
    return out
def shift(b,x,s,m):
    xp=powers(x,len(b)-1,s-m)
    out=[]
    for j in range(len(b)):
        rr={}
        for n in range(j,len(b)):
            rr=add(rr,scale(mul(b[n],xp[n-j],s),comb(n,j)))
        out.append(rr)
    return out
# Multinomial fixed-index majorant identity.
for n in range(21):
    for i in range(n+1):
        for l in range(n-i+1):
            a,b=Q(2,3),Q(3,5)
            lhs=sum(comb(n,j)*comb(n-j,i)*comb(j,l)*a**(n-j-i)*b**(j-l) for j in range(l,n-i+1))
            rhs=comb(n,i)*comb(n-i,l)*(a+b)**(n-i-l)
            check(lhs==rhs)
            for j in range(0,n-i+1):
                check(comb(n,j)*comb(n-j,i)==comb(j+i,j)*comb(n,j+i))
# Finite coefficient reexpansion, direct versus two-stage c and u,
# strong valuation remainder with any finite Taylor polynomial.
for _ in range(180):
    b=[sample() for n in range(7)]
    m=min(v(B) for B in b)
    if m==float("inf"):continue
    s=max(Q(2),m)
    c=Q(rng.randrange(-3,4),rng.randrange(1,5))
    d=Q(rng.randrange(-3,4),rng.randrange(1,5))
    u,h=sample(1,7),sample(1,7)
    if not u:u={Q(1):1}
    if not h:h={Q(1,2):1}
    z,w=add(scale(one,c),u),add(scale(one,d),h)
    direct=shift(b,z,s,m)
    stage=shift(shift(b,scale(one,c),s,m),u,s,m)
    check(direct==stage)
    check(polysum(b,add(z,w),s,m)==polysum(direct,w,s,m))
    # Recenter by infinitesimal and back at the same cutoff.
    check(shift(shift(b,u,s,m),scale(u,-1),s,m)==[ {q:x for q,x in B.items() if q<=s} for B in b ])
    # The polynomial divided-difference remainder has valuation
    # at least m+min(v(u),v(h)), after clearing the denominator.
    if u!=h:
        hu=add(u,scale(h,-1))
        err=add(add(polysum(direct,u,s,m),scale(polysum(direct,h,s,m),-1)),scale(mul(direct[1],hu,s),-1))
        check(v(err)>=m+v(hu)+min(v(u),v(h)))
    # Derivative coefficient exact equal to factorial times recentered coeff.
    for j in range(1,len(b)):
        derivative=[scale(b[n],factorial(n)//factorial(n-j)) for n in range(j,len(b))]
        check(polysum(derivative,z,s,m)==scale(direct[j],factorial(j)))
    # Taylor remainder for infinitesimal h, tested after exact cutoff.
    value=polysum(b,add(z,h),s,m)
    for N in range(len(b)):
        pref=polysum(direct[:N+1],h,s,m)
        diff=add(value,scale(pref,-1))
        check(v(diff)>=m+(N+1)*v(h))
# Exact signed geometric shift coefficients at c=1/2, by comparison
# with the local rational expansion, multiplying finite formal series.
for sign in (-1,1):
    c=Q(1,2)
    a=1-sign*c
    coefficients={Q(j):Q(sign**j)/a**(j+1) for j in range(30)}
    inv={Q(0):a,Q(1):-sign}
    check(mul(coefficients,inv,Q(29))==one)
    for j in range(29):
        check(abs(coefficients[Q(j+1)]/coefficients[Q(j)])==1/a)
    check(a== (Q(3,2) if sign==-1 else Q(1,2)))
# Scaled rational example at z*=1/2+t: exact truncations of
# 1/(1/2-t) and its powers, preserving all coefficients through cutoff.
cut=Q(12)
unit={Q(0):Q(1,2),Q(1):-1}
inv={Q(j):2**(j+1) for j in range(13)}
check(mul(unit,inv,cut)==one)
ip=powers(inv,10,cut)
for j in range(10):
    derivative=mul(scale(ip[j+1],factorial(j)),{Q(-2*j):1})
    check(v(derivative)==-2*j)
    check(derivative[Q(-2*j)]==factorial(j)*2**(j+1))
print(f"{checks} exact checks PASS")
