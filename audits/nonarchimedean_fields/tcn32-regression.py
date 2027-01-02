from itertools import product
from fractions import Fraction as F
import random
rng=random.Random(32)
checks=0
def check(x):
 global checks
 assert x
 checks+=1
def canon(a):return {j: F(x) for j,x in a.items() if x}
def add(a,b):
 z=dict(a)
 for j,x in b.items():z[j]=z.get(j,0)+x
 return canon(z)
def neg(a):return {j:-x for j,x in a.items()}
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 z={}
 for i,x in a.items():
  for j,y in b.items():z[i+j]=z.get(i+j,0)+x*y
 return canon(z)
def v(a):return min(a) if a else float('inf')
def sgn(a):return (1 if a[min(a)]>0 else -1) if a else 0
def ab(a):return a if sgn(a)>=0 else neg(a)
def le(a,b):return sgn(sub(b,a))>=0
def mono(j,c):return {j:F(c)} if c else {}
G=[-2,-1,0,1,2]
A=[canon(dict(zip(G,c))) for c in product((-1,0,1),repeat=len(G)) if any(c)]
for a in A:
 for b in A:
  p,q=ab(a),ab(b)
  check(v(add(p,q))==min(v(p),v(q)))
  if v(a)>v(b):check(sgn(add(a,b))==sgn(b))
  if le(p,q):check(v(p)>=v(q))
# Quadratic factors and nearest-center identity in a finite subring.
for _ in range(12000):
 x,a,b,c=rng.sample(A,4)
 xa=sub(x,a);xb=sub(x,b)
 if le(ab(xa),ab(xb)):
  check(v(xb)==min(v(xa),v(sub(a,b))))
 check(v(add(mul(xa,xa),mul(c,c)))==2*min(v(xa),v(c)))
# Hensel sign argument, exact Laurent polynomial coefficients.
for n in range(1,20):
 delta=mono(n,1)
 for sign in (-1,1):
  c0=mono(2*n,sign)
  for c1 in (-3,-1,1,3):
   for j in (2,3,4):
    higher=mono(j*n,1)
    check(sgn(add(add(c0,mul(mono(0,c1),delta)),higher))==(1 if c1>0 else -1))
print(checks,'exact checks PASS')
