"""Finite models for nesting and strictness of ultrametric balls, not a proof."""
from random import Random
from fractions import Fraction
rng=Random(17)
n=0
for p,N in ((2,7),(3,4),(5,3),(7,2)):
    modulus=p**N
    def ball(a,g):
        return frozenset(range(a%(p**g),modulus,p**g))
    for _ in range(3000):
        a,b=[rng.randrange(modulus) for i in range(2)]
        g,h=sorted(rng.choices(range(N+1),k=2))
        A,B=ball(a,g),ball(b,h)
        assert bool(A&B)==((b-a)%p**g==0);n+=1
        if A&B:
            assert B<=A;n+=1
            assert (B==A)==(g==h);n+=1
            if g<h:
                assert (b+p**g)%modulus in A-B;n+=1
# Formal finite sums with rational exponents. This models the inductive
# exclusion step of the dense-group example, not existence of a field.
for p in (2,3,5,7):
    def add(a,b):
        c=a.copy()
        for x,y in b.items():
            c[x]=(c.get(x,0)+y)%p
            if not c[x]:
                del c[x]
        return c
    def diff(a,b):
        return add(a,{k:-v for k,v in b.items()})
    def val(a):
        return min(a,default=float('inf'))
    for _ in range(30):
        center={}
        gamma=Fraction(1,2)
        excluded=[]
        for i in range(1,20):
            delta=1-Fraction(1,i+2)
            target=add(center,{gamma:rng.randrange(p)})
            if rng.randrange(2):
                target=add(target,{Fraction(0):1})
            nxt=add(target,{gamma:1}) if val(diff(target,center))>=gamma else center
            assert val(diff(nxt,center))>=gamma;n+=1
            assert val(diff(nxt,target))<delta;n+=1
            excluded.append(target)
            assert all(val(diff(nxt,x))<delta for x in excluded);n+=1
            center,gamma=nxt,delta
print(f'{n} exact finite ball checks PASS')
