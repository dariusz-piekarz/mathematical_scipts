from fractions import Fraction as F
from itertools import product
n=0
for h in range(1,151):
 assert sum(range(h))==h*(h-1)//2; n+=1
 assert sum(F(k,h*h) for k in range(h))==F(h-1,2*h); n+=1
 for a in range(h+1):
  x=F(a,h); g=F((h*x).__floor__(),h); assert 0<=x-g<F(1,h); n+=1
for a,b in product(range(20),repeat=2):
 A=list(range(a)); B=list(range(b)); f=lambda x,y:x*x-2*y
 assert sum(f(x,y) for x in A for y in B)==sum(sum(f(x,y) for x in A) for y in B); n+=1
for r in range(10):
 codes=[sum(b*2**j for j,b in enumerate(bits)) for bits in product(range(2),repeat=r)]; assert len(set(codes))==2**r and max(codes)<2**r; n+=len(codes)
for a,b in product(range(1,100),repeat=2):
 L=[a,-b,a-b]; assert min(L)*len(L)<=sum(L)<=max(L)*len(L); n+=1
print(n)
