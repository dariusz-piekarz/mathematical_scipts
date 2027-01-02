"""Finite models for polar identities, strict constraints and scalar-level tests."""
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
# Strict vs non-strict polar: discrete thresholds, exact scalar factor.
for x,a in product(vals, repeat=2):
    check((a3(x*a)<1)==(a3(x*a/3)<=1))
    check((a3(x*a)<=1)==(a3(3*x*a)<1))
# Nested open-ball conditions for extension from a diagonal line into K².
# L=Z_3², f((m,m))=3m, x=(0,1). A constraint is t*(x-(m,m)) in L.
constraints=[]
for m,t in product(vals,vals):
    if t and max(a3(t*m),a3(t*(1-m)))<=1:
        constraints.append((m,t,3*m,Q(1)/a3(t)))
for (m,t,center,r),(n,s,center2,r2) in product(constraints,repeat=2):
    check(a3(center-center2)<max(r,r2))
    if r<=r2:
        for c in vals:
            if a3(c-center)<r:check(a3(c-center2)<r2)
    else:
        for c in vals:
            if a3(c-center2)<r2:check(a3(c-center)<r)
# Formal valuation exponent model of density; not an actual infinite field.
# |x|=3^q, q<0. Polar tests become sums of exponents <=0 or <0.
for a in (Q(j,6) for j in range(-30,31)):
    if a>0:
        q=-a/2
        check(q<0 and a+q>0)
    else:
        for q in (Q(j,6) for j in range(-30,0)):
            check(a+q<0)
# Strict polar of open weighted norm ball using rescaling by f(x)^(-1).
def p(x,w):return max(wi*a3(xi) for wi,xi in zip(w,x))
for w,f,x in product(((Q(1),Q(1)),(Q(1,2),Q(3)),(Q(5),Q(1,3))),product(vals,repeat=2),product(vals,repeat=2)):
    v=sum(a*b for a,b in zip(f,x))
    if a3(v)>p(x,w):
        y=tuple(t/v for t in x)
        check(p(y,w)<1 and a3(sum(a*b for a,b in zip(f,y)))==1)
# Two compact clopen cosets modulo powers of 3: rescaled functional
# maps disjoint balls into distinct strict unit balls.
for n in range(1,6):
    for k in range(n):
        c=Q(0);d=Q(3)**k
        for u,v in product(range(-6,7),repeat=2):
            x=c+Q(3)**n*u;y=d+Q(3)**n*v
            check(a3((d-c)/d)==1)
            check(a3((x-c)/d)<1 and a3((y-d)/d)<1)
            check(a3((y-x)/d)==1)
print(f"ANI3-12: {count} exact assertions PASS")
