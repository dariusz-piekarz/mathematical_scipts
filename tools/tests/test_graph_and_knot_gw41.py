"""Finite models for KST, C4 incidence, dense products and supersaturation."""
from itertools import combinations, product
from math import comb, sqrt
from random import Random

def common(adj,S,n):
    result=(1<<n)-1
    for v in S:result&=adj[v]
    return result.bit_count()

def kst(n,edges):
    adj=[0]*n
    for u,v in edges:adj[u]|=1<<v;adj[v]|=1<<u
    m=len(edges);checks=0
    for s,t in ((2,2),(2,3),(3,2),(3,3)):
        counts=[common(adj,S,n) for S in combinations(range(n),s)]
        lhs=sum(comb(a.bit_count(),s) for a in adj)
        assert lhs==sum(counts)
        if max(counts,default=0)<t:
            assert lhs <= (t-1)*comb(n,s)
            assert m <= .5*(t-1)**(1/s)*n**(2-1/s)+.5*(s-1)*n+1e-10
            if (s,t)==(2,2):
                assert m <= n*(1+sqrt(4*n-3))/4+1e-10
            checks+=1
    return checks

def field_mul(a,b,m,poly):
    q=1<<m;r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
        if a&q:a^=poly
    return r
def incidence(m,poly):
    q=1<<m
    def mul(a,b):return field_mul(a,b,m,poly)
    assert all(any(mul(a,b)==1 for b in range(1,q)) for a in range(1,q))
    N=2*q*q;adj=[set() for _ in range(N)]
    for a,b,x in product(range(q),repeat=3):
        y=mul(a,x)^b
        i=x*q+y;j=q*q+a*q+b
        adj[i].add(j);adj[j].add(i)
    assert sum(map(len,adj))==2*q**3
    assert all(len(a)==q for a in adj)
    for i,j in combinations(range(q*q),2):
        assert len(adj[i]&adj[j])<=1
    return N,q**3

def clique_count(n,edges,k):
    return sum(all((u,v) in edges for u,v in combinations(S,2))
               for S in combinations(range(n),k))
def sup_check(n,edges,r,eps,m):
    if len(edges)+1e-10 < (1-1/r+eps)*n*n/2:return False
    if (1-1/r+eps)*m*(m-1)+1e-10 < (1-1/r+eps/2)*m*m:return False
    subs=list(combinations(range(n),m))
    contain=0;ec=0
    for U in subs:
        ec+=sum((u,v) in edges for u,v in combinations(U,2))
        contain+=any(all((u,v) in edges for u,v in combinations(S,2)) for S in combinations(U,r+1))
    C=clique_count(n,edges,r+1)
    assert abs(ec/len(subs)-len(edges)*m*(m-1)/(n*(n-1)))<1e-9
    assert contain/len(subs)+1e-10>=eps/2
    assert C*comb(n-r-1,m-r-1)>=contain
    assert C+1e-10 >= eps/2*comb(n,r+1)/comb(m,r+1)
    return True

def product_find(rel,k,n,t):
    # Independent exhaustive common fibers, applied recursively.
    if k==1:
        points=sorted(x[0] for x in rel)
        return (tuple(points[:t]),) if len(points)>=t else None
    for W in combinations(range(n),t):
        projected={x[:-1] for x in rel if all(x[:-1]+(z,) in rel for z in W)}
        ans=product_find(projected,k-1,n,t)
        if ans is not None:return ans+(W,)
    return None

if __name__=="__main__":
    total=checks=0
    for n in range(1,7):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            e=[x for i,x in enumerate(pairs) if mask>>i&1]
            checks+=kst(n,e);total+=1
    rng=Random(4101)
    for n in range(7,21):
        for _ in range(45):
            e=[(u,v) for u,v in combinations(range(n),2) if rng.random()<.42]
            checks+=kst(n,e);total+=1
    fields=[incidence(m,p) for m,p in ((1,0b11),(2,0b111),(3,0b1011),(4,0b10011))]
    assert fields==[(8,8),(32,64),(128,512),(512,4096)]
    super_cases=0
    for n in range(5,10):
        for _ in range(160):
            e={(u,v) for u,v in combinations(range(n),2) if rng.random()<.92}
            super_cases+=sup_check(n,e,1,.6,3)
            super_cases+=sup_check(n,e,2,.25,7) if n>=7 else 0
    assert super_cases>0
    relation_cases=0
    for k in (2,3,4):
        for _ in range(130):
            n=5;t=2
            planted=[tuple(rng.sample(range(n),t)) for _ in range(k)]
            R=set(product(*planted))
            R.update(x for x in product(range(n),repeat=k) if rng.random()<.35)
            out=product_find(R,k,n,t);assert out is not None and set(product(*out))<=R
            # Verify double count of (prefix tuple, t-subset of its last fibre).
            fibres={}
            for x in R:fibres.setdefault(x[:-1],set()).add(x[-1])
            count=sum(comb(len(f),t) for f in fibres.values())
            assert count==sum(sum(set(W)<=f for f in fibres.values()) for W in combinations(range(n),t))
            relation_cases+=1
    print(f"PASS KST/C4 counts: {total} graphs, {checks} forbidden-pair cases")
    print(f"PASS incidence graphs: {fields}")
    print(f"PASS supersaturation sample counts: {super_cases}")
    print(f"PASS full-product finite witnesses and fibre counts: {relation_cases}")
