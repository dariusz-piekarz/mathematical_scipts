"""Finite exact regressions for weighted Banach models, not proofs."""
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
    n,d=abs(x.numerator),x.denominator
    e=0
    while n%3==0:
        n//=3;e+=1
    while d%3==0:
        d//=3;e-=1
    return Q(3)**(-e)

def norm(x,w):
    return max((wi*a3(t) for wi,t in zip(w,x)),default=Q(0))

ws=(Q(1,2),Q(2),Q(1,3),Q(7))
vs=(Q(3,2),Q(2,3),Q(1,3),Q(21))
a=(Q(3),Q(1,3),Q(1),Q(3))
# Let diagonal factors be reciprocal of desired norm ratio (3-adic).
check(all(v*a3(b)==w for v,b,w in zip(vs,a,ws)))
C=max(v/w for v,w in zip(vs,ws))
c=min(v/w for v,w in zip(vs,ws))
xs=list(product((Q(0),Q(1),Q(1,3),Q(3)),repeat=4))
for x in xs:
    check(c*norm(x,ws)<=norm(x,vs)<=C*norm(x,ws))
    check(norm(tuple(b*t for b,t in zip(a,x)),vs)==norm(x,ws))
    for k in range(5):
        cut=tuple(t if i<k else 0 for i,t in enumerate(x))
        check(norm(tuple(t-u for t,u in zip(x,cut)),ws)==norm(x[k:],ws[k:]))
    for y in xs:
        check(norm(tuple(t+u for t,u in zip(x,y)),ws)<=max(norm(x,ws),norm(y,ws)))
# Nonattainment model: explicit tail value for w_i=1+1/i, x_i=1
for N in range(1,100):
    tail=1+Q(1,N+1)
    check(tail>1)
    check(tail<1+Q(1,N))
    for n in range(N+1,N+25):
        check(Q(1)<1+Q(1,n)<=tail)
# Finite clopen partition model: norm of projection and error bounded by oscillation
# refining the partition cannot increase oscillation (use exact 3-adic values).
pts=range(6)
part=((0,1,2),(3,4,5))
ref=((0,1),(2,),(3,4),(5,))
def osc(f,P):
    return max(a3(f[i]-f[j]) for A in P for i in A for j in A)
def projection(f,P):
    return tuple(next(f[A[0]] for A in P if i in A) for i in pts)
for f in product((Q(0),Q(1),Q(3),Q(1,3)),repeat=6):
    p=projection(f,part)
    check(norm(p,[1]*6)<=norm(f,[1]*6))
    check(projection(p,part)==p)
    check(norm(tuple(x-y for x,y in zip(p,f)),[1]*6)==osc(f,part))
    check(osc(f,ref)<=osc(f,part))
# Equal-radius balls share the same center whenever centers are within radius.
for x in xs:
    for H in ((0,),(1,3),(0,1,2)):
        cut=tuple(t if i in H else Q(0) for i,t in enumerate(x))
        D=norm(tuple(t-u for t,u in zip(x,cut)),ws)
        for y in xs[:16]:
            check((norm(tuple(t-u for t,u in zip(x,y)),ws)<=D)==(norm(tuple(t-u for t,u in zip(cut,y)),ws)<=D))
print(f"ANI3-04: {count} exact assertions PASS")
