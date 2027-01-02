"""Finite exact arithmetic checks for the examples in ANI1-03."""
from fractions import Fraction as Q
from itertools import product
def vp(x,p):
    x=Q(x)
    if not x:return None
    n,m=abs(x.numerator),x.denominator;k=0
    while n%p==0:n//=p;k+=1
    while m%p==0:m//=p;k-=1
    return k
def abs_p(x,p):
    k=vp(x,p)
    return 0 if k is None else Q(p)**(-k)
count=0
for p in (2,3,5):
    for n in range(1,7):
        assert abs_p(p**n,p)==Q(p)**(-n)
        assert abs_p(Q(1,p**n),p)==p**n
        for y in range(-10,11):
            assert vp(p**n+p**(n+1)*y,p)==n
            assert abs_p(Q(1,p**n)+y,p)==p**n
            count+=2
    # Finite restrictions of c00: centers of support balls and separated shells.
    def norm(x):return max(abs_p(z,p) for z in x)
    def sub(x,y):return tuple(a-b for a,b in zip(x,y))
    def center(n,j):return tuple(p**j if i==n else 0 for i in range(1,7))
    def f(n,x):
        return sum(p**j for j in range(1,n+1)
                   if norm(sub(x,center(n,j)))<Q(p)**(-j))
    for n,m,j in product(range(1,7),repeat=3):
        if n==m:continue
        u,v=center(n,j),center(m,j)
        assert norm(sub(u,v))==Q(p)**(-j)
        assert f(n,u)==(p**j if j<=n else 0)
        assert f(m,u)==0
        count+=3
    for x,N in product(range(-10,11),range(0,8)):
        t=p*x
        S=Q(t,1-t)
        S_N=sum(t**k for k in range(1,N+1))
        assert S-S_N==Q(t**(N+1),1-t)
        assert abs_p(S-S_N,p)<=Q(p)**(-N-1)
        if x==1:assert abs_p(S-S_N,p)==Q(p)**(-N-1)
        count+=2
    for k in range(0,6):
        assert sum(Q(1,p**k) for _ in range(p**k,p**(k+1)))==p-1
        count+=1
# Exact unique-largest-term norm rule for finite tails, supporting the limit proof.
for p in (2,3,5):
    for k,j,l in product(range(1,8),repeat=3):
        if k<min(j,l):
            terms=(p**k,-p**j,p**l)
            assert abs_p(sum(terms),p)==Q(p)**(-k)
            count+=1
print(count,'exact cases PASS')
