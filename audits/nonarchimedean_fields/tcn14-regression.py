"""Finite exact arithmetic checks for the root proximity estimate, not a proof."""
from random import Random
from math import prod
from fractions import Fraction
rng = Random(14)
def coeffs(rs):
    c = [1]
    for r in rs:
        a = [0]*(len(c)+1)
        for i,b in enumerate(c):
            a[i] -= r*b
            a[i+1] += b
        c = a
    return c
def vp(x,p):
    if not x:
        return float('inf')
    x=abs(x); n=0
    while x%p==0:
        n+=1; x//=p
    return n
n=0
for p in (2,3,5,7):
    for _ in range(250):
        d=rng.randrange(1,9)
        k=rng.randrange(1,7)
        a=[rng.randrange(-20,21) for i in range(d)]
        b=[r+p**k*rng.randrange(-5,6) for r in a]
        rng.shuffle(b)
        c,e=coeffs(a),coeffs(b)
        m=min(vp(x-y,p) for x,y in zip(c,e))
        assert m>=k; n+=1
        for r in a:
            z=prod(r-s for s in b)
            assert z==sum(x*r**i for i,x in enumerate(e)); n+=1
            q=vp(z,p)
            assert q>=m; n+=1
            vals=[vp(r-s,p) for s in b]
            if z==0:
                assert r in b; n+=1
            else:
                assert sum(vals)==q; n+=1
                assert max(vals)>=Fraction(q,d); n+=1
print(f'{n} exact arithmetic checks PASS')
