"""Finite models for equivalence of residual and LP certificates."""
from fractions import Fraction as F
from random import Random
from itertools import product
r=Random(26122026)
count=0
for lo,up in product(range(5),repeat=2):
    if lo>up:continue
    for f2 in range(2*lo,2*up+1):
        f=F(f2,2);x=f-lo;U=up-lo
        for r2 in range(-10,11):
            rr=F(r2,2);z=max(0,-rr)
            residual=(f==up or rr>=0) and (f==lo or rr<=0)
            lp=(z>=0 and rr+z>=0 and x*(rr+z)==0 and z*(U-x)==0)
            assert residual==lp
            # Any admissible z satisfying both complementarity equations
            # also implies residual, including fixed arcs.
            for zz in [0,z,z+1,F(1,2)]:
                if zz>=0 and rr+zz>=0 and x*(rr+zz)==0 and zz*(U-x)==0:
                    assert residual
            count+=1
print(count,"exhaustive shifted-bound/residual/LP scalar cases PASS")
for _ in range(1000):
    n=r.randrange(1,10);m=r.randrange(20) if n>1 else 0
    arcs=[tuple(r.sample(range(n),2)) for _ in range(m)]
    lo=[r.randrange(5) for _ in arcs]
    x=[F(r.randrange(20),2) for _ in arcs]
    f=[a+b for a,b in zip(lo,x)]
    k=[r.randrange(-8,9) for _ in arcs];p=[r.randrange(-10,11) for _ in range(n)]
    def inc(values):
        b=[0]*n
        for (u,v),z in zip(arcs,values):b[u]-=z;b[v]+=z
        return b
    bf=inc(f);b=[-v for v in bf]
    assert inc(x)==[-v-w for v,w in zip(b,inc(lo))]
    assert sum(a*y for a,y in zip(k,f))==sum(a*y for a,y in zip(k,x))+sum(a*y for a,y in zip(k,lo))
    assert all(k[i]+p[u]-p[v]==k[i]-(p[v]-p[u]) for i,(u,v) in enumerate(arcs))
print("1000 random incidence/balance/cost sign checks PASS")
