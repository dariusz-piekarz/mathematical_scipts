from fractions import Fraction as Q
from math import comb, factorial
from itertools import product
count=0
def check(x):
 global count
 assert x
 count+=1
# Exact recurrence associated to products of binomial denominators.
for a,b in product(range(-3,4),repeat=2):
 for p,q in product(range(1,4),repeat=2):
  d=[0]*(p+q+1)
  for i,j in product(range(p+1),range(q+1)):
   d[i+j]+=comb(p,i)*(-a)**i*comb(q,j)*(-b)**j
  c=[sum(comb(k+p-1,p-1)*a**k*comb(n-k+q-1,q-1)*b**(n-k) for k in range(n+1)) for n in range(25)]
  for n in range(25):
   check(sum(d[j]*c[n-j] for j in range(min(n,p+q)+1))==(n==0))
# Binomial model recurrence and exact finite polynomial exception.
for u in range(-10,11):
 for v in range(1,7):
  beta=Q(u,v)
  a=Q(1)
  for n in range(1,31):
   a*= (beta+n-1)/n
   check(a==__import__('functools').reduce(lambda r,k:r*(beta+k),range(n),Q(1))/factorial(n))
   if beta.denominator==1 and beta<=0:
    check(a==((-1)**n*comb(-int(beta),n) if n<=-beta else 0))
# Catalan transfer and exact recurrence.
c=[1]; a=Q(1)
for n in range(100):
 if n>0: c.append(sum(c[k]*c[n-1-k] for k in range(n)))
 a*= (Q(-1,2)+n)/(n+1)
 check(c[n]==-Q(4**(n+1),2)*a)
 check(c[n]==comb(2*n,n)//(n+1))
# Log model, analytic multiplier polynomial and finite convolution.
for g in product(range(-2,3),repeat=3):
 for n in range(3,30):
  direct=sum(Q(g[k],n-k) for k in range(3))
  h=[-g[1]-g[2],-g[2]]
  rhs=Q(sum(g),n)-sum(Q(h[k],(n-k)*(n-k-1)) for k in range(2))
  check(direct==rhs)
# Lower bound for |1+t e^(i theta)| and inner arc logarithmic bound.
for k in range(1,20):
 for j in range(1,20):
  t=Q(k,10); u=Q(j,20)
  check(1+2*t*u+t*t>=(1+t*u)**2)
for n in range(2,500):
 check(Q(n+1,n-1)<=3)
print(f'ASY-06: {count} exact assertions PASS')
