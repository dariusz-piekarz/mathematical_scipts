"""Finite exact scalar filter checks for compact operators."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
 global n
 assert c
 n+=1
# Tikhonov filter and quadratic normal equation, exact stability inequality.
for s,a in product((Q(i,12) for i in range(1,13)),(Q(i,16) for i in range(1,21))):
 g=s/(s*s+a)
 check(4*a*g*g<=1)
 for f in range(-4,5):
  u=g*f
  check((s*s+a)*u==s*f)
  for v in range(-2,3):
   check((s*(u+v)-f)**2+a*(u+v)**2-((s*u-f)**2+a*u*u)==(s*s+a)*v*v)
 for k in range(1,12):
  # qualification nu=1, exact inequality
  check(a*s*s/(s*s+a)<=a)
# Iterative filter and noise bound squared.
for s,y in product((Q(i,12) for i in range(1,13)),range(-3,4)):
 gamma=Q(1,2);u=Q(0)
 for j in range(1,21):
  u=u+gamma*s*(y-s*u)
  g=(1-(1-gamma*s*s)**j)/s
  check(u==g*y)
  check(g*g<=j*gamma)
# exact singular cutoff and residual monotonicity on small rational grids
for k in range(1,20):
 sig=[Q(1,i*i) for i in range(1,10)]
 tau=Q(1,k)
 for s in sig:
  if s>=tau:check(1/s<=1/tau)
  else:check(s*s<tau*tau)
for i in range(1,30):
 for s in sig:
  a=Q(i,10);b=a+Q(1,10)
  check(a/(s*s+a)<b/(s*s+b))
print(f'RC-25: {n} exact checks PASS')
