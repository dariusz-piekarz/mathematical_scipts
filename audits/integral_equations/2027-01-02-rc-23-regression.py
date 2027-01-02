"""Finite exact checks supplementary to RC-23."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
n=0
def check(c):
 global n
 assert c
 n+=1
# Exact scalar contraction iterates, their limit and geometric tail.
for A,B in product((Q(i,6) for i in range(-5,6)),range(-3,4)):
 x=Q(5);x1=A*x+B;u=Q(B)/(1-A)
 for j in range(10):
  check(abs(x-u)<=abs(A)**j*abs(x1-5)/(1-abs(A)))
  x=A*x+B
# Approximation by convex combination of neighboring net points.
for m in range(1,30):
 for i in range(3*m+1):
  x=Q(i,3*m);grid=[Q(j,m) for j in range(m+1)]
  psi=[max(0,Q(2,m)-abs(x-y)) for y in grid]
  w=[v/sum(psi) for v in psi]
  check(sum(w)==1 and min(w)>=0)
  check(abs(sum(a*y for a,y in zip(w,grid))-x)<=Q(2,m))
# sublinear alpha=1/2 bound (test perfect squares to stay rational)
for A,B in product(range(8),repeat=2):
 for t in range(1,100):
  r=t*t
  if r>max(2*A,4*B*B): check(A+B*t<r)
print(f'RC-23: {n} exact checks PASS')
