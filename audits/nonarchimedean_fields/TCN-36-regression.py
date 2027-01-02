from fractions import Fraction as F
from math import gcd, factorial
from itertools import product
n=0
for a,b in product(range(100),range(1,100)):
 q,r=divmod(a,b); assert a==b*q+r and 0<=r<b; n+=1
 d=gcd(a,b); assert a%d==0 and b%d==0; n+=1
for a,b,h in product(range(-20,21),range(1,12),range(1,13)):
 x=F(a,b); m=(h*x).__floor__(); assert 0<=x-F(m,h)<F(1,h); n+=1
for length in range(1,11):
 codes={sum(b*2**j for j,b in enumerate(bits)) for bits in product(range(2),repeat=length)}; assert len(codes)==2**length; n+=len(codes)
for i in range(1,30):
 for j in range(1,i+1):
  assert factorial(i)%j==0; n+=1
 for j in range(1,i+1):
  assert F(i+2)**(j-i-2)<=F(1,(i+2)**2); n+=1
for i in range(1,40):
 vals=[F((j+2)**2,i+j+2) for j in range(i+1)]; d=min(vals)/(i+1)
 for x in vals:
  assert 0<d/x<=F(1,i+1); n+=1
print(n)
