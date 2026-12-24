"""Finite models: degree distribution, truncated exploration, small trees and giant phase."""
from itertools import combinations
from functools import lru_cache
from fractions import Fraction
from math import comb, exp, factorial, log1p
from random import Random

def components(n,edges):
    adj=[[] for _ in range(n)]
    for a,b in edges:adj[a].append(b);adj[b].append(a)
    label=[-1]*n;sizes=[]
    for a in range(n):
        if label[a]>=0:continue
        L=len(sizes);stack=[a];label[a]=L;count=0
        while stack:
            v=stack.pop();count+=1
            for w in adj[v]:
                if label[w]<0:label[w]=L;stack.append(w)
        sizes.append(count)
    return adj,label,sizes

def finite_tail(n,p,K):
    @lru_cache(None)
    def f(d,q):
        if d>=K:return Fraction(1) if isinstance(p,Fraction) else 1.
        if q==0:return Fraction(0) if isinstance(p,Fraction) else 0.
        cap=K-d;pr=[comb(n-d,j)*p**j*(1-p)**(n-d-j) if j<=n-d else 0 for j in range(cap)]
        return sum(x*f(d+j,q-1+j) for j,x in enumerate(pr))+1-sum(pr)
    return f(1,1)

def bp_tail(c,K):
    @lru_cache(None)
    def f(d,q):
        if d>=K:return 1.
        if q==0:return 0.
        pr=[exp(-c)*c**j/factorial(j) for j in range(K-d)]
        return sum(x*f(d+j,q-1+j) for j,x in enumerate(pr))+1-sum(pr)
    return f(1,1)
def theta(c):
    if c<=1:return 0.
    lo,hi=1e-10,1.
    for _ in range(90):
        m=(lo+hi)/2
        if 1-exp(-c*m)>m:lo=m
        else:hi=m
    return (lo+hi)/2

def exact_small():
    graphs=checks=0
    for n in range(1,6):
        pairs=list(combinations(range(n),2));N=len(pairs)
        for p in (Fraction(0),Fraction(1,3),Fraction(1,2),Fraction(1)):
            tail=[Fraction(0) for _ in range(n+1)]
            tree=[Fraction(0) for _ in range(n+1)]
            deg=[Fraction(0) for _ in range(n)]
            moment=[Fraction(0) for _ in range(n)]
            Epair=[Fraction(0) for _ in range(n)]
            for mask in range(1<<N):
                edges=[e for j,e in enumerate(pairs) if mask>>j&1]
                weight=p**len(edges)*(1-p)**(N-len(edges))
                adj,label,sizes=components(n,edges);k=sizes[label[0]]
                for K in range(1,k+1):tail[K]+=weight
                ec=sum(label[u]==label[0] and label[v]==label[0] for u,v in edges)
                if ec==k-1:tree[k]+=weight
                deg[len(adj[0])]+=weight
                for j in range(n):
                    d=sum(len(a)==j for a in adj)
                    moment[j]+=weight*d*d
                    if n>=2:Epair[j]+=weight*(len(adj[0])==len(adj[1])==j)
                graphs+=1
            for K in range(1,n+1):
                assert finite_tail(n,p,K)==tail[K]
                if K==1:target=(1-p)**(n-1)
                else:target=comb(n-1,K-1)*K**(K-2)*p**(K-1)*(1-p)**(K*(n-K)+comb(K,2)-K+1)
                assert tree[K]==target
                checks+=1
            for j in range(n):
                assert deg[j]==comb(n-1,j)*p**j*(1-p)**(n-1-j)
                if n>=2:
                    def a(k):return comb(n-2,k)*p**k*(1-p)**(n-2-k) if 0<=k<=n-2 else 0
                    cov=p*(1-p)*(a(j)-a(j-1))**2
                    assert Epair[j]-deg[j]**2==cov
                    assert moment[j]-(n*deg[j])**2==n*deg[j]*(1-deg[j])+n*(n-1)*cov
    return graphs,checks

def fast_edges(n,p,rng):
    # Geometric skip of independent Bernoulli trials.
    if p==0:return []
    if p==1:return list(combinations(range(n),2))
    E=[];den=log1p(-p)
    for u in range(n):
        v=u+1
        while v<n:
            gap=int(log1p(-rng.random())/den)
            v+=gap
            if v<n:E.append((u,v));v+=1
    return E

if __name__=="__main__":
    graphs,checks=exact_small()
    print(f"PASS exact G(n,p) enumeration: {graphs} graph/parameter pairs, {checks} tail/tree cases")
    lim=0
    for c in (0.,.3,.8,1.,1.2,2.,4.):
        for K in range(1,11):
            a=bp_tail(c,K)
            if c==0:assert abs(a-(K==1))<1e-12
            else:
                x=finite_tail(100000,c/100000,K)
                assert abs(x-a)<.001
            if K>1:assert a<=bp_tail(c,K-1)+1e-10
            assert a+1e-10>=theta(c)
            lim+=1
    print(f"PASS finite-state branching limits: {lim}")
    rng=Random(4201)
    for c in (.6,1.,1.5,2.,3.):
        n=2000;A=[];B=[]
        for _ in range(75):
            es=fast_edges(n,c/n,rng)
            _,_,sizes=components(n,es);sizes.sort(reverse=True)
            A.append(sizes[0]/n);B.append(sizes[1]/n if len(sizes)>1 else 0)
        first=sum(A)/len(A);second=sum(B)/len(B)
        # Numerical illustration only; deliberately broad tolerance, not proof.
        if c<1:assert first<.04
        if c>1:assert abs(first-theta(c))<.09 and second<.08
        print(f"Illustrative n={n}, c={c}: E[L1/n]≈{first:.4f}, E[L2/n]≈{second:.4f}, theta={theta(c):.4f}")
