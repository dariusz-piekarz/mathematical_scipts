from itertools import product
from fractions import Fraction as F
from math import ceil
n=0
V={(0,'x')}; levels=[V]
for k in range(3):
 vals=list(V); P={(1,frozenset(v for j,v in enumerate(vals) if mask>>j&1)) for mask in range(1<<len(vals))}; new=V|P
 for b in new:
  if b[0]==1:
   assert b[1]<=V; n+=1
 levels.append(new); V=new
atom=(0,'x'); a=atom
for k,V in enumerate(levels):
 assert a in V and (k==0 or a not in levels[k-1]); a=(1,frozenset({a})); n+=1
for ival in range(1,151):
 e=F(1,ival); h=ival+1
 for k in range(h,h+20): assert F(1,k+1)<e; n+=1
S=range(-5,6)
for mask in range(1,1<<len(S)):
 A=[x for j,x in enumerate(S) if mask>>j&1]; s=max(A)
 assert all(x<=s for x in A); n+=1
 for b in S:
  if all(x<=b for x in A): assert s<=b; n+=1
print(n)
