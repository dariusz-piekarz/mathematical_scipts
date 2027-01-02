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
# High-precision check of every coordinate using the quotient product,
# independently of the direct two products used to draw the curves.
import re, mpmath as mp
from pathlib import Path
ch=next((Path(__file__).resolve().parents[2]/'chapters/pl/approximation_theory').glob('22-*.tex'))
fig=ch.read_text().split(r'\begin{figure}')[-1]
curves=re.findall(r'plot coordinates \{([^}]+)\}',fig)
check(len(curves)==2)
mp.mp.dps=60
numeric=0
for curve,d in zip(curves,(4,16)):
    pts=re.findall(r'\((-?\d+\.\d+),(-?\d+\.\d+)\)',curve)
    check(len(pts)==121)
    for xs,ys in pts:
        x=abs(mp.mpf(xs)); ratio=mp.fprod((mp.exp(-mp.mpf(k)/mp.sqrt(d))-x)/(mp.exp(-mp.mpf(k)/mp.sqrt(d))+x) for k in range(1,d))
        value=x*(1-ratio)/(1+ratio)
        assert abs(mp.mpf(ys)-value)<=mp.mpf('0.0000005')
        numeric+=1
print(f"TA-22: {n} exact assertions PASS")
print(f"TA-22: {numeric} high-precision figure coordinate checks PASS")
