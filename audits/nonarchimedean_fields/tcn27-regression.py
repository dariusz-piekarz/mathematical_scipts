"""Finite exact character/cocycle identities, not a local field proof."""
from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(27)
count=0
for moduli in ((2,),(3,),(4,),(2,2),(2,3),(3,4),(2,4,3)):
    G=list(product(*[range(n) for n in moduli]))
    zero=tuple(0 for n in moduli)
    def add(a,b):return tuple((x+y)%n for x,y,n in zip(a,b,moduli))
    def char(a,g):return sum((F(x*y,n) for x,y,n in zip(a,g,moduli)),F(0))%1
    def carry(a,g,h):return char(a,g)+char(a,h)-char(a,add(g,h))
    evaluations={tuple(char(a,g) for a in G) for g in G}
    assert len(evaluations)==len(G);count+=1
    for _ in range(1200):
        a,b,g,h,k=[rng.choice(G) for j in range(5)]
        c=carry(a,g,h)
        assert c in (0,1);count+=1
        assert carry(a,zero,g)==carry(a,g,zero)==0;count+=1
        assert carry(a,g,h)+carry(a,add(g,h),k)==carry(a,h,k)+carry(a,g,add(h,k));count+=1
        def J(g):return char(a,g)+char(b,g)-char(add(a,b),g)
        assert carry(a,g,h)+carry(b,g,h)-carry(add(a,b),g,h)==J(g)+J(h)-J(add(g,h));count+=1
    for a in G:
        H={g for g in G if char(a,g)==0}
        annihilator={b for b in G if all(char(b,h)==0 for h in H)}
        assert len(H)*len(annihilator)==len(G);count+=1
        assert {g for g in G if all(char(b,g)==0 for b in annihilator)}==H;count+=1
print(f'{count} exact character and cocycle checks PASS')
