from fractions import Fraction as Q
from math import factorial
from itertools import product
from random import Random
count=0
def check(x):
 global count
 assert x
 count+=1
# Exact formal holomorphic sqrt: square root with coefficient 1 at origin.
rng=Random(11)
for _ in range(500):
 h=[Q(1)]+[Q(rng.randrange(-6,7),rng.randrange(1,6)) for j in range(8)]
 s=[Q(1)]
 for j in range(1,len(h)):
  s.append((h[j]-sum(s[k]*s[j-k] for k in range(1,j)))/2)
  check(sum(s[k]*s[j-k] for k in range(j+1))==h[j])
# Gaussian coefficient relation between derivatives and moments.
for j in range(50):
 moment=Q(factorial(2*j),2**j*factorial(j))
 check(moment/factorial(2*j)==Q(1,2**j*factorial(j)))
 if j: check(moment==(2*j-1)*Q(factorial(2*j-2),2**(j-1)*factorial(j-1)))
# Square-completion and pole exponent; rational coordinates x+iy.
for r,y,b in product([Q(i,3) for i in range(-9,10)],repeat=3):
 # Re and Im of -z^2/2 - i b z
 re=-(r*r-y*y)/2+b*y
 im=-r*y-b*r
 check(re==-(r*r-(y+b)**2)/2-b*b/2)
 check(im==-r*(y+b))
 # Pole-shift gaussian real part along vertical segment.
 if b>0 and 0<=y<=b:
  check(-(r*r-(y-b)**2)/2<=-(r*r-b*b)/2)
# Endpoint substitution u^m=v: Jacobian exponent.
for m,j,p,q in product(range(1,9),range(15),range(1,7),range(1,5)):
 beta=Q(p,q);alpha=(beta+j)/m
 check((alpha-1)*m+m-1==beta+j-1)
# First terms of local shifted pole expansion through degree 4.
for d in [Q(i,j) for i,j in product(range(1,15),repeat=2)]:
 # coefficient represented as real factor multiplying i^(-(n+1)).
 vals=[(-1)**n/d**(n+1) for n in range(5)]
 check(d*vals[0]==1)
 for n in range(1,5): check(d*vals[n]+vals[n-1]==0)
# Exact algebra for the real part of lambda*w^2 (local straightening).
for u,v,la,lb in product(range(1,10),range(-8,9),range(1,6),range(-4,5)):
 if abs(v)*2<=u and abs(lb)*2<=la:
  re=la*(u*u-v*v)-2*lb*u*v
  check(re>=Q(1,4)*la*u*u)
print(f'ASY-11: {count} exact assertions PASS')
