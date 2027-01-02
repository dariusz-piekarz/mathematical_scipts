"""Finite discrete Fredholm determinant checks; no approximation of proof."""
from fractions import Fraction as Q
from itertools import permutations,combinations,product
from random import Random
from math import prod
N=0
def check(c):
 global N
 assert c
 N+=1
def det(A):
 n=len(A)
 if not n:return Q(1)
 return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))
def subdet(K,rows,cols):return det([[K[i][j] for j in cols] for i in rows])
rng=Random(13)
for m,K in [(2,tuple(tuple(a[2*i+j] for j in range(2)) for i in range(2))) for a in product((-1,0,1),repeat=4)]+[(3,tuple(tuple(rng.randint(-3,3) for _ in range(3)) for _ in range(3))) for _ in range(160)]:
 weights=[Q(i+1,3) for i in range(m)]
 sets=[s for n in range(m+1) for s in combinations(range(m),n)]
 for z in (Q(-2),Q(0),Q(1,2),Q(1),Q(3,2)):
  D=sum((-z)**len(s)*prod(weights[i] for i in s)*subdet(K,s,s) for s in sets)
  Dp=sum(-len(s)*(-z)**(len(s)-1)*prod(weights[i] for i in s)*subdet(K,s,s) for s in sets if s)
  M=[[sum((-z)**len(s)*prod(weights[i] for i in s)*subdet(K,(i,)+s,(j,)+s) for s in sets) for j in range(m)] for i in range(m)]
  check(D==det([[Q(i==j)-z*K[i][j]*weights[j] for j in range(m)] for i in range(m)]))
  check(Dp==-sum(weights[i]*M[i][i] for i in range(m)))
  for i,j in product(range(m),repeat=2):
   check(M[i][j]==D*K[i][j]+z*sum(K[i][r]*weights[r]*M[r][j] for r in range(m)))
   check(M[i][j]==D*K[i][j]+z*sum(M[i][r]*weights[r]*K[r][j] for r in range(m)))
print(f'RC-13: {N} exact checks PASS')
