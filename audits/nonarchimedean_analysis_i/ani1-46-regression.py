"""Finite exact arithmetic regressions for asymptotic scales in ANI1-46."""
from fractions import Fraction as Q
from random import Random
from itertools import product
from math import prod
n=0
def check(ok):
 global n
 assert ok
 n+=1
rng=Random(146)
# Product, inversion and truncation in finite exact polynomial models.
for N in range(1,14):
 for _ in range(70):
  a=[Q(rng.randint(-6,6),rng.randint(1,7)) for j in range(N+1)]
  b=[Q(rng.randint(-6,6),rng.randint(1,7)) for j in range(N+1)]
  if not a[0]:a[0]=Q(1)
  c=[1/a[0]]
  for j in range(1,N+1):c.append(-sum(a[k]*c[j-k] for k in range(1,j+1))/a[0])
  for j in range(N+1):
   check(sum(a[k]*c[j-k] for k in range(j+1))==int(j==0))
  ab=[sum(a[k]*b[j-k] for k in range(max(0,j-N),min(N,j)+1)) for j in range(2*N+1)]
  for t in (Q(1,3),Q(1,7),Q(-1,5)):
   P=lambda v:sum(z*t**j for j,z in enumerate(v))
   check(P(a)*P(b)==P(ab))
   check(P(ab)-P(ab[:N+1])==sum(ab[j]*t**j for j in range(N+1,2*N+1)))
# Lex scale not cofinal; arbitrary strict ordering and finite tail.
for m,n0 in product(range(-10,11),range(-10,11)):
 check((0,n0)<(1,m))
 if m<n0:check((0,m)<(0,n0))
for _ in range(300):
 vals=sorted(rng.sample(list(product(range(-5,6),range(-5,6))),15))
 a=[Q(rng.randint(-2,2)) for _ in vals]
 for N in range(len(vals)-1):
  tail=[v for v,c in zip(vals[N+1:],a[N+1:]) if c]
  check(not tail or min(tail)>=vals[N+1]>vals[N])
# Rational f=1/(1+t), exact identity and differentiated remainder.
for N in range(1,50):
 for k in range(2,30):
  t=Q(1,k); f=1/(1+t)
  s=sum((-1)**j*t**j for j in range(N+1))
  check(f-s==(-1)**(N+1)*t**(N+1)/(1+t))
  fp=t*t/(1+t)**2
  sp=sum((-1)**(j+1)*j*t**(j+1) for j in range(1,N+1))
  rem=(-1)**N*((N+1)*t**(N+2)/(1+t)-t**(N+3)/(1+t)**2)
  check(fp-sp==rem)
  check(abs(rem/t**(N+1))<=(N+2)*t)
  # Unit leading scale counterexample.
  check((-t*t)/(-2*t**3)==1/(2*t))
# Reparametrization chain rule g=x^p (t→t^p), D=-t² d/dt.
for p,j in product(range(1,12),range(-10,11)):
 for k in range(2,8):
  t=Q(1,k)
  check(-(p*j)*t**(p*j+1)==(-j*t**(p*(j+1)))*(p*t**(1-p)))
# In the lexicographic rank-two model, u times any rational
# power of t is flat in the t-power scale. Products with a bounded
# power-series germ remain flat, and u^0 coefficients are unchanged.
for m,j in product(range(1,8),range(-12,13)):
 for N in range(25):
  check((m,j)>(0,N))
 for k in range(8):
  check((m,j+k)>(0,24))
print(f"ANI1-46: {n} exact assertions PASS")
