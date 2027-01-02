"""Finite exact recurrence checks for the finite Hilbert transform."""
from fractions import Fraction as Q
from math import comb
from itertools import product
n=0
def check(c):
 global n
 assert c
 n+=1
def add(a,b):return [x+y for x,y in zip(a+[Q(0)]*max(0,len(b)-len(a)),b+[Q(0)]*max(0,len(a)-len(b)))]
def scale(a,c):return [c*x for x in a]
def strip(a):
 while len(a)>1 and a[-1]==0:a.pop()
 return a
def arc(k):return Q(comb(k,k//2),2**k) if k%2==0 else Q(0)
def semi(k):return arc(k)-arc(k+2)
# Normalized arcsine moments; H(t^n/w) via division.
def h_arc(p):
 v=[Q(0)]
 for i,c in enumerate(p):
  for j in range(i):v=add(v,[Q(0)]*(i-1-j)+[-c*arc(j)])
 return strip(v)
def h_semi(p):
 v=[Q(0)]
 for i,c in enumerate(p):
  v=add(v,[Q(0)]*(i+1)+[c])
  for j in range(i):v=add(v,[Q(0)]*(i-1-j)+[-c*semi(j)])
 return strip(v)
T=[[Q(1)],[Q(0),Q(1)]]
U=[[Q(1)],[Q(0),Q(2)]]
for _ in range(2,30):
 for S in (T,U):S.append(strip(add([Q(0)]+scale(S[-1],2),scale(S[-2],-1))))
check(h_arc(T[0])==[0])
for i in range(1,len(T)):
 check(h_arc(T[i])==scale(U[i-1],-1))
 check(h_semi(U[i-1])==T[i])
# Check exact orthogonality using moments normalized by pi.
for i,j in product(range(20),repeat=2):
 check(sum(x*y*arc(k+l) for k,x in enumerate(T[i]) for l,y in enumerate(T[j]))==(Q(1) if i==j==0 else Q(1,2) if i==j else 0))
 check(sum(x*y*semi(k+l) for k,x in enumerate(U[i]) for l,y in enumerate(U[j]))==(Q(1,2) if i==j else 0))
print(f'RC-18: {n} exact checks PASS')
