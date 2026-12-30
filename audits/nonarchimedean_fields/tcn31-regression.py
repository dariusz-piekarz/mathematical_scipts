from fractions import Fraction as F
from itertools import product
from math import lcm, factorial
checks=0
def check(x):
 global checks
 assert x
 checks+=1
# Exact finite truncations of left-finite support with unbounded denominators.
S=[F(j)+F(1,j) for j in range(2,401)]
for n in range(1,402):
 cut=[q for q in S if q<=n];tail=[q for q in S if q>n]
 den=lcm(*(q.denominator for q in cut))
 check(all((den*q).denominator==1 for q in cut))
 check(not tail or min(tail)>n)
# Finite-series order, products and residue coefficient for nonnegative support.
G=[F(-1),F(-1,2),F(0),F(1,3),F(1)]
def make(c):return {g:a for g,a in zip(G,c) if a}
def mult(a,b):
 z={}
 for g,x in a.items():
  for h,y in b.items():z[g+h]=z.get(g+h,0)+x*y
 return {g:x for g,x in z.items() if x}
rows=[make(c) for c in product((-1,0,1),repeat=len(G)) if any(c)]
for a in rows:
 for b in rows:
  p=mult(a,b)
  check(min(p)==min(a)+min(b))
  check(p[min(p)]==a[min(a)]*b[min(b)])
  if min(a)>=0 and min(b)>=0:check(p.get(F(0),0)==a.get(F(0),0)*b.get(F(0),0))
# exact valuations of partial negative-exponent sums in Hahn
for n in range(1,100):
 for m in range(n+1,101):
  check(min(-F(1,j) for j in range(n+1,m+1))==-F(1,n+1))
# lacunary witness: each sufficiently long predecessor window is zero.
facts={factorial(j) for j in range(2,15)}
for d in range(1,200):
 for j in range(3,14):
  n=factorial(j)
  if n-factorial(j-1)>d:check(n in facts and all(n-r not in facts for r in range(1,d+1)))
print(checks,'exact checks PASS')
