"""Finite exact regressions for CRT, arbitrary moduli, roots and mixed radix."""
from math import gcd,lcm,prod
from itertools import product,combinations
import random

count=0
def check(a,b):
    global count
    assert a==b,(a,b)
    count+=1
def pair(a,m,b,n):
    d=gcd(m,n)
    if (b-a)%d:return None
    mp,np=m//d,n//d
    t=0 if np==1 else ((b-a)//d)*pow(mp,-1,np)%np
    L=lcm(m,n)
    return (a+m*t)%L,L
def merge(res,mods):
    a,m=0,1
    for b,n in zip(res,mods):
        out=pair(a,m,b,n)
        if out is None:return None
        a,m=out
    return a,m
for m,n in product(range(1,17),repeat=2):
    for a,b in product(range(m),range(n)):
        L=lcm(m,n)
        sols=[x for x in range(L) if x%m==a and x%n==b]
        r=pair(a,m,b,n)
        check(bool(sols),(a-b)%gcd(m,n)==0)
        check(sols,[] if r is None else [r[0]])
        if r:check(r[1],L)
for a,b,c in product(range(1,18),repeat=3):
    check(gcd(lcm(a,b),c),lcm(gcd(a,c),gcd(b,c)))
rng=random.Random(5)
for _ in range(2400):
    mods=[rng.randrange(1,14) for _ in range(rng.randrange(1,5))]
    res=[rng.randrange(-20,21) for m in mods]
    r=merge(res,mods)
    compatible=all((res[i]-res[j])%gcd(mods[i],mods[j])==0 for i,j in combinations(range(len(mods)),2))
    check(r is not None,compatible)
    if r:
        x,L=r;check(L,lcm(*mods))
        check(tuple(x%m for m in mods),tuple(a%m for a,m in zip(res,mods)))
        check(merge(res[::-1],mods[::-1]),r)
    L=lcm(*mods)
    if L<=1000:
        sols=[x for x in range(L) if all((x-a)%m==0 for a,m in zip(res,mods))]
        check(sols,[] if r is None else [r[0]])
for mods in ([2,3],[3,4,5],[5,7,9],[4,9,25],[7,11,13],[8,9,5,7]):
    M=prod(mods)
    es=[(M//m)*pow(M//m,-1,m)%M for m in mods]
    check(sum(es)%M,1)
    for i,e in enumerate(es):
        check(e*e%M,e)
        for j,f in enumerate(es):
            if i!=j:check(e*f%M,0)
    for z in range(-M//2+1,M//2):
        a=[z%m for m in mods]
        x=sum(v*e for v,e in zip(a,es))%M
        check(x,z%M)
        check(x if 2*x<M else x-M,z)
        A,P=0,1
        for v,m in zip(a,mods):
            t=(v-A)*pow(P,-1,m)%m
            A+=P*t;P*=m
            check(0<=A<P,True)
        check(A,x)
    for coeff in (-3,-1,0,1,3):
        roots=lambda m:sum((x*x-x+coeff)%m==0 for x in range(m))
        check(roots(M),prod(roots(m) for m in mods))
    check(sum((x*x-x)%M==0 for x in range(M)),2**len(mods))
for _ in range(1000):
    mods=[rng.randrange(1,15) for _ in range(2)]
    a=[rng.randrange(-15,16) for m in mods];b=[rng.randrange(-15,16) for m in mods]
    ds=[gcd(ai,m) for ai,m in zip(a,mods)]
    ns=[m//d for d,m in zip(ds,mods)]
    L=lcm(*ns)
    r=None
    if all(bi%d==0 for bi,d in zip(b,ds)):
        rr=[0 if n==1 else pow(ai//d,-1,n)*(bi//d)%n for ai,bi,d,n in zip(a,b,ds,ns)]
        r=merge(rr,ns)
    brute=[x for x in range(L) if all((ai*x-bi)%m==0 for ai,bi,m in zip(a,b,mods))]
    check(brute,[] if r is None else [r[0]])
check(merge([1,5,8],[4,6,9]),(17,36))
check(merge([2,4,2],[5,7,9]),(137,315))
print(f"TL-05: {count} exact checks PASS")
