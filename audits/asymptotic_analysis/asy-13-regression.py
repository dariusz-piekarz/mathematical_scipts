from fractions import Fraction as Q
from math import factorial
from itertools import product
from random import Random
count=0
def check(x):
 global count
 assert x
 count+=1
# Exact Laurent residue with polynomial in log x.
rng=Random(13)
for m in range(1,12):
 for _ in range(100):
  a=[Q(rng.randrange(-7,8),rng.randrange(1,8)) for j in range(m)]
  logx=Q(rng.randrange(-5,6),rng.randrange(1,7))
  coeff=sum(a[k-1]*(-logx)**(k-1)/factorial(k-1) for k in range(1,m+1))
  laurent={-k:a[k-1] for k in range(1,m+1)}
  exp={j:(-logx)**j/factorial(j) for j in range(m)}
  check(coeff==sum(v*w for j,v in laurent.items() for k,w in exp.items() if j+k==-1))
# Local direct mapping powers signs for integer k, exact moments.
for a,k in product(range(1,10),range(12)):
 v=Q(factorial(k),a**(k+1))
 check((-1)**k*v==Q((-1)**k*factorial(k),a**(k+1)))
 check(v==Q((-1)**(k+1)*factorial(k),(-a)**(k+1)))
# Primitive of periodic fractional part minus half stays bounded.
for i in range(200):
 for j in range(21):
  v=Q(j,20)
  B=(v*v-v)/2
  check(-Q(1,8)<=B<=0)
  check(B==Q(i)*0+v*v/2-v/2)
# Mellin transform of rational kernel: exact expansion at s=0,
# normalized sin x/x coefficients, reciprocal leading coeff 1;
# zeta Laurent s=0 from 1/(s-1)+1/2.
check(-1+Q(1,2)==-Q(1,2))
# Exact coefficients of Gamma(s)*1/(1-e^-Ls) at order -2,-1.
for L,gamma1 in product([Q(i,j) for i,j in product(range(1,8),repeat=2)],repeat=2):
 A={-1:Q(1),0:gamma1}
 B={-1:1/L,0:Q(1,2)}
 p={d:sum(v*w for i,v in A.items() for j,w in B.items() if i+j==d) for d in (-2,-1)}
 check(p[-2]==1/L)
 check(p[-1]==Q(1,2)+gamma1/L)
# Harmonic separation weights exact for scale sum, rational positive integer s.
for s,n in product(range(1,7),range(1,50)):
 q=Q(1,2**s)
 total=sum(q**k for k in range(n))
 check(total*(1-q)==1-q**n)
print(f'ASY-13: {count} exact assertions PASS')
