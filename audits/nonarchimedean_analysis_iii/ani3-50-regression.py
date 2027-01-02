"""Finite models: lexicographic value groups, shifts, Puiseux, Hardy."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import gcd
import sympy as sp
rng=Random(350);checks=0
def check(x):
 global checks
 assert x
 checks+=1
# Exact finite group arithmetic and strict-ball X=Z action.
for m,n,p,q in product(range(-4,5),repeat=4):
 a=(m,n);b=(p,q);d=(m+p,n+q)
 check((a<b)==((a[0],a[1])<(b[0],b[1])))
 check((a<=b)==(d<=(2*p,2*q)))
 if a<=b:check(m<=p)
 check((d[0]-p,d[1]-q)==a)
 for s in (-2,0,2):
  check((m+p)+s==m+(p+s))
# Lexicographic shift c with values (0,n), cofinal threshold obstruction.
for n in range(1,1001):
 check((0,n)<(1,0))
 check((n,0)>(n-1,1000))
# Rank-two formal Laurent polynomials in c; finite recurrence/telescoping.
def add(a,b):
 z=a.copy()
 for e,v in b.items():z[e]=z.get(e,Q(0))+v
 return {e:v for e,v in z.items() if v}
def neg(a):return {e:-v for e,v in a.items()}
def shift(a,k):return {e+k:v for e,v in a.items()}
def sumseq(A):
 z={}
 for a in A:z=add(z,a)
 return z
def sample():
 return {e:v for e in rng.sample(range(-4,5),3) if (v:=Q(rng.randrange(-4,5)))}
for _ in range(1000):
 y=[sample() for n in range(7)]
 # force a vanishing weighted sum via the final coefficient
 y.append(neg(shift(sumseq(shift(a,-j) for j,a in enumerate(y)),len(y))))
 check(sumseq(shift(a,-j) for j,a in enumerate(y))=={})
 x=[]
 for j,a in enumerate(y):
  x.append(add(a,shift(x[-1],1)) if x else a)
  check(x[-1]==neg(sumseq(shift(y[k],j-k) for k in range(j+1,len(y)))))
  check(sumseq(shift(y[k],-k) for k in range(j+1))==shift(x[-1],-j))
 check(x[-1]=={})
 # reconstruct y from x
 for j,a in enumerate(x):
  check(y[j]==(add(a,neg(shift(x[j-1],1))) if j else a))
# Puiseux exponents, unbounded reduced denominators.
prev=Q(0)
for n in range(1,1000):
 y=Q(n)+Q(1,n+1);x=Q(n)+y
 check(x.denominator==n+1)
 check(gcd(2*n*(n+1)+1,n+1)==1)
 check(x>prev)
 check(y>=n)
 prev=x
# Euler parameter operator models: diagonal inverse, kernel/target condition.
for c in [Q(k,3) for k in range(-20,21)]:
 for n in range(-20,21):
  if n==c:check((n-c)==0)
  else:check((n-c)*(1/(Q(n)-c))==1)
# Hardy rational coefficient derivative and local pole obstruction.
z=sp.symbols('x')
for k in range(1,13):
 for c in range(-5,6):
  r=z**(-k)+2*z+1
  P=sp.expand((sp.diff(r,z)-c*r)*z**(k+1))
  check(P.subs(z,0)==-k)
for a,b,n,m in product(range(-2,3),range(-2,3),range(-2,3),range(-2,3)):
 # Leibniz on a(x)u^n and b(x)u^m, monomial coeff x^a/x^b
 f=z**a;g=z**b
 lhs=sp.diff(f*g,z)-(n+m)*f*g
 rhs=(sp.diff(f,z)-n*f)*g+f*(sp.diff(g,z)-m*g)
 check(sp.expand(lhs-rhs)==0)
# Exact annihilator of rational differential principal parts.
from math import factorial
for a in [Q(j,3) for j in range(-9,10)]:
    weights=[Q(0)]+[(-a)**(j-1)/factorial(j-1) for j in range(1,12)]
    for j in range(1,10):
        check(-j*weights[j+1]-a*weights[j]==0)
    for k in range(2,10):
        g=[Q(rng.randrange(-4,5)) for _ in range(k+1)]
        g[0]=0
        residual=sum(weights[j]*g[j] for j in range(1,k+1))
        for j in range(k,1,-1):
            b=-g[j]/(j-1)
            g[j]-=-(j-1)*b
            g[j-1]-=-a*b
        check(all(x==0 for x in g[2:]) and residual==g[1])
print(f"ANI3-50: {checks} exact assertions PASS")
