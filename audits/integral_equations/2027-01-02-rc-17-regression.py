"""Finite exact Laurent polynomial and Plemelj projection checks."""
from fractions import Fraction as Q
from itertools import product
from random import Random
n=0
def check(c):
 global n
 assert c
 n+=1
# Exact circle Fourier/Laurent basis algebra: projections and jump.
r=Random(17)
for _ in range(3000):
 f={k:Q(r.randint(-6,6),3) for k in range(-5,6)}
 p={k:(v if k>=0 else 0) for k,v in f.items()}
 m={k:(v if k<0 else 0) for k,v in f.items()}
 S={k:(p[k]-m[k])/2 for k in f}
 for k in f:
  check(p[k]+m[k]==f[k])
  check(S[k]+f[k]/2==p[k] and S[k]-f[k]/2==-m[k])
  check((p[k] if k>=0 else 0)==p[k] and (m[k] if k>=0 else 0)==0)
# Local denominator inequalities, squared exact real/imaginary distances.
for h,e in product((Q(i,16) for i in range(-16,17)),(Q(i,16) for i in range(1,17))):
 check(2*(h*h+e*e)>=(abs(h)+e)**2)
print(f'RC-17: {n} exact checks PASS')
