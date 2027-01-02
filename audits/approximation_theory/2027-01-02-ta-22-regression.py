"""Finite exact checks supplementary to the Newman and polynomial proofs."""
from fractions import Fraction as F
from math import isqrt
n=0
def check(b):
    global n
    assert b
    n+=1
def prod(seq):
    v=F(1)
    for x in seq:v*=x
    return v
# Exact Chebyshev/Fourier tail telescoping.
for m in range(1,100):
    for k in [m,m+1,m+10,m+100]:
        lhs=sum(F(1,4*j*j-1) for j in range(m,k+1))
        check(lhs==F(1,2)*(F(1,2*m-1)-F(1,2*k+1)))
# Number of factors in a sqrt(n) window, tested at rational endpoints/interior.
for d in range(16,101):
    for i in range(0,4*(d-1)+1):
        t=F(i,4)
        number=sum((F(k)-t)**2<=d for k in range(1,d))
        check(number>=isqrt(d)-1)
        check(4*number*number>=d)
# The rational factor construction checked without roundoff for rational alpha.
for k in range(2,13):
    d=k*k
    alpha=F(k-1,k)
    a=[alpha**j for j in range(1,d)]
    for x in [F(0),F(1,5),F(1,2),F(1),a[-1],a[-1]/2]:
        A=prod(x+t for t in a);B=prod(t-x for t in a)
        check(A+B>0)
        R=x*(A-B)/(A+B)
        check((-x)*(B-A)/(B+A)==R)
        check(x-R==2*x*B/(A+B))
        if x<=a[-1]:check(0<=R<=x)
# Finite partial sums underlying the log-factor integral.
for k in range(1,200):
    check(4*sum(F(1,(2*j+1)**2) for j in range(k))<8)
print(f"TA-22: {n} exact assertions PASS")
