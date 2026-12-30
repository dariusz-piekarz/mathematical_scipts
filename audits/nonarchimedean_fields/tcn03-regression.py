"""Finite exact checks for the cofinal ultrametric and rational geometric series."""
from fractions import Fraction as F
from itertools import product
from math import inf
# Work on Z with the 2-adic valuation and cofinal thresholds n-5, n>=1.
def v(x,p):
    if not x:return inf
    a,b=abs(x.numerator),x.denominator
    e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e
def d(a,b):
    if a==b:return F(0)
    return F(1,2)**max(1,v(a-b,2)+5)
count=0
values=[F(i) for i in range(-16,17)]
for x,y,z in product(values,repeat=3):
    assert d(x,z)<=max(d(x,y),d(y,z))
    count+=1
for x,y,n in product(values,values,range(1,12)):
    assert (d(x,y)<F(1,2)**n)==(v(x-y,2)>n-5)
    count+=1
for p in (2,3,5,7,11):
    for n,m in product(range(30),repeat=2):
        s_n=sum(p**k for k in range(n+1))
        s_m=sum(p**k for k in range(m+1))
        if m>n:
            assert v(F(s_m-s_n),p)==n+1;count+=1
        assert v(F(s_n)-F(1,1-p),p)==n+1;count+=1
for a,b,c,e in product(range(-4,5),repeat=4):
    assert not c>a or (c,e)>(a,b)
    assert not (c,e)>(a,b) or c>a-1
    assert not (c,e)>(a+1,0) or c>a
    count+=3
print(count,'exact checks passed')
