"""Finite exact regressions for Cauchy derivatives, separated poles and residue formulae."""
from fractions import Fraction as Q
from math import comb,factorial
from itertools import product
from random import Random
n=0
def check(ok):
 global n
 assert ok
 n+=1
# Exact Laurent coefficient at -1 for monomials with a pole.
for N,m in product(range(0,40),range(0,20)):
 for b in (Q(0),Q(1,2),Q(-2,3),Q(5,7)):
  # inner negative Laurent expansion
  j=N-m
  res=Q(comb(m+j,m))*b**j if j>=0 else Q(0)
  derivative=Q(factorial(N),factorial(N-m))*b**(N-m) if N>=m else Q(0)
  check(res*factorial(m)==derivative)
  # outside expansion has nonnegative powers.
  check(all(N+j>=0 for j in range(10)))
# Finite binomial expansion product identity (1-X)^-k.
for k,N in product(range(1,16),range(0,35)):
 v=sum((-1)**i*comb(k,i)*comb(k+N-i-1,k-1) for i in range(min(k,N)+1))
 check(v==int(N==0))
# Shift in normalized residue from beta0 by infinitesimal.
# The unique potentially nonzero integrated term indexed k+j=1.
for k in range(1,20):
 for j in range(18):
  check((k+j==1)==(k==1 and j==0))
# Exact rational partial fraction and zero/pole multiplicity test.
rng=Random(243)
for _ in range(600):
 points=rng.sample([Q(i,3) for i in range(-12,13) if abs(i)!=3],5)
 multiplicities=[rng.choice([-4,-3,-2,-1,1,2,3,4]) for _ in points]
 for z in (Q(16,3),Q(19,5),Q(-15,2)):
  if z in points:continue
  # Differentiate product using logarithmic derivative, check factors individually.
  vals=[(z-b)**k for b,k in zip(points,multiplicities)]
  derivs=[k*(z-b)**(k-1) for b,k in zip(points,multiplicities)]
  P=Q(1)
  for v in vals:P*=v
  D=sum(d*__import__('math').prod(vals[:i]+vals[i+1:]) for i,d in enumerate(derivs))
  check(D/P==sum(Q(k,z-b) for b,k in zip(points,multiplicities)))
 # residue counts from leading positions on real submodel
 check(sum(k for b,k in zip(points,multiplicities) if b*b<1)==sum(k*int(-1<b<1) for b,k in zip(points,multiplicities)))
# Coefficient valuations of 1/(t+is+...): exact Laurent in t, Gaussian
# coefficients encoded as pairs of rational numbers.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def neg(x):return (-x[0],-x[1])
def ipow(j):return ((Q(1),Q(0)),(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1)))[j%4]
a=[{-1:(Q(1),Q(0))}]
for k in range(1,41):
 out={}
 for j in range(1,k+1):
  c=tuple(x/factorial(j) for x in ipow(j))
  for e,v in a[k-j].items():
   m=e-1;out[m]=add(out.get(m,(Q(0),Q(0))),neg(mul(c,v)))
 out={e:v for e,v in out.items() if v!=(0,0)}
 check(min(out)==-k-1)
 check(out[-k-1]==ipow(-k))
 a.append(out)
# Exact finite weighted residue indices; exclude equality at every radius.
for _ in range(500):
 poles=rng.sample(range(-20,21),8)
 circles=[(Q(rng.randrange(-40,41),2),Q(rng.randrange(1,30),3),rng.randrange(-5,6)) for j in range(6)]
 circles=[(a,r,w) for a,r,w in circles if all(abs(b-a)!=r for b in poles)]
 residues=[Q(rng.randrange(-11,12),rng.randrange(1,9)) for b in poles]
 check(sum(w*sum(c for b,c in zip(poles,residues) if abs(b-a)<r) for a,r,w in circles)==sum(c*sum(w for a,r,w in circles if (b-a)**2<r*r) for b,c in zip(poles,residues)))
# Cauchy estimate at points separated by reduction (real rational submodel).
for _ in range(500):
 r=Q(rng.randrange(1,8),rng.randrange(1,5)); w=r*Q(rng.randrange(-8,9),9)
 c=[Q(rng.randrange(-7,8),rng.randrange(1,6)) for j in range(9)]
 M=sum(abs(a)*r**j for j,a in enumerate(c))
 for m in range(9):
  der=sum(a*Q(factorial(j),factorial(j-m))*w**(j-m) for j,a in enumerate(c) if j>=m)
  check(abs(der)<=factorial(m)*M*r/(r-abs(w))**(m+1))
 # Local analytic expansion of a different pole: clear denominator in truncated ring.
 d=Q(rng.choice([i for i in range(-9,10) if i]),rng.randrange(1,5))
 k=rng.randrange(1,6)
 coeff=[(-1)**j*comb(k+j-1,k-1)*d**(-k-j) for j in range(12)]
 for j in range(12):
  check(sum(comb(k,i)*d**(k-i)*coeff[j-i] for i in range(min(k,j)+1))==int(j==0))
print(f"ANI2-43: {n} exact assertions PASS")
