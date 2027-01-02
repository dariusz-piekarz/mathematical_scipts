"""Finite exact checks for algebraic Jackson, endpoint scales and inverse blocks."""
from fractions import Fraction as Q
from itertools import product
from math import comb
import sympy as sp
checks=0
def check(x):
    global checks
    assert x
    checks+=1
# Exact Chebyshev recurrence and degree.
x=sp.symbols('x')
T=[sp.Integer(1),x]
for j in range(1,21):
    T.append(sp.expand(2*x*T[j]-T[j-1]))
for j in range(22):
    check(sp.Poly(T[j],x).degree()==j)
    check(T[j].subs(x,1)==1 and T[j].subs(x,-1)==(-1)**j)
# Nodes, supports and patch intersections for the smoothing construction.
for N in range(1,81):
    h=Q(2,N)
    for k in range(4*N+1):
        x0=-1+Q(k,2*N)
        js=[j for j in range(N+1) if abs(x0-(-1+j*h))<=h]
        j0=min(range(N+1),key=lambda j:abs(x0-(-1+j*h)))
        check(abs(x0-(-1+j0*h))<=h/2 and len(js)<=3)
        a,b=max(-1,x0-h/2),min(1,x0+h/2)
        check(b-a>=h/2)
        for j in js+[j0]:
            c=-1+j*h
            check(max(-1,c-2*h)<=a<=b<=min(1,c+2*h))
# Algebraic inverse dyadic sums.
for r in range(1,5):
    for n in range(1,151):
        m=n.bit_length()-1
        for s in (1,2,3):
            E=[Q(1,(k+1)**s) for k in range(n+1)]
            for j in range(2,m+1):
                check(sum((k+1)**(2*r-1)*E[k] for k in range(2**(j-2),2**(j-1)))>=2**(2*(j-2)*r)*E[2**(j-1)])
            if m>=1:
                check(n**(2*r)*E[2**m]<=4**(2*r)*sum((k+1)**(2*r-1)*E[k] for k in range(2**(m-1),2**m)))
# Geometry in the pointwise estimate, rational values of phi and t.
for n in range(1,41):
    for a,b in product(range(11),range(-10,11)):
        phi=Q(a,10);t=Q(b,10);delta=phi/n+Q(1,n*n)
        check(1+(phi*abs(t)+t*t/2)/delta<=(1+n*abs(t))**2)
print(f"TA-10: {checks} exact assertions PASS")
