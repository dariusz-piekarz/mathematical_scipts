from fractions import Fraction as F
from itertools import product
from math import gcd
checks=0
def check(x):
 global checks
 assert x
 checks+=1
# Simulated Hahn-ball coefficient consistency from arbitrary nested truncations.
G=[F(j,3) for j in range(-4,7)]
for xs in product((0,1),repeat=len(G)):
 y=dict(zip(G,xs));chosen=[]
 for i,r in enumerate(G):
  # centers may differ on unconstrained part
  a={g:(y[g] if g<r else (i+j)%3) for j,g in enumerate(G)}
  chosen.append((r,a))
 x={g:next((a[g] for r,a in chosen if g<r),0) for g in G}
 for r,a in chosen:
  check(all(a[g]==x[g] for g in G if g<r))
# Laurent series split by residues of the exponent, including negative values.
for e in range(1,21):
 for m in range(-30,31):
  j=m%e; q=(m-j)//e
  check(m==e*q+j and 0<=j<e)
 for coeffs in product((-1,0,1),repeat=5):
  orig={i-2:c for i,c in enumerate(coeffs) if c}
  rows=[{} for _ in range(e)]
  for i,c in orig.items():
   r=i%e;q=(i-r)//e;rows[r][q]=c
  rebuilt={e*q+r:c for r,row in enumerate(rows) for q,c in row.items()}
  check(rebuilt==orig)
# Frobenius telescoping for finite approximants to the Artin--Schreier root.
for p in (2,3,5,7,11,13):
 for N in range(1,21):
  x={-F(1,p**j):1 for j in range(1,N+1)}
  out={}
  for g,c in x.items():
   out[p*g]=(out.get(p*g,0)+pow(c,p,p))%p
   out[g]=(out.get(g,0)-c)%p
  out={a:b for a,b in out.items() if b}
  check(out=={F(-1):1,-F(1,p**N):p-1})
for j in range(2,1000):
 g=F(j)+F(1,j)
 check(g.denominator==j)
 check(g<F(j+1)+F(1,j+1))
print(checks,'exact checks PASS')
