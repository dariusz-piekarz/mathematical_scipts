"""Brute-force reference verification of bounded vertex-cover search and kernel."""
from itertools import combinations
from random import Random

def subsets(v):
    v=tuple(v)
    for mask in range(1<<len(v)):
        yield {w for i,w in enumerate(v) if mask>>i&1}

def oracle(V,E):
    return min(len(C) for C in subsets(V) if all(u in C or v in C for u,v in E))

def branch(V,E,k):
    if k<0:return None
    if not E:return set()
    if k>=len(V):return set(V)
    if k==0:return None
    u,v=next(iter(E))
    for w in (u,v):
        C=branch(V-{w},{e for e in E if w not in e},k-1)
        if C is not None:return C|{w}
    return None

def kernel(V,E,k):
    V=set(V);E=set(E);forced=set();j=k
    while True:
        if j<0:return False,V,E,j,forced
        if j>=len(V):return True,V,E,j,forced
        V={v for e in E for v in e}
        deg={v:sum(v in e for e in E) for v in V}
        if not V:return True,V,E,j,forced
        w=next((v for v in V if deg[v]>j),None)
        if w is None:break
        V.remove(w);E={e for e in E if w not in e}
        forced.add(w);j-=1
    if len(E)>j*j:return False,V,E,j,forced
    assert len(V)<=2*j*j and len(E)<=j*j and j<=k
    return None,V,E,j,forced

def check(V,E,ks):
    opt=oracle(V,E)
    for k in ks:
        b=branch(V,E,k)
        assert (b is not None)==(opt<=k)
        if b is not None:assert len(b)<=k and all(u in b or v in b for u,v in E)
        ans,V1,E1,j,F=kernel(V,E,k)
        if ans is None:
            b1=branch(V1,E1,j);ans=b1 is not None
            if ans:
                C=b1|F
                assert len(C)<=k and all(u in C or v in C for u,v in E)
        assert ans==(opt<=k)

count=0
for n in range(6):
    V=set(range(n));es=list(combinations(V,2))
    for mask in range(1<<len(es)):
        E={e for i,e in enumerate(es) if mask>>i&1}
        check(V,E,range(n+1));count+=n+1
print(count,"exhaustive graph/budget cases through five vertices PASS")
r=Random(26142026)
for _ in range(500):
    n=r.randrange(1,11);V=set(range(n));E={e for e in combinations(V,2) if r.random()<.45}
    check(V,E,range(n+1))
print("500 random larger graphs, all budgets and reconstructible certificates PASS")
