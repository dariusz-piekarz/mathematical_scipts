"""Finite exact arithmetic checks, complementary to (not replacing) proofs."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def vp(x,p):
    assert x
    a,b=abs(x.numerator),x.denominator
    e=0
    while a%p==0: a//=p;e+=1
    while b%p==0: b//=p;e-=1
    return e

def norm(x,p):
    return F(p)**(-vp(x,p)) if x else F(0)

values=sorted({F(a,b) for a,b in product(range(-10,11),range(1,11))})
tests=0
for p in (2,3,5,7):
    for x,y in product(values,repeat=2):
        a,b=norm(x,p),norm(y,p)
        assert norm(x*y,p)==a*b
        assert norm(x+y,p)<=max(a,b)
        assert abs(a-b)<=norm(x-y,p)
        assert norm(x-y,p)==norm(y-x,p)
        tests+=4
        if a!=b:
            assert norm(x+y,p)==max(a,b)
            tests+=1
        if x:
            assert norm(1/x,p)==1/a
            tests+=1
        # Compare rescaling by a positive exponent (2) exactly.
        assert (a<1)==(a*a<1)
        assert (a<=1)==(a*a<=1)
        tests+=2
for p,q in product((2,3,5,7),repeat=2):
    if p!=q:
        assert norm(F(p),p)<1 and norm(F(p),q)==1
        tests+=1
assert norm(F(8,9),2)==F(1,8) and norm(F(8,9),3)==9
tests+=2
print(f'{tests} exact arithmetic assertions passed; {len(values)} rational inputs')
