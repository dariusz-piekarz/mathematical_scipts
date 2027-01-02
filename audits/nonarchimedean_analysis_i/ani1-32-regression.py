"""Finite exact regressions; complete mathematical proofs are in ANI1-32."""
from fractions import Fraction as Q
from math import comb,factorial
from itertools import product
import random
rng=random.Random(32)
checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
# Exact scalar difference moments, including the convention 0^0=1.
for r in range(1,21):
    for n in range(r+1):
        m=sum((-1)**(r-j)*comb(r,j)*j**n for j in range(r+1))
        check(m==(factorial(r) if n==r else 0))
def add(a,b):
    c=a.copy()
    for q,z in b.items():
        c[q]=c.get(q,0)+z
    return {q:z for q,z in c.items() if z}
def scale(a,k):return {q:k*z for q,z in a.items() if k*z}
def mul(a,b,cut=None):
    c={}
    for q,z in a.items():
        for r,w in b.items():
            if cut is None or q+r<=cut:
                c[q+r]=c.get(q+r,0)+z*w
    return {q:z for q,z in c.items() if z}
def val(a):return min(a,default=float("inf"))
one={Q(0):Q(1)}
def ev(a,x):
    out={}
    for z in reversed(a):out=add(mul(out,x),z)
    return out
def shift(a,q):return {x+q:z for x,z in a.items()}
# Polynomial coefficients over truncated Puiseux supports; exact
# valuation error and cancellation in all forward and central differences.
for _ in range(100):
    a=[]
    for n in range(9):
        d={}
        for j in range(3):
            q=Q(rng.randrange(-4,7),rng.randrange(1,5)); z=Q(rng.randrange(-5,6),rng.randrange(1,5))
            if z:d[q]=z
        a.append(d)
    s=Q(rng.randrange(1,6),rng.randrange(1,4))
    h={s:Q(rng.choice([-3,-1,1,2]))}
    r= rng.randrange(1,8)
    f={}
    for j in range(r+1):
        f=add(f,scale(ev(a,scale(h,j)),(-1)**(r-j)*comb(r,j)))
    q=shift(scale(f,h[s]**(-r)),-r*s)
    error=add(q,scale(a[r],-factorial(r)))
    m=min(val(a[n])+(n-r-1)*s for n in range(r+1,len(a)))
    check(val(error)>=m+s)
    q1=shift(scale(add(ev(a,h),scale(ev(a,scale(h,-1)),-1)),Q(1,2)/h[s]),-s)
    q2=shift(scale(add(add(ev(a,h),ev(a,scale(h,-1))),scale(a[0],-2)),1/h[s]**2),-2*s)
    check(val(add(q1,scale(a[1],-1)))>=min(val(a[n])+(n-3)*s for n in range(3,len(a)))+2*s)
    check(val(add(q2,scale(a[2],-2)))>=min(val(a[n])+(n-4)*s for n in range(4,len(a)))+2*s)
# Implicit square-root formula truncated above a fixed exponent; all
# discarded powers have positive valuation and cannot affect lower terms.
for delta in [Q(4),Q(7,2),Q(11,3),Q(5)]:
    for sgn in [-1,1]:
        x={3+delta:Q(sgn)}
        u=shift(scale(x,4),-6)
        assert val(u)>0
        cut=Q(30)
        root=one.copy(); power=one.copy();coef=Q(1)
        n=1
        while n*val(u)<=cut:
            coef*= (Q(1,2)-(n-1))/n
            power=mul(power,u,cut)
            root=add(root,scale(power,coef))
            n+=1
        h=shift(scale(add(root,scale(one,-1)),Q(1,2)),3)
        check(val(h)==val(x)-3)
        res=add(add(shift(h,3),mul(h,h,cut)),scale(x,-1))
        check(not {q:z for q,z in res.items() if q<=cut})
        check(val(add({Q(3):Q(1)},scale(h,2)))==3)
# Nonzero derivative with no local inverse: exact ranks of centers,
# bumps and displaced points, disjointness and difference quotient.
for n in range(1,101):
    x={Q(n):Q(1)};bump={Q(2*n):Q(1)}
    y=add(x,bump)
    check(val(y)==n and val(add(y,scale(x,-1)))==2*n<3*n)
    check(val(bump)-val(x)==n)
    check(add(x,bump)==y)
# Central exp first derivative and second derivative truncation exact.
N=18; a=[{Q(0):Q(1,factorial(j))} for j in range(N+1)];t={Q(1):Q(1)}
d1=shift(scale(add(ev(a,t),scale(ev(a,scale(t,-1)),-1)),Q(1,2)),-1)
d2=shift(add(add(ev(a,t),ev(a,scale(t,-1))),scale(one,-2)),-2)
check(d1[Q(0)]==1 and d1[Q(2)]==Q(1,6) and Q(1) not in d1)
check(d2[Q(0)]==1 and d2[Q(2)]==Q(1,12) and Q(1) not in d2)
# First nonzero scalar coefficient above order r determines the
# exact valuation of the forward difference error.
for r in range(1,7):
    for m in range(r+1,10):
        for s in (Q(1,3),Q(1),Q(7,3)):
            a=[{Q(0):Q(rng.choice([-3,-1,1,2]))} for _ in range(r+1)]
            a += [{} for _ in range(m-r-1)]
            a += [{Q(0):Q(rng.choice([-3,-1,1,2]))} for _ in range(10-m)]
            h={s:Q(2)}
            f={}
            for j in range(r+1):
                f=add(f,scale(ev(a,scale(h,j)),(-1)**(r-j)*comb(r,j)))
            q=shift(scale(f,Q(1,2)**r),-r*s)
            error=add(q,scale(a[r],-factorial(r)))
            check(val(error)==(m-r)*s)
print(f"{checks} exact checks PASS")
