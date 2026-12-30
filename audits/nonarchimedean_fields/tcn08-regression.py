"""Finite exact arithmetic regressions for p-adic series and products."""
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
count=0
for p in (2,3,5,7,11):
    for n in range(1,21):
        for k in range(1,5):
            r=p**k
            s=sum(r**j for j in range(n))
            assert v(F(1,1-r)-s,p)==k*n
            count+=1
        e=factorial(n)
        assert v(e,p)>=n//p
        count+=1
        # The block sum, accumulated using the exact geometric identity.
        B=(p-1)*sum(p**(2*k) for k in range(n))
        assert v(F(-1,p+1)-B,p)==2*n
        count+=1
        prod=1
        for k in range(1,n):prod*=1+p**k
        for k in range(n,n+4):prod2=prod*(1+p**k);assert (prod2-prod)%p**n==0;count+=1
    for gamma in range(1,5):
        e=[i*p**gamma for i in range(-2,3)]
        for a,b,c in product(e,repeat=3):
            z=(1+a)*(1+b)*(1+c)
            assert v(z-1,p)>=gamma and v(z,p)==0;count+=2
    for n in range(0,7):
        z=1
        for k in range(n+1):z*=1+p**(2**k)
        assert (1-p)*z==1-p**(2**(n+1));count+=1
    for r,s in product(range(1,5),repeat=2):
        N=12
        a=[p**(i*r) for i in range(N+1)];b=[p**(i*s) for i in range(N+1)]
        T=sum(a[i]*b[j] for i in range(N+1) for j in range(N+1-i))
        R=sum(a)*sum(b)
        assert v(R-T,p)>=min(r,s)*(N+1)
        count+=1
assert sum(factorial(n) for n in range(4))%8==2
assert 3*5*9%16==7
count+=2
print(count,'exact checks passed')
