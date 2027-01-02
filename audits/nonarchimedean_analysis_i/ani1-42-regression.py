"""Finite exact regressions; analytic claims proved in ANI1-42."""
from fractions import Fraction as Q
from itertools import product
from math import comb,factorial
from random import Random
n=0
def check(ok):
 global n
 assert ok
 n+=1
# Exact scalar majorants and mixed Taylor identities.
for a,b,i,j in product(range(9),range(9),range(5),range(5)):
 if i<=a and j<=b:
  for c,e in [(Q(0),Q(1,3)),(Q(1,2),Q(1,4)),(Q(3,5),Q(0))]:
   s=c+e+1;u=e+Q(1,2)
   lhs=comb(a,i)*comb(b,j)*c**(a-i)*e**(b-j)*(s-c)**i*(u-e)**j
   check(lhs<=s**a*u**b)
# Coefficient identity for mixed derivatives and changed centre.
for a,b in product(range(12),repeat=2):
 for i,j in product(range(a+1),range(b+1)):
  for k,l in [(0,0),(1,0),(0,1),(2,2)]:
   if i+k<=a and j+l<=b:
    lhs=Q(factorial(a),factorial(a-i))*Q(factorial(b),factorial(b-j))*comb(a-i,k)*comb(b-j,l)
    rhs=comb(a,i+k)*comb(b,j+l)*Q(factorial(i+k),factorial(k))*Q(factorial(j+l),factorial(l))
    check(lhs==rhs)
# Finite exact Taylor expansion of a two-variable polynomial.
rng=Random(142)
for _ in range(600):
 coeff={(i,j):Q(rng.randint(-4,4),rng.randint(1,6)) for i,j in product(range(4),repeat=2)}
 c,e,h,k=(Q(rng.randint(-4,4),rng.randint(1,6)) for i in range(4))
 lhs=sum((a*(c+h)**i*(e+k)**j for (i,j),a in coeff.items()),Q(0))
 rhs=Q(0)
 for u,v in product(range(4),repeat=2):
  d=sum((a*comb(i,u)*comb(j,v)*c**(i-u)*e**(j-v) for (i,j),a in coeff.items() if i>=u and j>=v),Q(0))
  rhs+=d*h**u*k**v
 check(lhs==rhs)
# Supports: finitely many positive contributions below a fixed threshold.
for q,mi,de in product(range(-5,9),range(-5,5),range(1,5)):
 delta=Q(de,3)
 for m in range(1,30):
  if Q(m)*delta>q-mi:check(mi+m*delta>q)
# A single common left-finite support cannot contain the nonregular example.
s={1-Q(1,2**j) for j in range(1,60)}
check(len(s)==59 and all(q<1 for q in s))
# Formal nonlinear Picard in Q[[X]] mod X^N.
N=14
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,c):return [c*x for x in a]
def mul(a,b):return [sum((a[k]*b[j-k] for k in range(j+1)),Q(0)) for j in range(N)]
def J(a):return [Q(0)]+[a[k]/Q(k+1) for k in range(N-1)]
X=[Q(0),Q(1)]+[Q(0)]*(N-2)
def const(c):return [Q(c)]+[Q(0)]*(N-1)
def fixed(f,y0):
 y=const(y0)
 for _ in range(N):y=add(const(y0),J(f(y)))
 check(y==add(const(y0),J(f(y))))
 dy=[(k+1)*y[k+1] for k in range(N-1)]
 check(dy==f(y)[:-1])
 return y
for b in range(-10,11):
 y=fixed(lambda y:mul(y,y),b)
 check(y==[Q(b)**(k+1) for k in range(N)])
for _ in range(130):
 a,b,c,d,e=(Q(rng.randint(-3,3)) for j in range(5))
 f=lambda y:add(add(const(a),scale(X,b)),add(scale(mul(y,y),c),scale(mul(X,y),d)))
 y=fixed(f,e)
 W=[Q(rng.randint(-3,3)) for j in range(N)]
 order=lambda a:next((j for j,x in enumerate(a) if x),N)
 sub=lambda a,b:add(a,scale(b,-1))
 residual=sub(W,add(const(e),J(f(W))))
 check(order(residual)==order(sub(W,y)))
# Coupled system x'=xy, y'=y² with exact initial values.
for a,b in product(range(-5,6),repeat=2):
 x=const(a);y=const(b)
 for _ in range(N):x,y=add(const(a),J(mul(x,y))),add(const(b),J(mul(y,y)))
 check(x==[Q(a)*Q(b)**k for k in range(N)])
 check(y==[Q(b)**(k+1) for k in range(N)])
print(f'{n} exact assertions PASS')
