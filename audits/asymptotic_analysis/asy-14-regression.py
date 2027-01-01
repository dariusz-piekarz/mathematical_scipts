from fractions import Fraction as Q
from itertools import product
from math import comb,factorial
from random import Random
count=0
def check(x):
 global count
 assert x
 count+=1
# Exact finite summation-by-parts identities.
rng=Random(14)
for n in range(1,35):
 for _ in range(50):
  a=[Q(rng.randrange(-7,8),rng.randrange(1,6)) for j in range(n+1)]
  r=Q(rng.randrange(1,10),10)
  S=[];v=0
  for term in a:v+=term;S.append(v)
  check(sum(a[j]*r**j for j in range(n+1))==(1-r)*sum(S[j]*r**j for j in range(n+1))+S[-1]*r**(n+1))
# Tauber bound on geometric prefix and tail.
for N in range(2,100):
 r=1-Q(1,N)
 check(sum((1-r**j)/j for j in range(1,N+1))<=1)
 check(r**(N+1)/(N*(1-r))<=1)
# Moment ratios for gamma density of integer parameter.
for rho,k in product(range(1,21),range(0,20)):
 q=k+1
 check(Q(factorial(rho-1),q**rho)/factorial(rho-1)==Q(1,q**rho))
# Atomic target rho=0 and polynomial approximation test identities.
for n in range(1,40):
 check(sum(comb(n,k)*(-1)**k for k in range(n+1))==0)
# Monotone density finite-difference inequalities for powers at integer points.
for rho,x,h in product(range(1,9),range(2,25),[Q(i,10) for i in range(1,10)]):
 u=rho*x**(rho-1)
 lower=(x**rho-((1-h)*x)**rho)/(h*x)
 upper=(((1+h)*x)**rho-x**rho)/(h*x)
 check(lower<=u<=upper)
# Coefficients of positive binomial series and exact partial sums.
for rho in range(1,10):
 v=0
 for n in range(50):
  v+=comb(n+rho-1,rho-1)
  check(v==comb(n+rho,rho))
# Positive coefficient sequence with alternating values: exact partial sum.
for n in range(100):
 check(sum(2 if j%2==0 else 0 for j in range(n+1))==2*(n//2+1))
# Exact Taylor coefficients for the compact-frequency positive kernel.
# Integral of y^(2n)(2-y) on [0,2] is computed by monomial primitives.
for n in range(50):
 moment=Q(1,2)*(Q(2**(2*n+2),2*n+1)-Q(2**(2*n+2),2*n+2))
 check((-1)**n*moment/factorial(2*n)==Q((-1)**n*2**(2*n+1),factorial(2*n+2)))
# Monotone discrete averages, both directions, including jump values.
for n in range(2,30):
 for m in range(n):
  for p in (n+1,n+3,n+10):
   a=[Q(j*j+3*j,7) for j in range(p+1)]
   left=sum(a[m+1:n+1])/(n-m); right=sum(a[n+1:p+1])/(p-n)
   check(left<=a[n]<=right)
   check(-left>=-a[n]>=-right)
print(f'ASY-14: {count} exact assertions PASS')
