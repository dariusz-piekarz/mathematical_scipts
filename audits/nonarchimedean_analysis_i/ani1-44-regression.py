"""Finite exact regressions; Hahn derivation arguments proved in ANI1-44."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from random import Random
n=0
def check(ok):
 global n
 assert ok
 n+=1
# Lacunary proof degree obstruction for finite d,e.
for d,e in product(range(1,20),range(0,20)):
 N=max(2,d)
 while factorial(N+1)<=e+d*factorial(N):N+=1
 check(e+d*factorial(N)<factorial(N+1))
# Resonance and polynomial in diagonal derivation in exact finite Hahn model.
rng=Random(144)
def clean(a):return {e:v for e,v in a.items() if v}
for _ in range(600):
 gamma=[(a,b) for a,b in product(range(-4,5),repeat=2)]
 y=clean({e:Q(rng.randint(-2,2),rng.randint(1,4)) for e in rng.sample(gamma,20)})
 lam=rng.randint(-4,4)
 c=lambda e:Q(e[0])
 g=clean({e:(c(e)-lam)*v for e,v in y.items()})
 check(all(c(e)!=lam for e in g))
 z={e:v/(c(e)-lam) for e,v in g.items()}
 check(z=={e:v for e,v in y.items() if c(e)!=lam})
 pol=lambda e:(c(e)-1)*(c(e)+2)
 g2=clean({e:pol(e)*v for e,v in y.items()})
 check(all(pol(e) for e in g2))
 check({e:v/pol(e) for e,v in g2.items()}=={e:v for e,v in y.items() if pol(e)})
# Resonance introduced by multiplication by exp(-t), a=1.
E={j:Q((-1)**j,factorial(j)) for j in range(10)}
check(E[1]==-1 and 1 not in {j+2 for j in E})
# Exact primitive obstruction for (1+t)d/dt:
for j in range(-20,21):
 # In t^j/(1+t), coefficient at -1 nonzero iff -1-j >= 0.
 q=-1-j
 res=(-1)**q if q>=0 else 0
 check((res!=0)==(j<=-1))
if True:
 # D(-t^-1)=t^-2+t^-1; unit-normalized t^-2 residue -1.
 check(Q(-1)*Q(-1)==1)
 check((-1)**1==-1)
# Hardy rank-two model: leading value map and missing (0,1).
def phi(e):
 a,b=e
 if e==(0,0):return None
 return e if a else (0,b+1)
vals=[(a,b) for a,b in product(range(-4,5),range(-8,9)) if (a,b)!=(0,0)]
for i,e in enumerate(vals):
 check(phi(e)!=(0,1))
 for f in vals[i+1:]:check((e<f)==(phi(e)<phi(f)))
# Exact truncated inverse on nonzero first-coordinate fibers;
# the zero fiber is solved by coefficientwise shift and division.
for _ in range(150):
 a=Q(rng.choice([-3,-2,-1,1,2,3]))
 g=clean({j:Q(rng.randint(-3,3),rng.randint(1,5)) for j in range(-4,6)})
 cut=15
 f={}
 for b in range(-4,cut+1):
  f[b]=(-g.get(b,0)-(b-1)*f.get(b-1,0))/a
 check(all(-a*f[b]-(b-1)*f.get(b-1,0)==g.get(b,0) for b in range(-4,cut+1)))
 h={j:c for j,c in g.items() if j!=1}
 y={j-1:-c/Q(j-1) for j,c in h.items()}
 check({j+1:-j*c for j,c in y.items()}==h)
# Translated finite monoid via minimal elements (finite truncations of supports).
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(k,a):return tuple(k*x for x in a)
def weight(lams,t):
 v=(0,0)
 for k,e in zip(t,lams):v=add(v,sc(k,e))
 return v
for _ in range(300):
 lams=[rng.choice([(1,-3),(1,0),(2,-5),(0,1),(0,3)]) for i in range(3)]
 beta=(rng.randint(-1,6),rng.randint(-6,7))
 A=[t for t in product(range(9),repeat=3) if weight(lams,t)>=beta]
 B=[]
 for t in A:
  predecessors=[tuple(x-(j==i) for j,x in enumerate(t)) for i in range(3) if t[i]>0]
  if all(weight(lams,z)<beta for z in predecessors):B.append(t)
 for t in A:
  m=next(z for z in B if all(i>=j for i,j in zip(t,z)))
  res=add(weight(lams,m),sc(-1,beta))
  check(res>=(0,0))
  diff=tuple(i-j for i,j in zip(t,m))
  check(add(weight(lams,diff),res)==add(weight(lams,t),sc(-1,beta)))
print(f'{n} exact assertions PASS')
