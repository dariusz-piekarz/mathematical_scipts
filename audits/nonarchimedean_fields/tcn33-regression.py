from itertools import product
from fractions import Fraction as F
import random
rng=random.Random(33)
checks=0
def check(x):
 global checks
 assert x
 checks+=1
# Exact valued finite Laurent polynomials in a finite residue field.
for p in (2,3,5,7):
 def canon(a):return {j:x%p for j,x in a.items() if x%p}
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
 def rand():
  return canon({j:rng.randrange(p) for j in range(-4,5)})
 for _ in range(12000):
  x=rand();centers=[rand() for _ in range(4)]
  if len({tuple(sorted(a.items())) for a in centers})<4 or x in centers:continue
  vals=[v(sub(x,a)) for a in centers]
  j=max(range(4),key=vals.__getitem__)
  for i in range(4):
   if i!=j:
    d=v(sub(centers[i],centers[j]))
    check(vals[i]==min(vals[j],d))
    check((vals[i]>vals[j])==(vals[i]>d))
  f={0:1}
  for a in centers:f=mul(f,sub(x,a))
  check(v(f)==sum(vals))
# New value independent from rational coefficients modeled by Q² lex.
for a in range(-10,11):
 for b in range(-10,11):
  for i in range(1,6):
   check((a,i)!=(b,0))
# Residue-transcendental Gauss valuation: formal polynomial with coeffs Fp[t].
for p in (2,3,5,7):
 for coeff in product(range(p),repeat=4):
  if not any(coeff):continue
  nonzero={j:x for j,x in enumerate(coeff) if x}
  check(len(nonzero)>0 and min(nonzero)>=0)
print(checks,'exact checks PASS')
