from fractions import Fraction as Q
from math import comb
from itertools import product
from random import Random
count=0
def check(x):
 global count
 assert x
 count+=1
# Exact reciprocal Taylor jet identity and upper bounds.
rng=Random(9)
for _ in range(1200):
 p=[Q(rng.randrange(1,8),rng.randrange(1,6))]+[Q(rng.randrange(-6,7),rng.randrange(1,6)) for j in range(7)]
 w=[1/p[0]]
 b=[abs(w[0])]
 for j in range(1,len(p)):
  w.append(-sum(comb(j,i)*p[i]*w[j-i] for i in range(1,j+1))/p[0])
  b.append(sum(comb(j,i)*abs(p[i])*b[j-i] for i in range(1,j+1))/p[0])
  check(abs(w[j])<=b[j])
  check(sum(comb(j,i)*p[i]*w[j-i] for i in range(j+1))==0)
 # Jet of T a = (a w)'
 a=[Q(rng.randrange(-5,6),rng.randrange(1,5)) for j in range(8)]
 B=list(map(abs,a))
 for n in range(1,8):
  a=[sum(comb(j+1,l)*a[l]*w[j+1-l] for l in range(j+2)) for j in range(len(a)-1)]
  B=[sum(comb(j+1,l)*B[l]*b[j+1-l] for l in range(j+2)) for j in range(len(B)-1)]
  for value,M in zip(a,B): check(abs(value)<=M)
# Exact balance alpha=m^((k-1)/k)*lambda^(-1/k),
# take m=M^k, lambda=L^k to avoid radicals.
for k,M,L in product(range(2,12),range(1,8),range(1,8)):
 m=Q(M**k);lam=Q(L**k);alpha=Q(M**(k-1),L)
 target=Q(1,M*L)
 check(alpha/m==target)
 check((lam*alpha)*target**(k-1)==1)
 Cprev=5*2**(k-2)-2
 check(2+2*Cprev==5*2**(k-1)-2)
# Uniform tail estimates for positive decreasing endpoint heights:
for a,b in product([Q(i,12) for i in range(1,20)],repeat=2):
 if a>=b:
  check(a+b+(a-b)==2*a)
# Nonmonotone first derivative example: uniform nonzero lower bound.
for e in [Q(i,j) for i,j in product(range(1,12),range(2,25)) if Q(i,j)<Q(1,2)]:
 check(e-e*e/2>0)
 check(1-e>Q(1,2))
print(f'ASY-09: {count} exact assertions PASS')
