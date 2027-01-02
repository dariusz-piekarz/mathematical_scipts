"""Finite exact checks for Poincare scales and uniform error estimates."""
from fractions import Fraction as Q
from math import comb
from itertools import product
from random import Random
rng=Random(401);checks=0
def check(x):
 global checks
 assert x
 checks+=1
# Exact geometric resids uniformly on bounded parameter sets.
for M in range(0,8):
 for t in range(2*M+1,2*M+18):
  for lam in [Q(j,2) for j in range(-2*M,2*M+1)]:
   z=lam/t
   for N in range(0,8):
    R=1/(1-z)-sum(z**j for j in range(N+1))
    check(R==z**(N+1)/(1-z))
    check(abs(R)<=2*Q(M,t)**(N+1))
# Two-scale algebra with independent rational t,L satisfying the bounds.
for t,L in product(range(8,25),range(2,12)):
 a=1-Q(1,L);x=Q(1,t)
 for N in range(0,8):
  R=1/(a-x)-sum(x**j/a**(j+1) for j in range(N+1))
  check(R==x**(N+1)/a**(N+2)/(1-x/a))
  check(abs(R)<=2**(N+3)*x**(N+1))
 for j,M in product(range(7),range(9)):
  z=Q(1,L)
  R=(1-z)**(-j-1)-sum(comb(j+k,j)*z**k for k in range(M+1))
  check(0<=R<=2**(M+j+2)*z**(M+1))
# Cone substitution y=u*x^p and explicit power bound, integral p,r.
for _ in range(2000):
 x=Q(rng.randrange(1,11),10);M=Q(rng.randrange(1,24),5)
 u=M*Q(rng.randrange(0,11),10);p=rng.randrange(1,6)
 r=rng.randrange(1,6);y=u*x**p
 i=rng.randrange(0,8);j=rng.randrange(0,8)
 check(x**i*y**j==u**j*x**(i+p*j))
 check((x+y)**r<=(1+M)**r*x**(r*min(1,p)))
# Half-integer p: x=s^2 ensures exact.
for d in range(1,25):
 s=Q(1,d);x=s*s
 for u in (Q(0),Q(1,4),Q(2),Q(5)):
  for k in range(1,6):
   y=u*s**k
   for r in range(1,6):
    check((x+y)**r<=(1+u)**r*s**(r*min(2,k)))
# Explicit direction-dependent profile 0<p<1; p=1/2.
for d in range(2,51):
 s=Q(1,d);x=s*s
 for u in (Q(1,5),Q(1,2),Q(1),Q(2),Q(5)):
  f=x/(x+u*s);lead=s/u
  check(abs(f-lead)<=s*s/(u*u))
# Ordered pairs representing asymptotic dominance, exact group-valued kernel.
for a,b,c,d in product(range(-4,5),repeat=4):
 if (a,b)<(c,d):
  check((c-a)>0 or ((c-a)==0 and (d-b)>0))
for n in range(200):
 for m in (-5,0,5):
  check((1,-m)>(0,n))
# Distinguish pointwise convergence from escaping parameter.
for t in range(1,100):
 check(1/(1+Q(t,t))==Q(1,2))
# Unbounded coefficient counterexample: R0 globally small, R0/phi1 not.
for t in range(1,100):
 for lam in (0,1,100,t*t):
  phi=Q(1,t*(1+lam));f=lam*phi
  check(abs(f)<=Q(1,t))
  check(f/phi==lam)
print(f"ASY-01: {checks} exact assertions PASS")
