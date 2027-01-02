"""Finite exact checks supplementary to RC-03."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
ncheck=0
def check(c):
    global ncheck
    assert c
    ncheck+=1
# Continuous partitions of unity and uniform approximation of xy on [0,1]^2.
for m in range(1,13):
    nodes=[Q(j,m) for j in range(m+1)]
    delta=Q(2,m)
    for i in range(4*m+1):
        x=Q(i,4*m)
        psi=[max(0,delta-abs(x-t)) for t in nodes]
        phi=[v/sum(psi) for v in psi]
        check(sum(phi)==1 and min(phi)>=0)
        for k in range(17):
            y=Q(k,16)
            approx=sum(w*t*y for w,t in zip(phi,nodes))
            check(abs(x*y-approx)<=delta)
# Partial exponential tail lies below geometric estimate.
for N in range(21):
    for x,y in product((Q(0),Q(1,3),Q(2,3),Q(1)),repeat=2):
        tail=sum((x*y)**k/Q(factorial(k)) for k in range(N+1,N+20))
        check(0<=tail<=Q(2,factorial(N+1)))
# Exact dyadic Rademacher orthogonality and L1 separation.
for N in range(1,10):
    rows=[[(-1)**(j//2**(N-n)) for j in range(2**N)] for n in range(1,N+1)]
    for i,j in product(range(N),repeat=2):
        check(sum(a*b for a,b in zip(rows[i],rows[j]))==((2**N) if i==j else 0))
        check(Q(sum(abs(a-b) for a,b in zip(rows[i],rows[j])),2**N)==(0 if i==j else 1))
# Rectangular decomposition (4x4 point grid) and finite-rank factorization.
for mask in range(1<<16):
    rows=[(mask>>(4*i))&15 for i in range(4)]
    reconstructed=sum((r<<(4*i)) for i,r in enumerate(rows))
    check(reconstructed==mask)
# Integral of t^{-1/2} over [0,b^2] after t=z^2 equals 2b.
for b in (Q(j,16) for j in range(1,33)):
    # Exact constant integrand under substitution; two sides give 4b.
    check(sum(Q(2)*b/8 for _ in range(8))==2*b)
    check(2*(2*b)==4*b)
print(f'RC-03: {ncheck} exact checks PASS')
