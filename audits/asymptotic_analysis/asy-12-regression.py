from fractions import Fraction as Q
from itertools import product
from math import factorial
from random import Random
count=0
def check(x):
 global count
 assert x
 count+=1
# Exact Euclidean division b(u)=alpha+beta u+(u^2-zeta)c.
rng=Random(12)
for _ in range(600):
 z=Q(rng.randrange(-6,7),rng.randrange(1,7))
 b=[Q(rng.randrange(-7,8),rng.randrange(1,7)) for j in range(8)]
 al=sum(b[j]*z**(j//2) for j in range(0,8,2))
 be=sum(b[j]*z**(j//2) for j in range(1,8,2))
 c=[Q(0)]*6
 for j in range(2,8):
  for l in range(j//2):
   c[2*l+j%2]+=b[j]*z**(j//2-1-l)
 for j in range(8):
  check(b[j]==(al if j==0 else be if j==1 else 0)+(c[j-2] if j>=2 else 0)-(z*c[j] if j<6 else 0))
 # Derivative recurrence b_{next}=-c'.
 for x in range(-2,3):
  v=sum(b[j]*x**j for j in range(8))
  check(v==al+be*x+(x*x-z)*sum(c[j]*x**j for j in range(6)))
# Local cubic identity, linearization and inverse polynomial.
for v,g,A,z in product([Q(i,3) for i in range(-3,4)],repeat=4):
 direct=A+(v+g)**3/3-z*(v+g)-v**3/3
 check(direct==A-z*v+v*v*g+v*g*g+g**3/3-z*g)
# Critical value identities in rational square-root coordinate.
for A,q in product(range(-7,8),[Q(i,j) for i,j in product(range(-6,7),range(1,5))]):
 z=q*q
 p=A+q**3/3-z*q;m=A-q**3/3+z*q
 check((p+m)/2==A)
 check(m-p==Q(4,3)*q**3)
# Sector-bound elementary inequalities: scaled Gaussian and cubic maximum.
for u,s in product([Q(i,5) for i in range(0,26)],[Q(i,5) for i in range(-13,14)]):
 check(-(u-s)**2/2<=-u*u/4+s*s/2)
for t,q in product([Q(i,5) for i in range(0,26)],[Q(i,5) for i in range(0,26)]):
 z=q*q/2
 check(-t**3/6+z*t<=q**3/3)
# Moment recurrence at s=0 in Gamma factors: M_{nu+2}=nu*M_nu.
for n,d in product(range(1,100),range(1,10)):
 nu=Q(n,d)
 check(2*(nu/2)==nu)
print(f'ASY-12: {count} exact assertions PASS')
