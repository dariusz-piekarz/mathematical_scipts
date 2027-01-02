"""Finite exact exponent and comparison models for regular variation."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import gcd
rng=Random(404);checks=0
def check(x):
 global checks
 assert x
 checks+=1
# Exact power laws for regular variation, composition and inverse.
for rho,x,lam in product(range(-6,7),range(1,20),range(1,12)):
 f=lambda a:Q(a)**rho
 check(f(lam*x)/f(x)==Q(lam)**rho)
 check(f(x)*Q(x)**(-rho)==1)
# Quantitative interval overlap inequality in UCT, finite grid analogue.
for _ in range(1000):
 n=40
 A=set(rng.sample(range(n),rng.randint(31,40)))
 B=set(rng.sample(range(n),rng.randint(31,40)))
 s=rng.randrange(-9,10);C={i+s for i in B}
 check(A&C)
 check(len(A&C)>=len(A)+len(C)-(n+abs(s)))
# Potter in finite exact model L(y)/L(x)= (y/x)^a with |a|<=delta.
for x,y,a,d in product(range(1,9),range(1,9),range(-3,4),range(1,4)):
 if abs(a)<=d:
  r=Q(y,x);check(r**a<=max(r**d,r**(-d)))
# Direct Karamata power case: exact finite tail and finite integral.
for rho,T,x in product(range(0,8),range(1,5),range(6,23)):
 exact=(Q(x)**(rho+1)-Q(T)**(rho+1))/(rho+1)
 normalized=exact/Q(x)**(rho+1)
 check(normalized==Q(1,rho+1)*(1-Q(T,x)**(rho+1)))
 check(0<=normalized<=Q(1,rho+1))
for p,x,b in product(range(2,10),range(1,10),range(11,20)):
 integral=(Q(x)**(1-p)-Q(b)**(1-p))/(p-1)
 tail=Q(x)**(1-p)/(p-1)
 check(0<=integral<tail)
 check(tail-integral==Q(b)**(1-p)/(p-1))
# In critical log model replace log x by exact positive variable.
for L,q in product(range(2,30),range(0,8)):
 F=(Q(L)**(q+1)-1)/(q+1)
 check(F/Q(L)**q==Q(L,q+1)-Q(1,(q+1)*L**q))
for L,q in product(range(2,30),range(-8,-1)):
 G=Q(L)**(q+1)/(-q-1)
 check(G/Q(L)**q==Q(L,-q-1))
# Log-derivative example for rational monomial powers with symbolic leading order.
for rho,q,r in product(range(-3,4),repeat=3):
 for logx,loglogx in [(Q(3),Q(1)),(Q(10),Q(2)),(Q(100),Q(5))]:
  expr=rho+Q(q)/logx+Q(r)/(logx*loglogx)
  check(abs(expr-rho)<=Q(abs(q))/logx+Q(abs(r))/(logx*loglogx))
# exact regular inverse case using positive integer powers.
for p,x,t in product(range(1,8),range(1,12),range(1,12)):
 lam=Q(t)**p;check(lam*Q(x)**p==Q(t*x)**p)
print(f"ASY-04: {checks} exact assertions PASS")
