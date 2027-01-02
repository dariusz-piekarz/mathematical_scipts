"""Exact rational tangle arithmetic, Schubert orbits and Fox sign sums."""
from fractions import Fraction
from itertools import product
from math import gcd
from collections import Counter
import sympy as sp

t=sp.symbols('t')
# Tangle operation at A=e^(i pi/4), work with pair (q,i p) up to common unit.
checked=0
for length in range(1,8):
    for word in product((-1,0,1),repeat=length):
        p,q=0,1
        # Pairing 0=horizontal; 1=vertical; 2=diagonal.
        typ=0
        for g in word:
            if g:
                p+=g*q
                typ={0:2,2:0,1:1}[typ]
            else:
                p,q=-q,p
                typ={0:1,1:0,2:2}[typ]
            assert gcd(p,q)==1
            assert {(0,1):0,(1,0):1,(1,1):2}[(p%2,q%2)]==typ
        checked+=1

def cf(p,q):
    out=[]
    while q:
        a,r=divmod(p,q)
        out.append(a);p,q=q,r
    return out

cf_count=0
for q in range(1,51):
    for p in range(-50,51):
        if gcd(p,q)!=1:continue
        seq=cf(p,q)
        x,y=1,0
        for a in reversed(seq):x,y=a*x+y,x
        assert Fraction(x,y)==Fraction(p,q)
        assert len(seq)==1 or seq[-1]>=2
        if len(seq)>1:
            seq2=seq[:-1]+[seq[-1]-1,1]
            x,y=1,0
            for a in reversed(seq2):x,y=a*x+y,x
            assert Fraction(x,y)==Fraction(p,q)
        cf_count+=1

orbits=0;polys=0
for p in range(3,202,2):
    units={q for q in range(1,p) if gcd(p,q)==1}
    classes={min(q,pow(q,-1,p)) for q in units}
    factors=sp.factorint(p)
    assert len(classes)==(len(units)+2**len(factors))//2
    amphi={min(q,pow(q,-1,p)) for q in units if (q*q+1)%p==0}
    assert len(amphi)==(2**(len(factors)-1) if all(l%4==1 for l in factors) else 0)
    orbits+=1
    # All odd representatives, exact Fox derivative in exponent-sum notation.
    for q0 in units:
        q=q0 if q0%2 else q0-p
        eps=[(-1 if (i*q//p)%2 else 1) for i in range(1,p)]
        assert eps==eps[::-1]
        s=[0]
        for x in eps:s.append(s[-1]+x)
        poly=Counter()
        for k,j in enumerate(s):poly[j]+=(-1)**k
        assert sum(poly.values())==1
        assert sum(v*(-1 if k%2 else 1) for k,v in poly.items())==p
        assert all(v*(-1 if j%2 else 1)>0 for j,v in poly.items())
        assert all(poly[j]==poly[s[-1]-j] for j in poly)
        assert sum(eps)%2==0
        polys+=1
print(f"TWZ12: {checked} operation words, {cf_count} exact continued fractions, {orbits} Schubert orbit sets, {polys} Alexander sign sums PASS")
