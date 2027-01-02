from fractions import Fraction as F
from math import gcd, ceil
checks=0
def check(x):
 global checks
 assert x
 checks+=1
def mul(a,b,N):
 c=[F(0)]*(N+1)
 for i,x in enumerate(a):
  if i>N: break
  for j,y in enumerate(b[:N-i+1]):
   c[i+j]+=x*y
 return c
def compose(a,b,N):
 c=[F(0)]*(N+1)
 for x in reversed(a):
  c=mul(c,b,N);c[0]+=x
 return c
def vp(n,p):
 if not n:return 999
 s=0
 while n%p==0:s+=1;n//=p
 return s
for p in (2,3,5,7):
 N=18
 f=[F(0)]*(p+1);f[1]=p;f[p]=1
 end={}
 for a in range(-4,6):
  h=[F(0)]*(N+1);h[1]=a
  for d in range(2,N+1):
   D=compose(f,h,d)[d]-compose(h,f,d)[d]
   h[d]=-D/F(p-p**d)
   check(vp(h[d].denominator,p)==0)
  check(compose(f,h,N)==compose(h,f,N))
  end[a]=h
 for a in range(-2,3):
  for b in range(-2,3):
   check(compose(end[a],end[b],N)==end[a*b])
 for n in range(1,4):
  old=[F(0),F(1)]
  for i in range(n-1):old=compose(f,old,p**(i+1))
  d=(p-1)*p**(n-1)
  P=[F(1)]
  for _ in range(p-1):P=mul(P,old,d)
  P[0]+=p
  check(len(P)==d+1 and P[-1]==1 and P[0]==p)
  for c in P[:-1]:check(c.denominator==1 and c.numerator%p==0)
for q in (2,3,4,5,7,8,9,16,25):
 for n in range(1,8):
  D=(q-1)*q**(n-1)
  for s in range(1,n):
   lo=q**(s-1)-1;hi=q**s-1
   check(F(q**(n-s),D)*(hi-lo)==1)
   check(F(s-1)+F(q**(n-s),D)*(hi-lo)/2==F(2*s-1,2))
  if q in (2,3,5,7) and q**n<15000:
   units=[a for a in range(q**n) if gcd(a,q)==1]
   check(len(units)==D)
   for s in range(1,n+1):
    check(sum((a-1)%q**s==0 for a in units)==q**(n-s))
# Norm product identities in split finite-field groups (check polynomial arithmetic only).
for P in (7,13,17,19,31,37,41,61):
 for m in range(2,P):
  if (P-1)%m:continue
  mu=[x for x in range(1,P) if pow(x,m,P)==1]
  for d in range(1,m+1):
   if m%d:continue
   r=m//d
   mur={pow(x,d,P) for x in mu}
   check(len(mur)==r)
   for a in range(1,P):
    prod=1
    for x in mur:prod=prod*(1-x*pow(a,d,P))%P
    check(prod==(1-pow(a,m,P))%P)
    mud=[x for x in mu if pow(x,d,P)==1]
    prod=1
    for x in mud:prod=prod*(-x*a)%P
    check(prod==(-pow(a,d,P))%P)
print(checks,'exact checks PASS')
