"""Exact Newton polygon checks over Q with p-adic valuations, not a proof."""
from fractions import Fraction as F
from random import Random
from collections import Counter
rng=Random(15)
def vp(x,p):
    def order(n):
        k=0
        while n%p==0:
            n//=p;k+=1
        return k
    return order(abs(x.numerator))-order(x.denominator)
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c
def polynomial(rs):
    c=[F(1)]
    for r in rs:
        c=mul(c,[-r,F(1)])
    return c
def polygon(c,p):
    pts=[(i,vp(a,p)) for i,a in enumerate(c) if a]
    v=[pts[0]]
    for x,y in pts[1:]:
        while len(v)>1 and F(y-v[-1][1],x-v[-1][0])<=F(v[-1][1]-v[-2][1],v[-1][0]-v[-2][0]):
            v.pop()
        v.append((x,y))
    slopes=Counter()
    for (i,u),(j,w) in zip(v,v[1:]):
        slopes[F(w-u,j-i)]+=j-i
    return v,slopes
n=0
for p in (2,3,5,7,11):
    for _ in range(300):
        roots=[F(rng.choice([-1,1])*rng.randrange(1,12))*F(p)**rng.randrange(-5,6) if rng.random()>.15 else F(0) for i in range(rng.randrange(1,10))]
        c=polynomial(roots)
        v,s=polygon(c,p)
        expected=Counter(-vp(r,p) for r in roots if r)
        assert s==expected;n+=1
        assert v[0][0]==roots.count(0);n+=1
        for delta in [F(i,2) for i in range(-12,13)]:
            weights=[(vp(a,p)+i*delta,i) for i,a in enumerate(c) if a]
            minimum=min(x for x,i in weights)
            idx=[i for x,i in weights if x==minimum]
            assert minimum==sum(delta if not r else min(delta,vp(r,p)) for r in roots);n+=1
            assert max(idx)-min(idx)==sum(r!=0 and vp(r,p)==delta for r in roots);n+=1
        i=rng.randrange(0,len(roots)+1)
        assert polygon(polynomial(roots[:i]),p)[1]+polygon(polynomial(roots[i:]),p)[1]==s;n+=1
print(f'{n} exact arithmetic checks PASS')
