"""Finite exact Picard, least-squares and kernel examples."""
from fractions import Fraction as Q
from itertools import product
from random import Random
n=0
def check(c):
 global n
 assert c
 n+=1
r=Random(16)
for d in range(1,9):
 for _ in range(200):
  sig=[Q(r.randint(0,4),4) for i in range(d)]
  f=[Q(r.randint(-6,6),3) for i in range(d)]
  u=[f[i]/sig[i] if sig[i] else 0 for i in range(d)]
  p=[f[i] if sig[i] else 0 for i in range(d)]
  check([sig[i]*u[i] for i in range(d)]==p)
  check(sum(x*x for x in u)==sum((f[i]/sig[i])**2 for i in range(d) if sig[i]))
  v=[u[i]+Q(r.randint(-5,5),2) if sig[i]==0 else u[i] for i in range(d)]
  check(sum(x*x for x in v)==sum(x*x for x in u)+sum(v[i]**2 for i in range(d) if not sig[i]))
  for _ in range(5):
   w=[Q(r.randint(-5,5),2) for i in range(d)]
   check(sum((sig[i]*w[i]-f[i])**2 for i in range(d))==sum((sig[i]*w[i]-p[i])**2 for i in range(d))+sum((p[i]-f[i])**2 for i in range(d)))
for k in range(1,150):
 check(sum(Q(1,4**i) for i in range(1,k+1))==(1-Q(1,4**k))/3)
 check(sum(Q(2**i,1)**2 for i in range(1,k+1))==Q(4*(4**k-1),3))
print(f'RC-16: {n} exact checks PASS')
