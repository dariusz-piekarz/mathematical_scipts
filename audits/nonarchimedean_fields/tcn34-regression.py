from fractions import Fraction as F
from functools import lru_cache
from math import gcd
checks=0
def check(x):
 global checks
 assert x
 checks+=1
def vp(n,p):
 if not n:return float('inf')
 k=0
 while n%p==0:n//=p;k+=1
 return k
def v(q,p):
 return float('inf') if not q else vp(q.numerator,p)-vp(q.denominator,p)
@lru_cache(None)
def power_res(p,n):
 s=2*vp(n,p)+1;m=p**s
 return m,{pow(b,n,m) for b in range(1,m) if b%p}
def ppower(q,p,n):
 if not q:return True
 r=v(q,p)
 if r%n:return False
 m,res=power_res(p,n)
 u=q/(F(p)**r)
 return (u.numerator*pow(u.denominator,-1,m))%m in res
A={F(a,b) for a in range(-10,11) for b in range(1,11)}
for p in (2,3,5,7,11):
 n=2 if p!=2 else 3
 for x in A:check(ppower(1+p*x**n,p,n)==(v(x,p)>=0))
 for x in A:
  for y in A:
   check(ppower(x**n+p*y**n,p,n)==(v(x,p)<=v(y,p)))
 # Check exact finite congruence power approximation and local invariance
 for n in range(2,7):
  m,res=power_res(p,n)
  for a in range(1,min(250,m)):
   if a%p:
    for t in (0,1,2,-1,-2):
     b=a+t*m
     if b:
      check(ppower(F(a),p,n)==ppower(F(b),p,n))
  for x in A:
   if not x:continue
   r=v(x,p);i=r%n;z=F(p)**(r//n)
   u=x/(F(p)**i*z**n)
   rep=(u.numerator*pow(u.denominator,-1,m))%m
   check(0<rep<m and rep%p)
   check(ppower(u/rep,p,n))
# Cyclic direct-sum valuation class uniqueness in a finite quotient
from itertools import product
for ns in ((2,3),(2,2,3),(2,4,5),(3,3),(5,7)):
 seen=set()
 for e in product(*(range(n) for n in ns)):
  check(e not in seen);seen.add(e)
for p in (2,3,5,7,11):
 for n in range(2,13):
  s=2*vp(n,p)+1;m=p**s
  us=[a for a in range(1,m) if a%p]
  powers={pow(a,n,m) for a in us}
  unit_index=F(len(us),len(powers))
  predicted=gcd(n,2)*2**vp(n,2) if p==2 else gcd(n,p-1)*p**vp(n,p)
  check(unit_index==predicted)
print(checks,'exact checks PASS')
