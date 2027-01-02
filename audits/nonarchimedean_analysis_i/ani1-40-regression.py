"""Finite exact regressions; analytic claims are proved in ANI1-40."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from random import Random
n=0
def check(ok):
 global n
 assert ok
 n+=1
# L-linear matrix is K-linear iff it commutes with multiplication by i.
for a,b,c,d in product(range(-6,7),repeat=4):
 MJ=((b,-a),(d,-c))
 JM=((-c,-d),(a,b))
 check((MJ==JM)==(a==d and b==-c))
# Valuation of h^2/h = valuation(h) for the zero derivative model
for q in range(-20,80):
 for a in range(1,7):
  check(2*Q(q,a)-Q(q,a)==Q(q,a))
# Generalized binomial coefficient in characteristic zero.
def binom(k,j):
 if j<0:return 0
 if k>=0 and j>k:return 0
 v=Q(1)
 for i in range(j):v*=Q(k-i,i+1)
 return v
# Coeff of zeta^-1 in (zeta+c*zeta^2)^k (1+2c*zeta).
for k in range(-25,13):
 for num,den in product(range(-10,11),range(1,8)):
  c=Q(num,den);j=-1-k
  r=Q(0)
  if j>=0:r+=binom(k,j)*c**j
  if j>=1:r+=2*binom(k,j-1)*c**j
  check(r==(1 if k==-1 else 0))
# Residue of Laurent derivative (independent of coefficients).
rng=Random(140)
for _ in range(1200):
 coefficients={k:Q(rng.randint(-7,7),rng.randint(1,8)) for k in range(-10,11)}
 deriv={k-1:k*c for k,c in coefficients.items() if k}
 check(deriv.get(-1,0)==0)
 primitive={k+1:c/Q(k+1) for k,c in coefficients.items() if k!=-1}
 recon={k-1:k*c for k,c in primitive.items()}
 check(recon=={k:c for k,c in coefficients.items() if k!=-1})
# Essential singular Laurent terms: unique minimum at n=m for q=2m.
for m in range(1,51):
 weights={j:j*j-2*m*j for j in range(1,101)}
 minimum=min(weights.values())
 check(minimum==-m*m)
 check([j for j,w in weights.items() if w==minimum]==[m])
# Exact scalar coefficient model for weak geometric expansion at b+h.
def conv(x,y,N):
 return [sum((x[k]*y[j-k] for k in range(j+1)),Q(0)) for j in range(N)]
for bnum,bden in product(range(-8,9),range(2,12)):
 b=Q(bnum,bden)
 if abs(b)>=1:continue
 for m in range(1,8):
  N=13;den=[1-b]+[Q(0)]*(N-1);den[m]=-1
  ser=[Q(0) if j%m else Q(1)/(1-b)**(j//m+1) for j in range(N)]
  check(conv(den,ser,N)==[Q(1)]+[Q(0)]*(N-1))
# Inversion of an arbitrary unit modulo X^n and simple-pole residue.
for _ in range(450):
 N=10
 u=[Q(rng.choice([-3,-2,-1,1,2,3]))]+[Q(rng.randint(-3,3)) for j in range(N-1)]
 f=[Q(rng.randint(-3,3)) for j in range(N)]
 inv=[Q(1)/u[0]]
 for j in range(1,N):
  inv.append(-sum((u[k]*inv[j-k] for k in range(1,j+1)),Q(0))/u[0])
 check(conv(u,inv,N)==[Q(1)]+[Q(0)]*(N-1))
 quo=conv(f,inv,N)
 check(conv(u,quo,N)==f)
 check(quo[0]==f[0]/u[0])
# Attaining the Laurent Gauss norm over an infinite residue field:
# normalize at the minimum exponent and avoid the finite zero set.
for _ in range(120):
 coeffs={k:(Q(rng.randrange(-4,5),3),Q(rng.choice([-3,-2,-1,1,2,3]))) for k in range(-4,5)}
 gamma=Q(rng.randrange(-5,6),2)
 m=min(a+k*gamma for k,(a,c) in coeffs.items())
 red={k:c for k,(a,c) in coeffs.items() if a+k*gamma==m}
 candidates=[Q(j) for j in range(1,11)]
 good=[z for z in candidates if sum(c*z**k for k,c in red.items())]
 check(bool(good))
 z=good[0];total={}
 for k,(a,c) in coeffs.items():
  q=a+k*gamma;total[q]=total.get(q,Q(0))+c*z**k
 check(min(q for q,c in total.items() if c)==m)
print(f'{n} exact assertions PASS')
