"""Finite exact fixtures for lattices, balanced sets, and a measure metric."""
from fractions import Fraction as Q
import itertools,random
count=0
def check(x):
    global count
    assert x
    count+=1
def v(x,p):
    x=Q(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return k
def absval(x,p):
    n=v(x,p);return Q(0) if n==float('inf') else Q(p)**(-n)
def mul(a,x):return tuple(a*b for b in x)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def m(x,y):return tuple(a-b for a,b in zip(x,y))
def inL(x,ns,p):return all(v(a,p)>=n for a,n in zip(x,ns))
def d(x,y,p):return sum(min(1,absval(a-b,p)) for a,b in zip(x,y))/len(x)
def prob(x,y,p,e):return Q(sum(absval(a-b,p)>e for a,b in zip(x,y)),len(x))
rng=random.Random(3101)
for p in (2,3,5,7):
    for _ in range(600):
        n=6
        ns=[rng.randrange(0,4) for _ in range(n)]
        x=tuple(Q(rng.randrange(-15,16),p**rng.randrange(0,4)) for i in range(n))
        y=tuple(Q(rng.randrange(-15,16),p**rng.randrange(0,4)) for i in range(n))
        z=tuple(Q(rng.randrange(-15,16),p**rng.randrange(0,4)) for i in range(n))
        a=Q(rng.randrange(-12,13),p**rng.randrange(0,3))
        b=p**rng.randrange(0,4)
        scale=max([0]+[k-v(t,p) for k,t in zip(ns,x) if t])
        check(inL(mul(p**scale,x),ns,p))
        # Open-lattice argument (a+s)(x+u)-ax with b*x, a*u, b*u in L.
        k=max([0]+[r-v(t,p) for r,t in zip(ns,x) if t])
        b=Q(p)**k
        shift=Q(rng.randrange(-8,9))*b
        un=[max(r-v(a,p) if a else r,r-v(b,p)) for r in ns]
        u=tuple(Q(rng.randrange(-10,11))*Q(p)**q for q in un)
        check(inL(mul(b,x),ns,p))
        check(inL(mul(a,u),ns,p))
        check(inL(mul(b,u),ns,p))
        check(inL(m(mul(a+shift,add(x,u)),mul(a,x)),ns,p))
        e=Q(p)**rng.randrange(-3,3)
        check(d(x,y,p)==d(y,x,p))
        check(d(x,z,p)<=d(x,y,p)+d(y,z,p))
        check(prob(x,y,p,e)<=d(x,y,p)/min(1,e))
        check(d(x,y,p)<=min(1,e)+prob(x,y,p,e))
        check(d(mul(a,x),mul(a,y),p)<=max(1,absval(a,p))*d(x,y,p))
        for j in range(n):
            part=tuple(t if i==j else Q(0) for i,t in enumerate(x))
            check(d(part,(Q(0),)*n,p)<=Q(1,n))
        check(d(add(x,z),add(y,z),p)==d(x,y,p))
    # balanced open rectangles, not a module.
    def cross(x):return inL(x,(0,1),p) or inL(x,(1,0),p)
    check(cross((Q(1),Q(0))) and cross((Q(0),Q(1))) and not cross((Q(1),Q(1))))
    for r in range(6):
        x=(Q(p)**r,Q(p)**(r+1))
        for a in range(-10,11):
            check(cross(mul(Q(a),x)))
    # Any finite set of box conditions allows nonzero scalar; increasing
    # levels do not admit a fixed scalar on all levels.
    for n in range(1,20):
        check(all(v(p**n,p)>=k for k in range(1,n+1)))
        check(v(p**n,p)<n+1)
# Finite weighted product metrics and ultrametric tails.
for p in (2,3,5,7):
    for _ in range(500):
        n=6
        x,y,z=[tuple(Q(rng.randrange(-7,8),p**rng.randrange(0,4)) for i in range(n)) for j in range(3)]
        def dp(x,y):return sum(Q(1,2**(j+1))*min(1,absval(a-b,p)) for j,(a,b) in enumerate(zip(x,y)))
        check(dp(x,y)<=dp(x,z)+dp(z,y))
        for j in range(n):check(Q(1,2**(j+1))*min(1,absval(x[j]-y[j],p))<=dp(x,y))
        k=rng.randrange(1,8)
        increments=[Q(p)**j*rng.randrange(-9,10) for j in range(k,k+10)]
        check(absval(sum(increments),p)<=max(absval(a,p) for a in increments)<=Q(p)**(-k))
print(f'ANI3-01: {count} exact assertions PASS')
