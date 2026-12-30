"""Finite exact checks for base expansions and distinct p-adic normalizations."""
from fractions import Fraction as F
def vp(x,p):
    assert x
    a,b=abs(x.numerator),x.denominator;e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e
def norm(x,p):
    return F(p)**(-vp(x,p)) if x else F(0)
count=0
for b in range(2,31):
    for N in range(1,1001):
        q=N;digits=[]
        while q:
            q,d=divmod(q,b)
            digits.append(d)
        r=len(digits)-1
        assert digits[-1]>0 and all(0<=d<b for d in digits)
        assert sum(d*b**i for i,d in enumerate(digits))==N
        assert b**r<=N<b**(r+1)
        count+=3
for p in (2,3,5,7,11):
    for a in range(-19,20):
        if not a:continue
        for b in range(1,20):
            x=F(a,b)
            assert norm(x,p)==norm(F(a),p)/norm(F(b),p)
            count+=1
    for q in (2,3,5,7,11):
        assert norm(F(q),p)==(F(1,p) if p==q else 1)
        count+=1
assert norm(F(75,14),5)**2==F(1,625)
assert F(3,2)**2==F(9,4)
count+=2
print(count,'exact checks passed')
