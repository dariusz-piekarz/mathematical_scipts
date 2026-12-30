from itertools import product
from fractions import Fraction as F
n=0
S=set(range(3)); subsets=[{j for j in S if k>>j&1} for k in range(8)]
for fam in product(subsets,repeat=5):
 B=S.copy(); m=-1
 for i,A in enumerate(fam):
  B &= A
  if B: m=i; chosen=min(B)
  else: break
 if m>=0:
  for A in fam[:m+1]: assert chosen in A; n+=1
for a,b in product(range(-20,21),repeat=2):
 if a<b:
  c=F(a+b,2); assert a<c<b; n+=1
for k in range(1,21):
 for arr in product(range(1,6),repeat=4):
  ds=[F(a,k+j) for j,a in enumerate(arr)]; d=min(ds)/2
  for a in ds: assert 0<d<a; n+=1
print(n)
