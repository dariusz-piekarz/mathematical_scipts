"""Finite models for one-dimensional Hahn–Banach conditions; not a Zorn proof."""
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

vals=sorted({Q(i,j) for i in range(-4,5) for j in (1,3)})
def p(z,w):
    return max(wi*a3(x) for wi,x in zip(w,z))

# M diagonal, x=(0,1), f((t,t))=t, p=max(w0|x0|,w1|x1|).
# f is dominated since max(w0,w1)>=1.
for w in ((Q(1),Q(1)),(Q(1,2),Q(3)),(Q(9),Q(1,3))):
    for m,n in product(vals, repeat=2):
        r=p((-m,1-m),w);s=p((-n,1-n),w)
        check(a3(m-n)<=max(r,s))
        for c in vals:
            if r<=s and a3(c-m)<=r:check(a3(c-n)<=s)
            if s<=r and a3(c-n)<=s:check(a3(c-m)<=r)
    for m,a,c in product(vals, vals, vals):
        if not a:continue
        # Test f_c(a(x-m)) directly, same finite ball condition on c.
        left=a3(a*(c-m))<=p((-a*m,a*(1-m)),w)
        right=a3(c-m)<=p((-m,1-m),w)
        check(left==right)
# Norm preserving extension on the coordinate line in weighted max norm.
for w0,w1 in ((Q(1),Q(2)),(Q(3),Q(1,2)),(Q(1,3),Q(7))):
    for t in vals:
        C=a3(t)/w0
        for x,y in product(vals,repeat=2):
            check(a3(t*x)<=C*p((x,y),(w0,w1)))
        check(a3(t)==C*w0)
# Discrete value rounding: largest value <= arbitrary positive norm.
g=[Q(3)**j for j in range(-12,13)]
for q in (Q(n,7) for n in range(1,100)):
    s=max(v for v in g if v<=q)
    check(s<=q<3*s)
    for v in g:
        if v<=q:check(v<=s)
# Distance to diagonal in weighted two-dimensional space:
# the separating functional x-y realizes the ratio exactly.
for w in ((Q(1),Q(1)),(Q(1,2),Q(3)),(Q(9),Q(1,3))):
    C=max(1/w[0],1/w[1])
    for x,y in product(vals,repeat=2):
        dist=min(w)*a3(x-y)
        check(a3(x-y)/C==dist)
        for t in vals:check(p((x-t,y-t),w)>=dist)
        t=y if w[0]<=w[1] else x
        check(p((x-t,y-t),w)==dist)
print(f"ANI3-09: {count} exact assertions PASS")
