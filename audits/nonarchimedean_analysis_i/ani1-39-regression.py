"""Finite exact regressions; analytic statements are proved in source."""
from fractions import Fraction as Q
from math import gcd,lcm,comb
from itertools import product
from random import Random
n=0
def check(x):
 global n
 assert x
 n+=1
# Exact common-stage arithmetic.
from math import gcd
for N,M in product(range(1,21),repeat=2):
 J=lcm(N,M);D=gcd(N,M)
 for a in range(-J,J+1):
  d=Q(a,J).denominator
  check((N%d==0 and M%d==0)==(D%d==0))

for N,M in product(range(1,13),repeat=2):
 J=lcm(N,M)
 for a,b in product(range(-7,8),repeat=2):
  x,y=Q(a,N),Q(b,M)
  check((x+y).denominator==1 or J%(x+y).denominator==0)
  check(J%min(x,y).denominator==0)
# Truncated Laurent-series arithmetic (nonnegative exponents used here).
def add(a,b,p=0):
 c=a.copy()
 for e,x in b.items(): c[e]=c.get(e,0)+x
 if p:c={e:x%p for e,x in c.items()}
 return {e:x for e,x in c.items() if x}
def neg(a,p=0):return add({}, {e:-x for e,x in a.items()},p)
def mul(a,b,cut,p=0):
 c={}
 for e,x in a.items():
  for f,y in b.items():
   if e+f<cut:c[e+f]=c.get(e+f,0)+x*y
 return add({},c,p)
def power(a,k,cut,p=0):
 c={0:1}
 for _ in range(k):c=mul(c,a,cut,p)
 return c
def v(a):return min(a) if a else float('inf')
rng=Random(139)
cut=40
for _ in range(2500):
 a,b,c,d=({e:rng.randint(-2,2) for e in rng.sample(range(0,8),5)} for j in range(4))
 a,b,c,d=(add({},x) for x in (a,b,c,d))
 for i,j in [(1,0),(0,1),(2,1),(1,3),(4,2)]:
  f=mul(power(a,i,cut),power(b,j,cut),cut)
  g=mul(power(c,i,cut),power(d,j,cut),cut)
  vv=min(v(add(a,neg(c))),v(add(b,neg(d))))
  check(v(add(f,neg(g)))>=min(vv,cut))
# Nonlinear inverse normalized at radius 1 over Q[[t^(1/J)]:
# (x+t^a y^2, y+t^a xy) = (u,v); exact Picard residual.
for A,U,V in product(range(1,6),range(0,7),range(0,7)):
 h={A:1};u={U:1};v0={V:1}; x={};y={}
 for it in range(cut+1):
  nx=add(u,neg(mul(h,power(y,2,cut),cut)))
  ny=add(v0,neg(mul(h,mul(x,y,cut),cut)))
  if it:check(min(v(add(nx,neg(x))),v(add(ny,neg(y))))>=min(it,cut))
  x,y=nx,ny
 check(add(x,mul(h,power(y,2,cut),cut))==u)
 check(add(y,mul(h,mul(x,y,cut),cut))==v0)
# Exact implicit stage example: x=t^(2/6), coefficient t^(3/6).
for s in range(3,60):
 g={2+5*j:(-1)**j for j in range(s) if 2+5*j<s}
 check(mul(g,{0:1,5:1},s)=={2:1})
 if s>7:check(lcm(*(Q(e,6).denominator for e in g))==6)
# Multi-index Hasse and Frobenius identities in finite characteristic.
for p in (2,3,5,7,11):
 for i,j,a,b,h,k in product(range(5),range(4),range(3),range(3),range(3),range(3)):
  lhs=pow(a+h,i,p)*pow(b+k,j,p)%p
  rhs=sum(comb(i,r)*comb(j,s)*pow(a,i-r,p)*pow(b,j-s,p)*pow(h,r,p)*pow(k,s,p)
          for r in range(i+1) for s in range(j+1))%p
  check(lhs==rhs)
 for _ in range(150):
  a=add({}, {e:rng.randint(-p,p) for e in rng.sample(range(8),4)},p)
  b=add({}, {e:rng.randint(-p,p) for e in rng.sample(range(8),4)},p)
  cutp=8*p+1
  ap=power(a,p,cutp,p);bp=power(b,p,cutp,p)
  check(ap=={e*p:x for e,x in a.items()})
  check(power(add(a,neg(b,p),p),p,cutp,p)==add(ap,neg(bp,p),p))
  if a!=b:check(v(add(ap,neg(bp,p),p))==p*v(add(a,neg(b,p),p)))
print(f'{n} exact assertions PASS')
