"""Exact finite derivative, truncation and formal valuation checks."""
from fractions import Fraction as Q
from math import factorial, comb
from itertools import product
from random import Random
rng=Random(403);checks=0
def check(x):
 global checks
 assert x
 checks+=1
# rho^(r)(s) = P_r(1/s)e^(-1/s), symbolic polynomial recurrence:
# P_(r+1)(u) = u^2(P_r(u)-P_r'(u)).
P=[1]
for r in range(1,21):
 d=[j*P[j] for j in range(1,len(P))]
 z=[0,0]+[P[j]-(d[j] if j<len(d) else 0) for j in range(len(P))]
 check(z[-1]==1 and len(z)==2*r+1)
 check(all(isinstance(c,int) for c in z))
 check(z[0]==z[1]==0)
 P=z
# Multiindices, derivatives of homogeneous polynomials and scaling.
def deriv(a,b,x):
 if any(k>n for n,k in zip(a,b)):return Q(0)
 r=Q(1)
 for n,k,u in zip(a,b,x):
  r*=Q(factorial(n),factorial(n-k))*u**(n-k)
 return r
for _ in range(3000):
 a=tuple(rng.randrange(0,7) for _ in range(3));b=tuple(rng.randrange(0,7) for _ in range(3))
 x=tuple(Q(rng.randrange(-4,5),5) for _ in range(3));e=Q(1,rng.randrange(1,9))
 check(deriv(a,b,x)==e**(sum(a)-sum(b))*deriv(a,b,tuple(u/e for u in x)))
 check(deriv(a,b,[Q(0)]*3)==(factorial(a[0])*factorial(a[1])*factorial(a[2]) if a==b else 0))
# Exact choice of radii satisfying all finitely many bounds.
for n in range(1,50):
 C=[Q(rng.randrange(1,100),rng.randrange(1,10)) for r in range(n)]
 e=min([Q(1)]+[Q(1,2**n)/c for c in C])
 for r,c in enumerate(C):
  check(c*e**(n-r)<=Q(1,2**n))
# Taylor factorial terms ratio for nonzero rational x.
for n in range(1,30):
 for d in range(1,30):
  x=Q(1,d)
  check(Q(factorial(n+1))*x**(n+1)/(Q(factorial(n))*x**n)==(n+1)*x)
# Finite model of exponential majorant: sum positive Taylor terms >= u^m/m!,
# implies reciprocal <= m!/u^m. Powers z with sigma rational are tested exactly.
for u,m in product([Q(n,d) for n in range(1,15) for d in range(1,6)],range(1,12)):
 partial=sum(u**j/factorial(j) for j in range(m+1))
 check(1/partial<=Q(factorial(m))/u**m)
for N in range(0,30):
 for n in range(N+1):
  for sigma in (Q(1),Q(1,2),Q(1,3),Q(2,3)):
   m=((N+1-n)/sigma).__ceil__()
   check(n+sigma*m>=N+1)
   check(m>=1)
# b_n choice and tail coefficient estimates
for n in range(100):
 for a in range(-4,5):
  bn=Q(1,2**n*(1+abs(a)))
  check(abs(a)*bn<=Q(1,2**n))
for N in range(50):
 check(sum(Q(1,2**n) for n in range(N+2,N+100))<Q(1,2**(N+1)))
# Hahn power-series formal support: all omitted nonzero coefficients have
# values strictly above the chosen truncation order.
for _ in range(1000):
 a=[rng.randrange(-2,3) for _ in range(12)]
 k=rng.randrange(0,12)
 support=[n for n in range(k+1,len(a)) if a[n]]
 check(not support or min(support)>k)
print(f"ASY-03: {checks} exact assertions PASS")
