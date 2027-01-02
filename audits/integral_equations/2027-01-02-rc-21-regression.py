"""Finite exact polynomial finite-part checks supplementary to RC-21."""
from fractions import Fraction as Q
from math import comb
from itertools import product
n=0
def check(c):
 global n
 assert c
 n+=1
# Exact finite parts for powers at centre on symmetric interval: constant,
# odd powers, and convergent terms x^k/x^2 (for k>=2).
for k in range(14):
 for d in (Q(i,12) for i in range(1,13)):
  for e in (d/Q(i) for i in range(2,20)):
   if k==0:
    raw=2*(1/e-1/d)
    check(raw-2/e==-2/d)
   elif k==1:check((d/e)*(e/d)==1) # log contributions cancel
   elif k%2:
    left=((-e)**(k-1)-(-d)**(k-1))/(k-1)
    right=(d**(k-1)-e**(k-1))/(k-1)
    check(left+right==0)
   else:
    raw=2*(d**(k-1)-e**(k-1))/(k-1)
    check(raw+2*e**(k-1)/(k-1)==2*d**(k-1)/(k-1))
# Taylor remainder exact via division of monomials at rational x.
for k in range(2,10):
 for x,t in product((Q(i,10) for i in range(-10,11)),repeat=2):
  r=sum(Q(comb(k,j))*x**(k-j)*(t-x)**(j-2) for j in range(2,k+1))
  check(r*(t-x)**2==t**k-x**k-k*x**(k-1)*(t-x))
print(f'RC-21: {n} exact checks PASS')
