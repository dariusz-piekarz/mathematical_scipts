"""Finite exact arithmetic checks for the group approximation and lex residue formula."""
from fractions import Fraction as F
from itertools import product
from math import floor
xs=[F(i,12) for i in range(-48,49)]
count=0
for n,x in product(range(1,26),xs):
    m=floor(n*x)
    assert m<=n*x<m+1
    assert F(m,n)<=x<=F(m+1,n)
    count+=2
for n,x,y in product(range(1,12),xs,xs):
    a,b,c=floor(n*x),floor(n*y),floor(n*(x+y))
    assert a+b<=c<=a+b+1
    assert F(a+b,n)<=x+y<=F(a+b+2,n)
    count+=2
pairs=list(product(range(-5,6),repeat=2))
for a,b in product(pairs,repeat=2):
    # lexicographic value projection and the preimage condition
    assert (a<=b)==(a[0]<b[0] or (a[0]==b[0] and a[1]<=b[1]))
    assert (a>=(0,0))==(a[0]>0 or (a[0]==0 and a[1]>=0))
    assert (a[0]==0 and a[1]>=0)==(a[0]==0 and a>=(0,0))
    assert min(a,b)[0]==min(a[0],b[0])
    count+=4
print(count,'exact checks passed')
