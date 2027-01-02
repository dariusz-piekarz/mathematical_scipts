"""Finite exact checks supplementary to RC-24."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
 global n
 assert c
 n+=1
# Monotonicity of n on finite rational samples; extremal iteration intervals.
def N(x):return Q(3)*x*x/(1+x*x) if x>=0 else Q(0)
for i,j in product(range(-20,21),repeat=2):
 if i<=j:check(N(Q(i,5))<=N(Q(j,5)))
lo,hi=Q(0),Q(3)
for i in range(6):
 l,h=N(lo),N(hi)
 check(0<=lo<=l<=h<=hi<=3)
 lo,hi=l,h
# constant kernel branch exact parameterization.
for s in (Q(i,100) for i in range(-50,51)):
 lam=1/(1+s)
 check(s==lam*(s+s*s))
# exact positive 2x2 matrices with constant row sums and dual normalized vector
for a,b,c in product(range(1,8),repeat=3):
 r=a+b
 if not 0<c<r:continue
 T=((a,b),(c,r-c));e=(1,1);phi=(Q(c,b+c),Q(b,b+c))
 check(tuple(sum(T[i][j]*e[j] for j in range(2)) for i in range(2))==(r,r))
 check(tuple(sum(phi[i]*T[i][j] for i in range(2)) for j in range(2))==tuple(r*x for x in phi))
 check(sum(phi)==1)
print(f'RC-24: {n} exact checks PASS')
