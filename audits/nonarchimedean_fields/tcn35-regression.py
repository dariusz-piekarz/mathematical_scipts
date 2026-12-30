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
print(checks,'exact checks PASS')
