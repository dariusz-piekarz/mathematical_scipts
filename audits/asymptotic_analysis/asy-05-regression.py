"""Finite exact Bernoulli and Euler-Maclaurin regression models."""
from fractions import Fraction as Q
from math import comb,factorial
from itertools import product
from random import Random
rng=Random(405);checks=0
def check(x):
 global checks
 assert x
 checks+=1
# Exact Bernoulli recurrence and parity.
b=[Q(1)]
for n in range(1,21):
 b.append(-sum(Q(comb(n+1,k))*b[k] for k in range(n))/Q(n+1))
check(b[1:7]==[Q(-1,2),Q(1,6),Q(0),Q(-1,30),Q(0),Q(1,42)])
for j in range(1,21):
 P=[Q(comb(j,k))*b[j-k] for k in range(j+1)]
 check(sum(P[k]/(k+1) for k in range(j+1))==0)
 if j>=2:check(sum(P)==b[j])
 if j>=3 and j%2:check(b[j]==0)
 if j%2==0:check(b[j]*(-1)**(j//2+1)>0)
def dp(coeff,k):
 for _ in range(k):
  coeff=[i*coeff[i] for i in range(1,len(coeff))]
 return coeff
def val(A,x):return sum(c*x**i for i,c in enumerate(A))
def integral(A,a,z):return sum(c*Q(z**(k+1)-a**(k+1),k+1) for k,c in enumerate(A))
# EM exact on finite polynomial model when enough derivatives vanish.
for _ in range(3000):
 d=rng.randrange(0,12);A=[Q(rng.randrange(-4,5),rng.randrange(1,7)) for j in range(d+1)]
 a=rng.randrange(-4,5);z=a+rng.randrange(1,14);m=(d+2)//2+1
 exact=sum(val(A,i) for i in range(a,z+1))
 calc=integral(A,a,z)+(val(A,a)+val(A,z))/2
 for j in range(1,m+1):
  D=dp(A,2*j-1)
  calc+=b[2*j]*(val(D,z)-val(D,a))/factorial(2*j)
 check(calc==exact)
# Integer powers of closed-form next-term constants from J_{m,p}.
for m,p in product(range(1,8),range(2,15)):
 C=Q(2*factorial(2*m)*p,factorial(2*m+2))
 check(C==Q(2*p,(2*m+1)*(2*m+2)))
 # LogGamma / harmonic coefficients and pattern
 check(Q(b[2*m+2],(2*m+2)*(2*m+1))*(-1)**m>0)
 check(-Q(b[2*m+2],2*m+2)*(-1)**(m+1)>0)
def poch(s,j):
 p=Q(1)
 for n in range(j):p*=s+n
 return p
for m,s in product(range(1,8),[Q(3,2),Q(2),Q(5),Q(9,4)]):
 c=poch(s,2*m)/factorial(2*m)*(s+2*m)*abs(b[2*m+2])/((2*m+1)*(2*m+2))
 check(c==abs(b[2*m+2])*poch(s,2*m+1)/factorial(2*m+2))
# Exact exponential series recurrence; compare finite polynomial multiplication
c=[Q(0)]*13
for j in range(1,7):c[2*j-1]=b[2*j]/(2*j*(2*j-1))
d=[Q(1)]
for n in range(1,13):d.append(sum(j*c[j]*d[n-j] for j in range(1,n+1))/n)
check(d[:4]==[Q(1),Q(1,12),Q(1,288),Q(-139,51840)])
def mul(a,b,N=12):
 t=[Q(0)]*(N+1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):
   if i+j<=N:t[i+j]+=x*y
 return t
powA=[Q(1)]+[Q(0)]*12;ex=powA.copy()
for j in range(1,13):
 powA=mul(powA,c)
 ex=[a+x/factorial(j) for a,x in zip(ex,powA)]
 check(powA[:j]==[0]*j)
check(ex==d)
# Binomial logarithm and exponentiated coefficients.
l1=c[1]/2-2*c[1];l3=c[3]/8-2*c[3]
check(l1==Q(-1,8) and l3==Q(1,192))
check(l1*l1/2==Q(1,128));check(l3+l1**3/6==Q(5,1024))
# Rational logarithm enclosures: log r = 2 sum z^(2k+1)/(2k+1).
# Reduction n to r in [1,2) keeps z <=1/3 and gives explicit tail.
def log_small(r,M=32):
 z=Q(r-1,r+1)
 low=2*sum(z**(2*k+1)/(2*k+1) for k in range(M))
 err=2*z**(2*M+1)/((2*M+1)*(1-z*z))
 return low,low+err
l2,u2=log_small(Q(2))
def logint(n):
 k=0;r=Q(n)
 while r>=2:r/=2;k+=1
 lo,hi=log_small(r)
 return lo+k*l2,hi+k*u2
# Independent rational intervals for Euler constant from H_n.
H=Q(0);gamma=[]
for n in range(1,31):
 H+=Q(1,n);lo,hi=logint(n)
 for m in range(1,7):
  G=H-Q(1,2*n)+sum(b[2*j]/(2*j*n**(2*j)) for j in range(1,m+1))
  bound=abs(b[2*m+2])/(Q(2*m+2)*n**(2*m+2))
  # H = log n + gamma + displayed correction + signed remainder
  if m%2:gamma.append((G-hi-bound,G-lo))
  else:gamma.append((G-hi,G-lo+bound))
check(max(a for a,z in gamma)<min(z for a,z in gamma))
for _ in range(300):
 a,z=rng.choice(gamma);c,d=rng.choice(gamma);check(max(a,c)<min(z,d))
# Independent rational enclosures for log(sqrt(2*pi)) using log(n!).
lFact=uFact=Q(0);const=[]
for n in range(1,31):
 lo,hi=logint(n);lFact+=lo;uFact+=hi
 # log Gamma(n+1) leading (n+1/2)log n - n + C + ...
 for m in range(1,7):
  corr=sum(b[2*j]/(2*j*(2*j-1)*n**(2*j-1)) for j in range(1,m+1))
  low=lFact-(n+Q(1,2))*hi+n-corr;high=uFact-(n+Q(1,2))*lo+n-corr
  bound=abs(b[2*m+2])/(Q((2*m+2)*(2*m+1))*n**(2*m+1))
  if m%2:const.append((low,high+bound))
  else:const.append((low-bound,high))
check(max(a for a,z in const)<min(z for a,z in const))
for _ in range(300):
 a,z=rng.choice(const);c,d=rng.choice(const);check(max(a,c)<min(z,d))
print(f"ASY-05: {checks} exact assertions PASS")
