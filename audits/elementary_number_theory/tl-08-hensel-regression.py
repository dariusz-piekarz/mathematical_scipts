"""Finite exact regressions for polynomial congruences and Hensel lifting."""
from itertools import product
from math import prod
import random

count=0
def check(a,b):
    global count
    assert a==b,(a,b)
    count+=1
def ev(cs,a):
    r=0
    for c in reversed(cs):r=r*a+c
    return r
def der(cs):return [i*c for i,c in enumerate(cs) if i]
def vp(n,p):
    if not n:return float('inf')
    v=0
    while n%p==0:v+=1;n//=p
    return v
def roots(cs,m):return [a for a in range(m) if ev(cs,a)%m==0]
def lift(cs,p,k,a):
    pk=p**k
    assert ev(cs,a)%pk==0
    return [a+pk*t for t in range(p) if (ev(cs,a)//pk+t*ev(der(cs),a))%p==0]
for p in (2,3,5,7):
    for cs in product(range(-2,3),repeat=3):
        deg=max((i for i,c in enumerate(cs) if c%p),default=-1)
        R=roots(cs,p)
        if deg<0:check(len(R),p)
        else:check(len(R)<=deg,True)
        for k in (1,2,3):
            old=roots(cs,p**k);new=roots(cs,p**(k+1))
            L=[]
            for a in old:
                aa=lift(cs,p,k,a);L.extend(aa)
                derivative=ev(der(cs),a)
                n=1 if derivative%p else (p if ev(cs,a)%p**(k+1)==0 else 0)
                check(len(aa),n)
                check(aa,[a+p**k*t for t in range(p) if ev(cs,a+p**k*t)%p**(k+1)==0])
                # representative change shifts digit, not lifted class
                check(sorted(x%p**(k+1) for x in lift(cs,p,k,a+p**k)),
                      sorted(x%p**(k+1) for x in aa))
            check(sorted(L),new)
        for d in range(1,5):
            for k in (1,2,3):
                check(sum(pow(x,d,p**k)==0 for x in range(p**k)),p**(k-(k+d-1)//d))
# Strong Hensel: exact finite level uniqueness and valuation of shift.
rng=random.Random(8)
strong=0
for p in (2,3,5):
    for deg in (1,2,3):
        for _ in range(500):
            a=rng.randrange(-10,11)
            cs=[rng.randint(-7,7) for _ in range(deg+1)]
            derivative=ev(der(cs),a)
            if not derivative:continue
            s=vp(derivative,p)
            if s>2:continue
            # force f(a) divisible by p^(2s+1) without altering derivative
            cs[0]+=(-ev(cs,a))%p**(2*s+1)
            t=vp(ev(cs,a),p)
            check(t>2*s,True)
            strong+=1
            prev=0
            for k in (1,2,3):
                sol=[y for y in range(p**k) if ev(cs,a+p**(s+1)*y)%p**(2*s+1+k)==0]
                check(len(sol),1)
                check(sol[0]%p**(k-1),prev)
                prev=sol[0]
                if t!=float('inf'):
                    h=t-2*s-1
                    if k>h:check(vp(sol[0],p),h)
                    else:check(sol[0],0)
for cs in ([1,0,1],[-1,0,1],[-2,0,1],[0,2,3,1]):
    for m,n in ((4,9),(8,25),(5,7)):
        check(len(roots(cs,m*n)),len(roots(cs,m))*len(roots(cs,n)))
check(roots([-2,0,1],343),[108,235])
check(roots([-1,0,1],16),[1,7,9,15])
check([y for y in range(4) if ev([-17,0,1],1+4*y)%32==0],[2])
print(f"TL-08: {count} exact checks PASS; {strong} strong-Hensel instances")
