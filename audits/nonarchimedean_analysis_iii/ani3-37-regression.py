"""Finite models: graph norms, diagonal resolvents, adjoints, nonclosable sequences."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
def a(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)
def norm(x,w):return max(a(xi)*wi for xi,wi in zip(x,w))
def dot(x,y):return sum(xi*yi for xi,yi in zip(x,y))
v=tuple(map(Q,(0,1,-1,3)))+(Q(1,3),)
w=(Q(1),Q(2),Q(1,3))
for lam in product(v,repeat=3):
    wt=tuple(wi*max(1,a(li)) for wi,li in zip(w,lam))
    for x in product(v,repeat=3):
        tx=tuple(li*xi for li,xi in zip(lam,x))
        check(norm(x,wt)==max(norm(x,w),norm(tx,w)))
        for f in ((Q(1),Q(0),Q(1,3)),(Q(0),Q(3),Q(-1))):
            adj=tuple(li*fi for li,fi in zip(lam,f))
            check(dot(tx,f)==dot(x,adj))
    for mu in v:
        if mu in lam:continue
        inv=tuple(1/(mu-li) for li in lam)
        for x in product(v,repeat=3):
            y=tuple(ri*xi for ri,xi in zip(inv,x))
            check(tuple((mu-li)*yi for li,yi in zip(lam,y))==x)
            check(norm(y,w)<=max(a(ri) for ri in inv)*norm(x,w))
        for nu in v:
            if nu in lam:continue
            R=tuple(1/(nu-li) for li in lam)
            check(tuple(x-y for x,y in zip(inv,R))==tuple((nu-mu)*x*y for x,y in zip(inv,R)))
# Nonclosable and dense-but-not-core test sequences in exact finite coordinates.
for n in range(1,80):
    x=Q(3)**n;lam=1/x
    check(a(x)==Q(3)**(-n) and lam*x==1)
    check(max(a(x),a(lam*x))==1)
# Spectral map of a compact-resolvent diagonal model and adjoint inversion.
for lam in product(v,repeat=3):
    for mu0 in v:
        if mu0 in lam:continue
        r=tuple(1/(mu0-li) for li in lam)
        check({mu0-1/nu for nu in r}==set(lam))
        for f in (v[:3],v[2:]):
            g=tuple(ri*fi for ri,fi in zip(r,f))
            check(tuple((mu0-li)*gi for li,gi in zip(lam,g))==tuple(f))
print(f'{count} exact assertions PASS')
