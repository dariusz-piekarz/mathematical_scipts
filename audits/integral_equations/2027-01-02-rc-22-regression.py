"""Finite exact growth and concentration checks."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
 global n
 assert c
 n+=1
# Exact discrete L2 -> L1 superposition N(u)=u^2 and subcritical clipping.
for vals in product(range(-4,5),repeat=3):
 for w in [(Q(1,3),)*3,(Q(1,6),Q(1,3),Q(1,2))]:
  M2=sum(v*v*s for v,s in zip(vals,w))
  check(sum(abs(v*v)*s for v,s in zip(vals,w))==M2)
  for R in (1,2,3):
   tailmass=sum(s for v,s in zip(vals,w) if abs(v)>R)
   tail1=sum(abs(v)*s for v,s in zip(vals,w) if abs(v)>R)
   check(tailmass<=M2/R**2)
   check(tail1<=M2/R)
# Concentrated sequence: norm p power preserved, image critical vs subcritical.
for p,m in product(range(1,7),range(2,50)):
 measure=Q(1,m**p)
 check(measure*m**p==1)
 for r in range(p):
  check(measure*m**r==Q(1,m**(p-r)))
  check(measure*m**r<1)
print(f'RC-22: {n} exact checks PASS')
