from fractions import Fraction as Q
from math import comb, factorial
from itertools import product
from random import Random
count=0
def check(x):
 global count
 assert x
 count+=1
# Exact moment polynomials in y=log x for symbolic Gamma jets.
rng=Random(7)
for m in range(13):
 for _ in range(100):
  jets=[Q(rng.randrange(-7,8),rng.randrange(1,8)) for j in range(m+1)]
  y=Q(rng.randrange(-6,7),rng.randrange(1,8))
  direct=sum(comb(m,j)*(-y)**(m-j)*jets[j] for j in range(m+1))
  poly=[Q(1)]
  for i in range(m):
   nxt=[Q(0)]*(len(poly)+1)
   for k,v in enumerate(poly):
    nxt[k]-=y*v; nxt[k+1]+=v
   poly=nxt
  check(direct==sum(jets[j]*poly[j] for j in range(m+1)))
# Integer moments: integration-by-parts polynomial for upper incomplete Gamma.
# d/dx (e^-x P(x)) = -e^-x x^(n-1).
for n in range(1,40):
 p=[Q(factorial(n-1),factorial(k)) for k in range(n)]
 for k in range(n):
  deriv=(k+1)*p[k+1] if k+1<n else 0
  check(deriv-p[k]==(-1 if k==n-1 else 0))
 check(p[0]==factorial(n-1))
# Log model estimate using 1+|log t| factor and triangle inequality.
for m,l in product(range(-20,21),range(0,21)):
 check(1+abs(m-l)<=(1+abs(m))*(1+l))
# Nonlinear substitution powers: u=t^p and f=t^j.
for p in range(1,20):
 for j in range(0,30):
  a=Q(j+1,p)
  check(a*p-1==j)
  check(Q(1,p)/a==Q(1,j+1))
# For a=x, t rational the AM-GM square certificate for flat remainder:
# (xt/2+a/t)^2 >= 2ax.
for x,a,t in product(range(1,11),range(1,9),[Q(i,12) for i in range(1,13)]):
 left=Q(x,2)*t+Q(a)/t
 check(left**2-2*a*x==(Q(x,2)*t-Q(a)/t)**2)
# Potter dominance power comparison for integer eta and rational u.
for u in [Q(i,j) for i,j in product(range(1,12),repeat=2)]:
 for eta in range(1,9):
  check(max(u**eta,u**(-eta))>=1)
print(f'ASY-07: {count} exact assertions PASS')
