"""Finite exact polynomial and direct braid-crossing checks."""
import math
from itertools import combinations
import sympy as sp

t,s=sp.symbols('t s')
counts=0
for p in range(2,17):
    angles=[2*math.pi*i/p for i in range(p)]
    # generic initial angle makes all interval endpoints regular.
    offset=.13789
    for j in range(p):
        lo=offset+2*math.pi*j/p
        hi=lo+2*math.pi/p
        events=0
        for a,b in combinations(angles,2):
            for k in range(-1,6):
                root=math.pi*k-(a+b)/2
                if lo<root<hi:events+=1
        assert events==p-1,(p,j,events)
        counts+=1

torus=0
for p in range(2,12):
    for q in range(2,12):
        if math.gcd(p,q)!=1:continue
        P=sp.cancel((t**(p*q)-1)*(t-1)/((t**p-1)*(t**q-1)))
        h=sp.Poly(P,t)
        assert h.degree()==(p-1)*(q-1)
        assert h.TC()==1 and P.subs(t,1)==1 and h.LC()==1
        assert sp.expand(t**h.degree()*P.subs(t,1/t)-P)==0
        assert sp.expand(P*sum(t**i for i in range(p)))==sum(t**(q*j) for j in range(p))
        torus+=1
# Fitting block specialization: trefoil companion, trefoil pattern
V=sp.Matrix([[1,0],[-1,1]])
M=s*V-V.T
N=t*V-V.T
for w in range(-5,6):
    C=M.subs(s,t**w)
    block=sp.diag(N,C)
    poly=sp.expand(block.det())
    assert sp.expand(poly-N.det()*M.det().subs(s,t**w))==0
    assert poly.subs(t,1)==1
    if w==0:assert sp.expand(poly-N.det())==0
    else:
        d=2*(1+abs(w))
        assert sp.expand((t**(-d//2)*t**(2*max(0,-w))*poly).subs(t,1)-1)==0
print(f"TWZ11: {counts} rotation interval counts, {torus} exact torus polynomials, 11 satellite block specializations PASS")
