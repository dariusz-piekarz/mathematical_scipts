"""Finite models for strong seminorms, weak interpolation and canonical pairings."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(c):
    global count
    assert c
    count+=1
def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)
def norm(x):return max(map(a3,x),default=Q(0))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
v=[Q(-3),Q(-1),Q(0),Q(1,3),Q(1),Q(3)]
xs=list(product(v,repeat=2))
# Exact canonical norm and unit-ball polar in finite coordinate duals.
for x in xs:
    e=[(1,0),(0,1)]
    check(max(a3(dot(f,x)) for f in e)==norm(x))
    for f in xs:
        check(a3(dot(f,x))<=norm(f)*norm(x))
        check(dot(f,x)==dot(x,f))
# On finitely many independent evaluations arbitrary prescribed values interpolate.
for a,b in product(xs,repeat=2):
    det=a[0]*b[1]-a[1]*b[0]
    if det==0:continue
    for u,w in product(v,repeat=2):
        f=((u*b[1]-a[1]*w)/det,(a[0]*w-u*b[0])/det)
        check(dot(f,a)==u and dot(f,b)==w)
# Finite p_B seminorms and monotonicity on nested finite sets.
for f,g in product(xs,repeat=2):
    D=[(1,0),(0,1),(Q(1,3),Q(3))]
    p=lambda h,B:max(a3(dot(h,x)) for x in B)
    check(p(f,D)>=p(f,D[:2])==norm(f))
    check(p(tuple(a+b for a,b in zip(f,g)),D)<=max(p(f,D),p(g,D)))
# Weighted disk and compact sequence models.
for n in range(1,15):
    e=tuple(int(i==n-1) for i in range(14))
    for k in range(1,15):
        x=tuple(Q(3)**k*int(i==k-1) for i in range(14))
        check(a3(dot(e,x))==(Q(3)**(-n) if n==k else 0))
    check(norm(e)==1)
# Regular LB coordinate restrictions: projective compatibility of finite stages,
# exact seminorms of restriction and pullback evaluation.
for f in product(v,repeat=3):
    for n in range(1,4):
        fn=f[:n]
        check(norm(fn)<=norm(f))
        for x in product(v,repeat=n):
            check(dot(fn,x)==dot(f,x+(Q(0),)*(3-n)))
# Finite-disk dominance and scalar dilation, model of separating φ.
for f,x in product(xs,repeat=2):
    C=Q(3);lam=Q(1,9)
    B=[x,tuple(-z for z in x)]
    p=max(a3(dot(f,z)) for z in B)
    p_lam=max(a3(dot(f,tuple(lam*t for t in z))) for z in B)
    check(p_lam==a3(lam)*p)
    check(C*p <= p_lam)
# Degenerate evaluation pairing: only first two coordinates detected.
for f in product(v,repeat=2):
    lift=f+(Q(0),)
    for x in product(v,repeat=3):
        check(dot(lift,x)==dot(f,x[:2]))
        check(dot(lift,(0,0,x[2]))==0)
print(f"ANI3-22: {count} exact assertions PASS")
