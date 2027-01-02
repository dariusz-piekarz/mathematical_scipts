"""Finite exact recurrence checks and exact-integral numerical bounds."""
from fractions import Fraction as F
from math import factorial
import mpmath as mp
count=0
for n in range(1,151):
    for k in range(n+1):
        assert factorial(k)*factorial(n-k)<=factorial(n);count+=1
# Formal inverse of 1+sum (-1)^n n! z^n: exact Cauchy-product checks.
a=[F((-1)**n*factorial(n)) for n in range(70)]
b=[F(1)]
for n in range(1,len(a)):
    b.append(-sum(a[j]*b[n-j] for j in range(1,n+1)))
    assert sum(a[j]*b[n-j] for j in range(n+1))==0;count+=1
    assert abs(b[n])<=2**n*factorial(n);count+=1
# Minimal index of factorial majorant from exact rational ratio.
for i in range(1,61):
    for j in range(i+1,100):
        x=F(i,j);k=j//i
        assert x*k<=1<=x*(k+1);count+=1
        for n in range(max(0,k-2),k+2):
            assert factorial(k)*x**k<=factorial(n)*x**n;count+=1
mp.mp.dps=80
num=0
for X in [mp.mpf('5.3'),mp.mpf(10),mp.mpf('24.6'),mp.mpf(50),mp.mpf(100),mp.mpf(200)]:
    x=1/X;k=int(mp.floor(X))
    errors={}
    for n in range(max(0,k-2),k+3):
        density=lambda t: mp.exp(-t)*t**n/mp.factorial(n)/(1+x*t)
        r=mp.quad(density,[0,max(1,n/2),max(2,n),max(3,n*2),mp.inf])
        assert 1/(1+x*(n+1))<r<1;num+=1
        errors[n]=r*mp.factorial(n)*x**n
    for n in range(max(0,k-2),k+2):
        ratio=errors[n+1]/errors[n]
        assert x*n<ratio<x*(n+1);num+=1
    best=min(errors,key=errors.get)
    assert best in [int(mp.floor(X)),int(mp.ceil(X))];num+=1
    exact=errors[best];pre=mp.sqrt(2*mp.pi*X)*mp.exp(-X)/2
    assert abs(exact/pre-1)<2/X;num+=1
print(count,'exact assertions; ',num,'numerical spot checks PASS')
