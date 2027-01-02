"""Finite samples of exact star metric; proof of completeness is analytical."""
from fractions import Fraction as F
from random import Random
from itertools import product
r=Random(260301)
def d(x,y):
    i,s=x;j,t=y
    if s==0:return t
    if t==0:return s
    return abs(s-t) if i==j else s+t
def randpoint():
    return (r.randrange(50),F(r.randrange(21),20))
for _ in range(10000):
    a,b,c,e=[randpoint() for i in range(4)]
    assert d(a,b)==d(b,a)>=0
    assert (d(a,b)==0)==(a==b or (a[1]==b[1]==0))
    assert d(a,c)<=d(a,b)+d(b,c)
    sums=sorted((d(a,b)+d(c,e),d(a,c)+d(b,e),d(a,e)+d(b,c)))
    assert sums[1]==sums[2]
    # At center and same-arm coordinates, geodesic lengths add.
    if a[0]!=b[0] and a[1] and b[1]:
        assert d(a,b)==d(a,(0,F(0)))+d((0,F(0)),b)
    elif a[0]==b[0]:
        p=(a[0],(a[1]+b[1])/2)
        assert d(a,b)==d(a,p)+d(p,b)
assert all(d((i,F(1)),(j,F(1)))==2 for i,j in product(range(100),repeat=2) if i!=j)
print("10000 exact star samples, 9900 endpoint-separation checks PASS")
