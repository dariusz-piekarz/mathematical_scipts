"""Finite exact regressions; the real-closed and analytic arguments are proved in the chapter."""
from fractions import Fraction as Q
from itertools import product
from math import comb
import random
rng=random.Random(31)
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
def mul(a,b):
    c={}
    for q,z in a.items():
        for r,w in b.items():c[q+r]=c.get(q+r,0)+z*w
    return {q:z for q,z in c.items() if z}
def scale(a,c):return {q:z*c for q,z in a.items() if z*c}
one={Q(0):Q(1)}
def val(a):return min(a,default=float("inf"))
def sign(a):return 0 if not a else (1 if a[val(a)]>0 else -1)
def ev(coeffs,x):
    r={}
    for a in reversed(coeffs):r=add(mul(r,x),a)
    return r
# Leading reduction and unique dominant degree after scaling near a
# scalar zero of given multiplicity; verify both sides and all small
# (but not too small) infinitesimal rational exponents.
for _ in range(160):
    m=Q(rng.randrange(-4,5),rng.randrange(1,5))
    d=rng.randrange(1,7)
    delta=Q(rng.randrange(1,4),rng.randrange(2,7))
    a=[]
    for j in range(d+5):
        e=m+(d-j+1)*delta if j<d else m
        c=rng.choice([-3,-2,-1,1,2,3])
        a.append({e:Q(c),e+2:Q(rng.choice([-1,1]))})
    for s,sgn in product([delta/3,delta/2,delta],[-1,1]):
        h={s:Q(sgn),s+1:Q(-sgn)}
        y=ev(a,h)
        check(val(y)==m+d*s)
        check(sign(y)==sign(a[d])*sgn**d)
        weights=[val(aj)+j*s for j,aj in enumerate(a)]
        check(weights.index(min(weights))==d and weights.count(min(weights))==1)
# Near a zero of a polynomial Taylor expansion, derivative sign is sign(F(h)/h).
for _ in range(160):
    d=rng.randrange(1,7)
    m=Q(rng.randrange(-3,4),rng.randrange(1,4))
    a=[{} for _ in range(d)]+[{m:Q(rng.choice([-3,-1,1,3])),m+1:Q(2)}]
    for j in range(d+1,d+5):
        e=m+Q(rng.randrange(-3,4),2)
        a.append({e:Q(rng.choice([-2,-1,1,2]))})
    der=[scale(a[j],j) for j in range(1,len(a))]
    for sgn in [-1,1]:
        h={Q(4):Q(sgn)}
        y,z=ev(a,h),ev(der,h)
        check(sign(z)==sign(y)*sgn)
        check(val(y)==m+d*4)
        check(val(z)==m+(d-1)*4)
# Signs of products of linear and strictly positive quadratic factors.
for _ in range(160):
    roots=sorted(set(Q(rng.randrange(-7,8),rng.randrange(1,4)) for i in range(5)))
    c=Q(rng.choice([-1,1]))
    def P(x):
        y=c
        for r in roots:y*=x-r
        return y*((x-Q(2,3))**2+Q(1,4))*((x+1)**2+2)
    for a,b in product([Q(-5),Q(-2),Q(0),Q(1),Q(5)],repeat=2):
        if a<b and P(a)*P(b)<0:
            check(any(a<r<b for r in roots))
        elif a<b and all(not a<=r<=b for r in roots):
            check(P(a)*P(b)>0)
# Example c^3+t c=t^2: only q=1 can meet the valuation equation.
for q in [Q(j,30) for j in range(1,121)]:
    check((min(3*q,1+q)==2)==(q==1))
# Exact Taylor polynomial identity and Lagrange remainder construction
# (not a numerical proof of Rolle).
for _ in range(120):
    a=Q(rng.randrange(-4,5),3);b=a+Q(2,3)
    p=[Q(rng.randrange(-5,6),4) for j in range(9)]
    v=lambda x:sum(z*x**j for j,z in enumerate(p))
    coeff=[sum(p[n]*comb(n,j)*a**(n-j) for n in range(j,len(p))) for j in range(len(p))]
    for N in range(8):
        rem=v(b)-sum(coeff[j]*(b-a)**j for j in range(N+1))
        C=rem/(b-a)**(N+1)
        H=[Q(0)]*(N+1)+[coeff[N+1]-C]+coeff[N+2:]
        check(sum(z*(b-a)**j for j,z in enumerate(H))==0)
        check(all(H[j]==0 for j in range(N+1)))
# For a monic polynomial satisfying the Weierstrass coefficient
# bounds, the top-degree term dominates outside the preparation ball.
for _ in range(100):
    d=rng.randrange(1,8)
    delta=Q(rng.randrange(1,7),3)
    coeffs=[{(d-j)*delta+Q(rng.randrange(0,5),4): Q(rng.choice([-2,-1,1,2]))} for j in range(d)]+[one]
    for s in (delta/2,delta-Q(1,3),-delta):
        h={s:Q(rng.choice([-2,-1,1,2]))}
        y=ev(coeffs,h)
        check(val(y)==d*s)
        check(sign(y)==sign(h)**d)
# The order interval [-t^delta,t^delta] is strictly smaller than the
# valuation ball on its boundary: leading real coefficients matter.
for delta in (Q(1,3),Q(1),Q(7,4)):
    for c in (-3,-2,2,3):
        h={delta:Q(c)}
        abs_order=scale(h,sign(h))
        check(val(h)==delta)
        check(sign(add(abs_order,{delta:Q(-1)}))>0)
        for d in range(1,6):
            coeffs=[{(d-j+1)*delta:Q(1)} for j in range(d)]+[one]
            value=ev(coeffs,h)
            check(val(value)==d*delta)
            check(sign(value)==sign(h)**d)
print(f"{checks} exact checks PASS")
