"""Finite exact checks for extremal node products and interpolation identities."""
from fractions import Fraction as F
from itertools import combinations
n=0
def check(b):
    global n
    assert b
    n+=1
def prod(seq):
    x=F(1)
    for a in seq:x*=a
    return x
def vandermonde(z):
    return prod(abs(a-b) for a,b in combinations(z,2))
for m in range(3,10):
    K=[F(j*j+j,m*m+m) for j in range(m+1)]
    for N in range(2,min(m,6)+1):
        nodes=max(combinations(K,N),key=vandermonde);V=vandermonde(nodes)
        for z in K:
            w=prod(abs(z-a) for a in nodes)
            check(w**(N-1)<=V**2)
            for i,a in enumerate(nodes):
                check(prod(abs(z-b) for j,b in enumerate(nodes) if j!=i)<=prod(abs(a-b) for j,b in enumerate(nodes) if j!=i))
# Complex remainder kernel identity checked for rational arguments.
for N in range(2,9):
    nodes=[F(j,N) for j in range(N)]
    def w(z):return prod(z-a for a in nodes)
    for z in [F(-1),F(1,3),F(3,2)]:
        for zz in [F(2),F(3),F(-2)]:
            if z==zz:continue
            K=(w(zz)-w(z))/((zz-z)*w(zz))
            check(1/(zz-z)-K==w(z)/((zz-z)*w(zz)))
            # Lagrange interpolation of the Cauchy kernel.
            L=F(0)
            for i,a in enumerate(nodes):
                l=prod((z-b)/(a-b) for j,b in enumerate(nodes) if j!=i)
                L+=l/(zz-a)
            check(L==K)
print(f"TA-23: {n} exact assertions PASS")
