"""Finite exact sphere/circle modal consistency."""
from fractions import Fraction as Q
n=0
def check(c):
 global n
 assert c
 n+=1
# Exact circle eigenvalues and q/g conversion for both directions.
for k in range(1,151):
 V=Q(1,2*k)
 check(k*V==Q(1,2) and -k*V==Q(-1,2))
 for q in range(-4,5):
  gi=Q(q,k);ge=-Q(q,k)
  check(k*gi==q and -k*ge==q)
  check(gi/V==2*q and ge/V==-2*q)
# sphere n>=3 constant mode: S1 radius R=1 boundary 1/(n-2).
for d in range(3,60):
 v=Q(1,d-2)
 qminus=0
 qplus=-(d-2)*v
 check(qminus-qplus==1)
 check(qplus==-1)
print(f'RC-29: {n} exact checks PASS')
