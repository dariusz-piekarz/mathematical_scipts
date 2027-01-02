from itertools import product
from fractions import Fraction as F
import random
rng=random.Random(35)
checks=0
def check(x):
 global checks
 assert x
 checks+=1
# Exact Chevalley-Warning finite examples (prime fields; the proof treats any q).
for p in (2,3,5,7):
 for n in (3,4):
  pts=list(product(range(p),repeat=n))
  for _ in range(80):
   a=[rng.randrange(p) for _ in range(n)]
   b=[rng.randrange(p) for _ in range(n)]
   c=rng.randrange(p)
   count=sum((sum(a[i]*x[i]*x[i]+b[i]*x[i] for i in range(n))+c)%p==0 for x in pts)
   check(count%p==0)
  for _ in range(30):
   a=[rng.randrange(p) for _ in range(n)]
   b=[rng.randrange(p) for _ in range(n)]
   cc,dd=rng.randrange(p),rng.randrange(p)
   count=sum((sum(a[i]*x[i] for i in range(n))+cc)%p==0 and (sum(b[i]*x[i] for i in range(n))+dd)%p==0 for x in pts)
   check(count%p==0)
 # AS root partial exponents, uniform truncation.
 for N in range(1,80):
  x={-F(1,p**j):1 for j in range(1,N+1)}
  z={}
  for g,c in x.items():
   z[p*g]=(z.get(p*g,0)+c)%p;z[g]=(z.get(g,0)-c)%p
  z={g:c for g,c in z.items() if c}
  check(z=={F(-1):1,-F(1,p**N):p-1})
# variable/coefficient count in C2 proof
for d in range(1,20):
 N=d*d+1
 for mtarget in range(1,100):
  m=d*mtarget
  check(N*(m+1)>d*(d*m+mtarget))
# Exponent independence examples in valuation proof.
for e in product(range(5),repeat=3):
 for f in product(range(5),repeat=3):
  if e!=f:check(tuple(a-b for a,b in zip(e,f))!=(0,0,0))
# Finite-extension basis in Q((t)) subset Q(sqrt(2))((s)), t=s**e.
# Coefficients in Q(sqrt(2)) are pairs, so all arithmetic is exact.
for e in range(1,9):
 for _ in range(120):
  coeff={}
  expected=[]
  for i in range(e):
   for j in (0,1):
    series={m:rng.randrange(-3,4) for m in range(-4,5)}
    series={m:a for m,a in series.items() if a}
    for m,a in series.items():
     h=e*m+i
     pair=list(coeff.get(h,(0,0)))
     pair[j]+=a
     coeff[h]=tuple(pair)
    if series:
     expected.append(e*min(series)+i)
  coeff={h:z for h,z in coeff.items() if z!=(0,0)}
  if expected:
   check(bool(coeff))
   check(min(coeff)==min(expected))
  else:
   check(not coeff)
  for h,(a,b) in coeff.items():
   check(a*a-2*b*b!=0)
# Exact products in the same model: valuations add and leading residues multiply.
for _ in range(480):
 a={i:(rng.randrange(-2,3),rng.randrange(-2,3)) for i in range(-5,6)}
 b={i:(rng.randrange(-2,3),rng.randrange(-2,3)) for i in range(-5,6)}
 a={i:z for i,z in a.items() if z!=(0,0)}
 b={i:z for i,z in b.items() if z!=(0,0)}
 if not a or not b: continue
 c={}
 for i,(u,v) in a.items():
  for j,(r,s) in b.items():
   x,y=c.get(i+j,(0,0))
   c[i+j]=(x+u*r+2*v*s,y+u*s+v*r)
 c={i:z for i,z in c.items() if z!=(0,0)}
 check(min(c)==min(a)+min(b))
 u,v=a[min(a)];r,s=b[min(b)]
 check(c[min(c)]==(u*r+2*v*s,u*s+v*r))
print(checks,'exact checks PASS')
