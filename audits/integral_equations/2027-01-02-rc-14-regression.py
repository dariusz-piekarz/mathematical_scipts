"""Finite exact checks supplementary to RC-14."""
from fractions import Fraction as Q
from itertools import permutations, combinations, product
from math import prod
from random import Random
n=0
def check(c):
 global n
 assert c
 n+=1
def det(A):
 d=len(A)
 if not d:return 1
 return sum((-1)**sum(p[i]>p[j] for i in range(d) for j in range(i+1,d))*prod(A[i][p[i]] for i in range(d)) for p in permutations(range(d)))
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def detid(A,z=1):return det([[int(i==j)+z*A[i][j] for j in range(len(A))] for i in range(len(A))])
r=Random(14)
for m,k in product(range(1,4),range(1,5)):
 for _ in range(60):
  U=[[r.randint(-2,2) for _ in range(k)] for i in range(m)]
  V=[[r.randint(-2,2) for _ in range(m)] for i in range(k)]
  UV,VU=mm(U,V),mm(V,U)
  for z in [Q(-1,2),0,1,2]:
   d=detid(UV,z)
   check(d==detid(VU,z))
   check(d==sum(z**len(J)*det([[VU[i][j] for j in J] for i in J]) for s in range(k+1) for J in combinations(range(k),s)))
   check(sum(UV[i][i] for i in range(m))==sum(VU[i][i] for i in range(k)))
# finite products telescoping
for m in range(1,101):check(prod(1+Q(1,j) for j in range(1,m+1))==m+1)
# Rudin–Shapiro coefficients and exact autocorrelation identity.
P=Qp=[1]
for k in range(11):
 N=1<<k
 check(len(P)==len(Qp)==N and all(abs(v)==1 for v in P+Qp))
 for lag in range(N):
  check(sum(P[i]*P[i+lag]+Qp[i]*Qp[i+lag] for i in range(N-lag))==(2*N if lag==0 else 0))
 P,Qp=P+Qp,P+[-v for v in Qp]
print(f'RC-14: {n} exact checks PASS')
