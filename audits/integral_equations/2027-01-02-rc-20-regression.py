"""Finite exact algebra and exponential-integral checks."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
 global n
 assert c
 n+=1
# Gaussian rational arithmetic.
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def diff(a,b):return plus(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def div(a,b):
 d=b[0]**2+b[1]**2
 return Q(a[0]*b[0]+a[1]*b[1],d),Q(a[1]*b[0]-a[0]*b[1],d)
one=(1,0);I=(0,1)
for x in range(-12,13):
 z=(x,0);q=div(plus(z,I),diff(z,I))
 check(q[0]**2+q[1]**2==1)
 check(q==diff(one,div((2,0),plus(one,mul(I,z)))))
 for a,b,c,d in product(range(-2,3),range(1,4),range(-2,3),range(1,4)):
  zero=(a,-b);pole=(c,d)
  check(div(diff(z,zero),diff(z,pole))==mul(mul(div(diff(z,zero),plus(z,I)),q),div(diff(z,I),diff(z,pole))))
# adjoint V* on scalar exponentials e^-bt = (1-2/(b+1))e^-bt.
for b in range(1,50):
 check((Q(1)-Q(2,b+1)==0)==(b==1))
# finite shift isometry analogue defect dimensions
for d in range(2,50):
 for m in range(1,d):
  image=set(range(m,d))
  check(len(set(range(d))-image)==m)
print(f'RC-20: {n} exact checks PASS')
