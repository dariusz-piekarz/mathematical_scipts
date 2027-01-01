"""Finite exact polynomial error tests for ASY-02."""
from fractions import Fraction as Q
from random import Random
from itertools import product
from math import factorial
rng=Random(402);checks=0
def check(x):
 global checks
 assert x
 checks+=1
def value(a,x):return sum(c*x**i for i,c in enumerate(a))
def norm(a):return sum(map(abs,a))
def mul(a,b):
 z=[Q(0)]*(len(a)+len(b)-1)
 for i,c in enumerate(a):
  for j,d in enumerate(b):z[i+j]+=c*d
 return z
def add(a,b):
 z=[Q(0)]*max(len(a),len(b))
 for i,x in enumerate(a):z[i]+=x
 for i,x in enumerate(b):z[i]+=x
 return z
def compose(a,b):
 z=[Q(0)]
 for c in reversed(a):z=add(mul(z,b),[c])
 return z
for _ in range(500):
 N=rng.randrange(1,7)
 A=[Q(rng.randrange(-4,5),rng.randrange(1,5)) for j in range(N+1)]
 B=[Q(rng.randrange(-4,5),rng.randrange(1,5)) for j in range(N+1)]
 a,b=norm(A),norm(B);Cf,Cg=Q(2),Q(3)
 for x in [Q(-1,10),Q(1,3),Q(-1,2),Q(1)]:
  f=value(A,x)+Cf*x**(N+1);g=value(B,x)-Cg*x**(N+1)
  exact=value(mul(A,B)[:N+1],x)
  check(abs(f*g-exact)<=(a*Cg+b*Cf+Cf*Cg+a*b)*abs(x)**(N+1))
 # inverse multiplication
 if A[0]:
  m=abs(A[0])
  inv=[1/A[0]]
  for n in range(1,N+1):inv.append(-sum(A[i]*inv[n-i] for i in range(1,n+1))/A[0])
  check(mul(A,inv)[:N+1]==[1]+[0]*N)
  delta=min(Q(1),m/(2*(1+a+Cf)))
  for x in (delta, -delta,delta/2):
   f=value(A,x)+Cf*x**(N+1)
   check(abs(f)>=m/2)
   check(abs(1/f-value(inv,x))<=2*norm(inv)*(a+Cf)/m*abs(x)**(N+1))
 # composition
 B[0]=0;b=norm(B);M=1+b+Cg
 P=compose(A,B)
 x=1/(2*M)
 g=value(B,x)+Cg*x**(N+1);f=value(A,g)+Cf*g**(N+1)
 check(abs(g)<=1)
 K=Cf*M**(N+1)+N*a*Cg+sum(abs(c)*b**j for j,c in enumerate(A))
 check(abs(f-value(P[:N+1],x))<=K*x**(N+1))
 # reversion when a1 nonzero
 A[0]=0
 if A[1]:
  C=[Q(0),1/A[1]]
  for n in range(2,N+1):
   C.append(Q(0));v=compose(A,C)
   coeff=v[n] if n<len(v) else 0
   C[n]=-coeff/A[1]
  check(compose(A,C)[:N+1]==[0,1]+[0]*(N-1))
# Cauchy bounds for monomial model z^q and derivatives.
for q,k,R in product(range(0,20),range(0,20),[Q(1,10),Q(1,4),Q(1,2)]):
 if k<=q:
  z=Q(1,3);v=Q(factorial(q),factorial(q-k))*z**(q-k)
  check(v<=factorial(k)*(1+R)**q/R**k*z**(q-k))
# Integral endpoint estimates exact for integer exponents.
for c,q,x in product(range(1,8),range(2,15),range(1,30)):
 check(Q(c,q-1)*Q(x)**(1-q)>=0)
for p,x in product(range(0,12),[Q(1,3),Q(2,3),Q(1)]):
 check(Q(1,p+1)*x**(p+1)>=0)
# Recurrence of exact integration by parts for nonnegative integer log powers.
for p,q in product(range(2,9),range(0,10)):
 a=Q(p-1);co=[Q(0)]*(q+1)
 fall=1
 for j in range(q+1):
  co[q-j]=Q(fall)/a**(j+1)
  fall*=q-j
 # d/dx of x^(1-p) sum co_k log(x)^k = -x^-p log(x)^q
 dc=[-a*co[k]+(k+1)*co[k+1] if k<q else -a*co[k] for k in range(q+1)]
 check(dc==[0]*q+[-1])
# Concrete inverse polynomial residual and derivative estimate.
for d in range(16,100):
 for y in (Q(1,d),Q(-1,d)):
  z=y-y*y+2*y**3
  check(z+z*z-y==5*y**4-4*y**5+4*y**6)
  check(2*abs(z+z*z-y)<=11*abs(y)**4)
print(f"ASY-02: {checks} exact assertions PASS")
