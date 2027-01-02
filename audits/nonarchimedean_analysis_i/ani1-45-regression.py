"""Finite exact regressions; completion statements proved in ANI1-45."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import factorial
n=0
def check(ok):
 global n
 assert ok
 n+=1
def clean(a):return {k:v for k,v in a.items() if v}
def add(a,b):
 c=dict(a)
 for k,v in b.items():c[k]=c.get(k,0)+v
 return clean(c)
def mul(a,b):
 c={}
 for k,x in a.items():
  for l,y in b.items():c[k+l]=c.get(k+l,0)+x*y
 return clean(c)
def neg(a):return {k:-v for k,v in a.items()}
def D(a):return clean({k+1:-k*v for k,v in a.items()})
rng=Random(145)
for _ in range(600):
 a=clean({k:Q(rng.randint(-6,6),rng.randint(1,7)) for k in rng.sample(range(-10,15),9)})
 b=clean({k:Q(rng.randint(-6,6),rng.randint(1,7)) for k in rng.sample(range(-10,15),9)})
 check(D(add(a,b))==add(D(a),D(b)))
 check(D(mul(a,b))==add(mul(D(a),b),mul(a,D(b))))
 if a and D(a):check(min(D(a))>=min(a)+1)
 for N in range(-10,15):
  trunc={k:v for k,v in a.items() if k<=N}
  err=add(a,neg(trunc))
  check(not err or min(err)>N)
  check(not D(err) or min(D(err))>N+1)
# Factorial sequence and normalized hypothetical recurrence.
for k in range(10,100):
 for j in range(1,9):
  check(Q(factorial(k-j),factorial(k))==1/Q(__import__('math').prod(range(k-j+1,k+1))))
  check(Q(factorial(k-j),factorial(k))<=Q(1,k))
for x in range(1,30):
 for k in range(2*x,2*x+20):check(Q(k+1,x)>2)
# Composite valuation: bivariate monomials t^k u^m, t=1/x.
def Dr(a):
 out={}
 for (m,k),v in a.items():
  out=add(out,clean({(m,k+1):-k*v,(m,k):-m*v}))
 return out
def mul2(a,b):
 c={}
 for (m,k),x in a.items():
  for (p,l),y in b.items():
   e=(m+p,k+l);c[e]=c.get(e,0)+x*y
 return clean(c)
for _ in range(500):
 a=clean({z:Q(rng.randint(-5,5),rng.randint(1,6)) for z in rng.sample(list(product(range(-5,6),repeat=2)),15)})
 b=clean({z:Q(rng.randint(-5,5),rng.randint(1,6)) for z in rng.sample(list(product(range(-5,6),repeat=2)),15)})
 check(Dr(mul2(a,b))==add(mul2(Dr(a),b),mul2(a,Dr(b))))
 if a and Dr(a):check(min(Dr(a))>=min(a) or min(Dr(a))[0]>=min(a)[0])
 for N in range(-5,6):
  err={z:v for z,v in a.items() if z[0]>N}
  check(not Dr(err) or min(Dr(err))[0]>N)
# No nonzero nonconstant monomial lies in the constant field.
for m,k in product(range(-20,21),repeat=2):
 a={(m,k):Q(1)}
 d=Dr(a)
 check((not d)==(m==0 and k==0))
 if m:check(min(d)==(m,k))
 elif k:check(min(d)==(m,k+1))
# Lex cofinal and strictly positive lower coordinate noncofinal.
for a,b in product(range(-15,16),repeat=2):
 check((max(1,a+1),0)>(a,b))
 check((0,max(1,b+1))<(1,0))
# Reverse lex rank-infinite finite-support model.
def key(s):return tuple(reversed(s))
for m in range(30):
 e=tuple(int(j==m+1) for j in range(32))
 for _ in range(100):
  a=tuple(rng.randint(-30,30) if j<=m else 0 for j in range(32))
  check(key(e)>key(a))
  check(key(e)>key(tuple(1000*x for x in a)))
print(f"ANI1-45: {n} exact assertions PASS")
