"""Finite exact checks for singular axes, lattice counts and volume estimates."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, factorial
n=0
def check(b):
    global n
    assert b
    n+=1
# Exact scalar diagonal truncation upper errors and rank cut.
for N in range(1,26):
    sig=[F(1,j+1) for j in range(N)]
    for k in range(1,N+1):
        for j in range(N):
            check((0 if j<k-1 else sig[j])<=sig[k-1])
        check(max(sig[k-1:])==sig[k-1])
# Lattice counting with integer radius, cube inclusions and monotone weights.
for d in range(1,4):
    for R in range(1,13):
        pts=[k for k in product(range(-R,R+1),repeat=d) if sum(x*x for x in k)<=R*R]
        low=isqrt(R*R//d)
        check((2*low+1)**d<=len(pts)<=(2*R+1)**d)
        W=sorted((F(1,1+sum(x*x for x in k)) for k in pts),reverse=True)
        for i in range(len(W)-1):check(W[i]>=W[i+1])
# Lower volume bound with polynomial axes; upper factorial factors exact.
for m in range(1,31):
    for alpha in range(1,4):
        eps=F(1,2*m**alpha)
        sig=[F(1,j**alpha) for j in range(1,m+1)]
        assert all(x>=2*eps for x in sig)
        v=F(1)
        for x in sig:v*=x/eps
        check(v>=2**m)
        check(v==F(1,eps**m*factorial(m)**alpha))
# Figure: nearest centre for the complete horizontal projection.
centres = [F(i,10) for i in (-14,-7,0,7,14)]
check(centres[0]-F(35,100)<=-F(16,10))
check(centres[-1]+F(35,100)>=F(16,10))
for i in range(len(centres)-1):
    check(centres[i+1]-centres[i]<=F(7,10))
check(F(35,100)**2+F(55,100)**2<F(7,10)**2)
print(f"TA-25: {n} exact assertions PASS")
