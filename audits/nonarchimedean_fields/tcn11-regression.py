"""Finite exact checks for weighted Gauss valuations and algebraic branching."""
from itertools import product
def vp(x,p):
    if not x:return float('inf')
    e=0
    while x%p==0:x//=p;e+=1
    return e
def weight(a,p,d):return min((vp(x,p)+i*d for i,x in enumerate(a) if x),default=float('inf'))
count=0
pol=list(product(range(-3,4),repeat=3))
for p,d in product((2,3,5),range(-2,3)):
    for a,b in product(pol[:55],pol[::7]):
        s=tuple(x+y for x,y in zip(a,b))
        c=[0]*5
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]+=x*y
        assert weight(s,p,d)>=min(weight(a,p,d),weight(b,p,d))
        assert weight(c,p,d)==weight(a,p,d)+weight(b,p,d)
        count+=2
r=2
for n in range(1,8):
    mod=5**n
    assert (r*r+1)%mod==0 and r%5==2
    assert (2-r)%5==0 and (2+r)%5!=0
    roots=[r+k*mod for k in range(5) if ((r+k*mod)**2+1)%(5*mod)==0]
    assert len(roots)==1
    r=roots[0]
    count+=3
print(count,'exact checks passed')
