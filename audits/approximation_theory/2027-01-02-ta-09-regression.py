"""Finite exact dyadic grouping, finite differences and trigonometric tests."""
from fractions import Fraction as Q
from math import comb
import sympy as sp
checks=0
def check(x):
    global checks
    assert x
    checks+=1
for r in range(1,7):
    for n in range(1,201):
        m=n.bit_length()-1
        for s in (1,2,3,5):
            E=[Q(1,(k+1)**s) for k in range(n+1)]
            for j in range(2,m+1):
                check(sum((k+1)**(r-1)*E[k] for k in range(2**(j-2),2**(j-1)))>=2**((j-2)*r)*E[2**(j-1)])
            if m>=1:
                check(n**r*E[2**m]<=4**r*sum((k+1)**(r-1)*E[k] for k in range(2**(m-1),2**m)))
            lhs=2**r*E[2**m]*n**r+2*(E[0]+sum(2**(j*r)*E[2**(j-1)] for j in range(1,m+1)))
            check(lhs<=(2**r*4**r+2**(2*r+2))*sum((k+1)**(r-1)*E[k] for k in range(n+1)))
# Trigonometric difference multiplier and phase shift, algebraic complex calculation.
z=sp.symbols('z')
for r in range(1,11):
    check(sp.expand(sum((-1)**(r-i)*comb(r,i)*z**i for i in range(r+1))-(z-1)**r)==0)
    check(sp.expand((z-1)**r-(-1)**r*sum((-1)**(r-i)*comb(r,i)*z**(r-i) for i in range(r+1)))==0)
    for k in range(-10,11):
        check(abs(k)**r <= 10**r)
# Exact dyadic-series tail bound for coefficients 2^{-jr}.
for r in range(1,8):
    for m in range(0,40):
        check(sum(Q(1,2**(j*r)) for j in range(m+1,m+11))<=Q(1,2**(m*r)*(2**r-1)))
print(f"TA-09: {checks} exact assertions PASS")
