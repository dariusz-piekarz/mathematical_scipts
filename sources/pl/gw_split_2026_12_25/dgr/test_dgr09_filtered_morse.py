"""Exact F2 persistence-rank invariants under same-level Morse cancellation."""
from random import Random
from itertools import combinations
from collections import defaultdict, deque
import numpy as np

def rref(A):
    a=A.copy().astype(np.uint8);r=0;piv=[]
    for j in range(a.shape[1]):
        k=next((k for k in range(r,a.shape[0]) if a[k,j]),None)
        if k is None:continue
        a[[r,k]]=a[[k,r]]
        for k in range(a.shape[0]):
            if k!=r and a[k,j]:a[k]^=a[r]
        piv.append(j);r+=1
        if r==a.shape[0]:break
    return a,piv
def rank(A):return len(rref(A)[1])
def null(A):
    r,piv=rref(A);free=[j for j in range(A.shape[1]) if j not in piv]
    out=np.zeros((A.shape[1],len(free)),dtype=np.uint8)
    for k,j in enumerate(free):
        out[j,k]=1
        for i,p in enumerate(piv):out[p,k]=r[i,j]
    return out

def complex_from_maxima(ms):
    d=max(map(len,ms))-1
    F=[sorted({s for m in ms for s in combinations(m,p+1)}) for p in range(d+1)]
    D=[np.zeros((0,len(F[0])),dtype=np.uint8)]
    for p in range(1,d+1):
        ids={s:i for i,s in enumerate(F[p-1])}
        a=np.zeros((len(F[p-1]),len(F[p])),dtype=np.uint8)
        for j,s in enumerate(F[p]):
            for k in range(len(s)):a[ids[s[:k]+s[k+1:]],j]=1
        D.append(a)
    D.append(np.zeros((len(F[-1]),0),dtype=np.uint8))
    return F,D

def topological(nodes,arcs):
    adj=defaultdict(list);ind={n:0 for n in nodes}
    for a,b in arcs:adj[a].append(b);ind[b]+=1
    q=deque([n for n in nodes if ind[n]==0]);out=[]
    while q:
        a=q.popleft();out.append(a)
        for b in adj[a]:
            ind[b]-=1
            if ind[b]==0:q.append(b)
    return out if len(out)==len(nodes) else None

def matching(F,birth,rng):
    nodes=[s for fp in F for s in fp]
    edges=[(s[:k]+s[k+1:],s) for fp in F[1:] for s in fp for k in range(len(s))]
    candidates=[e for e in edges if birth[e[0]]==birth[e[1]]]
    rng.shuffle(candidates);pairs=set();used=set()
    for a,b in candidates:
        if a in used or b in used:continue
        pairs.add((a,b))
        if topological(nodes,[(x,y) if (x,y) in pairs else (y,x) for x,y in edges]) is None:
            pairs.remove((a,b))
        else:used.update([a,b])
    # Order pairs in each dimension according to dependencies alpha_j -> alpha_i.
    out=[]
    for p in range(len(F)-1):
        pp=sorted(e for e in pairs if len(e[0])==p+1)
        arcs=[(j,i) for i,(a,_) in enumerate(pp) for j,(_,b) in enumerate(pp)
              if i!=j and set(a)<set(b)]
        order=topological(list(range(len(pp))),arcs)
        assert order is not None
        out.extend(pp[i] for i in order)
    return out

def reduce(F,D,pairs):
    F=[f.copy() for f in F];D=[a.copy() for a in D]
    for a,b in pairs:
        p=len(a)-1;i,j=F[p].index(a),F[p+1].index(b)
        mat=D[p+1]
        assert mat[i,j]==1
        mat=mat^(mat[:,j,None]*mat[None,i,:])
        D[p+1]=np.delete(np.delete(mat,i,axis=0),j,axis=1)
        D[p]=np.delete(D[p],i,axis=1)
        D[p+2]=np.delete(D[p+2],j,axis=0)
        F[p].pop(i);F[p+1].pop(j)
        for k in range(len(D)-1):assert not np.any((D[k]@D[k+1])%2)
    return F,D

def invariant(F,D,birth,s,t,p):
    fp=F[p];ids=[i for i,a in enumerate(fp) if birth[a]<=s]
    # Full target in lower degree; boundary respects filtration.
    Zsmall=null(D[p][:,ids])
    Z=np.zeros((len(fp),Zsmall.shape[1]),dtype=np.uint8);Z[ids,:]=Zsmall
    upper=F[p+1] if p+1<len(F) else []
    bs=[i for i,a in enumerate(upper) if birth[a]<=t]
    B=D[p+1][:,bs]
    return rank(np.concatenate([Z,B],axis=1))-rank(B)

def run():
    rng=Random(60129);checks=pairs_count=0
    for _ in range(140):
        n=rng.randrange(3,8);d=rng.randrange(1,min(3,n-1)+1)
        tops=list(combinations(range(n),d+1))
        ms=rng.sample(tops,rng.randint(1,min(7,len(tops))))+[(i,) for i in range(n)]
        F,D=complex_from_maxima(ms)
        vertex={i:rng.randrange(4) for i in range(n)}
        birth={s:max(vertex[i] for i in s) for fp in F for s in fp}
        pairs=matching(F,birth,rng)
        G,E=reduce(F,D,pairs);pairs_count+=len(pairs)
        for p in range(len(F)):
            for s in range(-1,4):
                for t in range(s,4):
                    assert invariant(F,D,birth,s,t,p)==invariant(G,E,birth,s,t,p)
                    checks+=1
    F,D=complex_from_maxima([(0,1)])
    birth={(0,):0,(1,):0,(0,1):1}
    G,E=reduce(F,D,[((1,),(0,1))])
    assert invariant(F,D,birth,0,0,0)==2 and invariant(G,E,birth,0,0,0)==1
    print(f"DGR09: 140 filtered complexes, {pairs_count} same-level cancellations, {checks} exact persistence-rank comparisons PASS")
if __name__=="__main__":run()
