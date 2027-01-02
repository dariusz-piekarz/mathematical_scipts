"""Finite exact checks supplementary to RC-15."""
from fractions import Fraction as Q
from itertools import product
from random import Random
n=0
def check(c):
 global n
 assert c
 n+=1
# Brownian bridge covariance: exact piecewise constants on rational subintervals.
pts=[Q(i,12) for i in range(13)]
for i,j in product(range(13),repeat=2):
 t,s=pts[i],pts[j]
 K=min(t,s)-t*s
 cov=sum((int(pts[k+1]<=t)-t)*(int(pts[k+1]<=s)-s)/12 for k in range(12))
 check(cov==K)
r=Random(15)
for _ in range(2000):
 xs=[r.randrange(13) for k in range(4)]
 c=[r.randint(-3,3) for k in range(4)]
 lhs=sum(c[i]*c[j]*(min(pts[xs[i]],pts[xs[j]])-pts[xs[i]]*pts[xs[j]]) for i,j in product(range(4),repeat=2))
 rhs=sum(sum(c[i]*(int(k+1<=xs[i])-pts[xs[i]]) for i in range(4))**2/12 for k in range(12))
 check(lhs==rhs and lhs>=0)
# Polynomial forcing, exact Green integral, -u''=f and zero boundaries.
for m in range(20):
 for t in pts:
  actual=(1-t)*t**(m+2)/Q(m+2)+t*((1-t**(m+1))/Q(m+1)-(1-t**(m+2))/Q(m+2))
  expected=(t-t**(m+2))/Q((m+1)*(m+2))
  check(actual==expected)
# Discrete Mercer analogue from Gram factorization.
for _ in range(400):
 a=[[r.randint(-3,3) for k in range(3)] for i in range(3)]
 K=[[sum(a[i][l]*a[j][l] for l in range(3)) for j in range(3)] for i in range(3)]
 for c in product((-1,0,1),repeat=3):
  v=sum(c[i]*K[i][j]*c[j] for i,j in product(range(3),repeat=2))
  check(v==sum(sum(c[i]*a[i][k] for i in range(3))**2 for k in range(3)) and v>=0)
print(f'RC-15: {n} exact checks PASS')
