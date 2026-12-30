"""Finite exact modular checks for the p-adic exponential and logarithm."""
from fractions import Fraction as F
from math import factorial
from itertools import product

def v(x,p):
    x=F(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator;e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e

def res(x,p,N):
    x=F(x);q=p**N
    assert x.denominator%p!=0
    return x.numerator*pow(x.denominator,-1,q)%q

def E(x,p,N):
    return sum(res(F(x**n,factorial(n)),p,N) for n in range(2*N+5))%(p**N)

def L(u,p,N):
    t=u-1
    return sum(res(F((-1)**(n+1)*t**n,n),p,N) for n in range(1,2*N+5))%(p**N)

count=0
for p in (2,3,5,7,11):
    for n in range(1,201):
        n0=n;digit_sum=0
        while n0:n0,d=divmod(n0,p);digit_sum+=d
        assert v(factorial(n),p)==(n-digit_sum)//(p-1)
        assert v(n,p)*(p-1)<=n-1
        assert v(factorial(n),p)*(p-1)<=n-1
        count+=3
    for N in range(2,7):
        mod=p**N;q=p**(2 if p==2 else 1)
        xs=[q*k for k in range(min(7,mod//q))]
        for x,y in product(xs,repeat=2):
            ex,ey=E(x,p,N),E(y,p,N)
            assert E(x+y,p,N)==ex*ey%mod
            assert L(ex,p,N)==x%mod
            assert L(ey,p,N)==y%mod
            assert E(L(1+x,p,N),p,N)==(1+x)%mod
            assert L((1+x)*(1+y),p,N)==(L(1+x,p,N)+L(1+y,p,N))%mod
            count+=5
        if p==2:
            assert L(-1,p,N)==0
            assert all(L(1+2*k,p,N)%4==0 for k in range(min(7,mod//2)))
            count+=2
assert E(3,3,3)==13 and L(4,3,3)==21
assert E(4,2,4)==13 and L(5,2,4)==12
count+=4
print(count,'exact checks passed')
