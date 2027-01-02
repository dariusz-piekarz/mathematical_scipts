"""Finite exact arithmetic checks for ANI1-04 (not theorem proofs)."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import prod
def abs_p(x,p):
    x=Q(x)
    if not x:return Q(0)
    n,m=abs(x.numerator),x.denominator;k=0
    while n%p==0:n//=p;k+=1
    while m%p==0:m//=p;k-=1
    return Q(p)**(-k)
count=0
for p in (2,3,5):
    xs=[1,p,-p**2,p**3,0]
    subsets=[{i for i in range(len(xs)) if mask>>i&1} for mask in range(1<<len(xs))]
    for F,G in product(subsets,repeat=2):
        s=lambda A:sum(xs[i] for i in A)
        bound=max((abs_p(xs[i],p) for i in F^G),default=Q(0))
        assert abs_p(s(F)-s(G),p)<=bound
        count+=1
    for mask in range(1<<8):
        F={i+1 for i in range(8) if mask>>i&1}
        P=prod(p for _ in F)
        for N in range(9):
            if set(range(1,N+1))<=F:
                assert abs_p(P,p)==Q(p)**(-len(F))<=Q(p)**(-N)
                count+=1
    for order in permutations(xs):
        assert sum(order)==sum(xs)
        assert abs_p(sum(order),p)==1
        count+=1
    for k in range(0,12):
        c=sum(p**j*p**(k-j) for j in range(k+1))
        assert c==(k+1)*p**k
        assert abs_p(c,p)<=Q(p)**(-k)
        count+=1
    for x,N,M in product(range(-4,5),range(0,6),range(0,9)):
        if M<=N:continue
        P=lambda k: prod(1+p**n*x for n in range(1,k+1))
        assert abs_p(P(M),p)==abs_p(P(N),p)==1
        assert abs_p(P(M)-P(N),p)<=Q(p)**(-N-1)
        assert abs_p(P(M)-P(N),p)==abs_p(x,p)*Q(p)**(-N-1)
        count+=1
    if p==2:
        assert prod(1+2**n for n in range(1,3))%8==7
        assert prod(1+2**n for n in range(1,9))%8==7
        count+=2
print(count,'exact cases PASS')
