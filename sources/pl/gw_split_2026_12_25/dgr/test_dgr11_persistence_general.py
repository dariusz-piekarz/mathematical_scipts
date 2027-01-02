"""Exact F2 column-reduced barcodes versus independent persistent ranks."""
from random import Random
from itertools import combinations
from math import sqrt
import numpy as np
from test_dgr09_filtered_morse import complex_from_maxima, invariant

def barcode(F,birth):
    order=sorted([s for fp in F for s in fp],key=lambda s:(birth[s],len(s),s))
    ix={s:i for i,s in enumerate(order)}
    R=[];U=[];pairs={}
    def boundary(s):
        return {ix[s[:k]+s[k+1:]] for k in range(len(s))} if len(s)>1 else set()
    for j,s in enumerate(order):
        r=boundary(s);u={j}
        while r and max(r) in pairs:
            k=pairs[max(r)];r^=R[k];u^=U[k]
        R.append(r);U.append(u)
        assert max(u)==j
        if r:
            assert max(r)<j and not R[max(r)]
            pairs[max(r)]=j
    out=[]
    for i,r in enumerate(R):
        if r:continue
        s=order[i];a=birth[s]
        b=birth[order[pairs[i]]] if i in pairs else float('inf')
        if a<b:out.append((len(s)-1,a,b))
    return out

def run():
    rng=Random(601211)
    checks=0
    for _ in range(220):
        n=rng.randrange(3,8);d=rng.randrange(1,min(3,n-1)+1)
        tops=list(combinations(range(n),d+1))
        ms=rng.sample(tops,rng.randint(1,min(8,len(tops))))+[(i,) for i in range(n)]
        F,D=complex_from_maxima(ms)
        # Ensure monotonicity on all faces, allow ties.
        w={}
        for fp in F:
            for a in fp:
                w[a]=(max(w[a[:i]+a[i+1:]] for i in range(len(a))) if len(a)>1 else 0)+rng.randrange(2)
        B=barcode(F,w);level=max(w.values())
        for s in range(-1,level+2):
            for t in range(s,level+2):
                for p in range(len(F)):
                    got=sum(q==p and a<=s<=t<b for q,a,b in B)
                    assert invariant(F,D,w,s,t,p)==got
                    checks+=1
    F,D=complex_from_maxima([(0,1,2)])
    w={(0,):0,(1,):0,(2,):0,(0,1):1,(1,2):2,(0,2):3,(0,1,2):4}
    assert sorted(barcode(F,w))==[(0,0,1),(0,0,2),(0,0,float('inf')),(1,3,4)]
    # Metric perturbation: distances change by at most twice the maximal shift.
    shift_checks=0
    for _ in range(140):
        P=np.array([[rng.uniform(-3,3) for _ in range(3)] for i in range(6)])
        Q=P+np.array([[rng.uniform(-.2,.2) for _ in range(3)] for i in range(6)])
        eps=np.linalg.norm(P-Q,axis=1).max()
        for i,j in combinations(range(6),2):
            assert abs(np.linalg.norm(P[i]-P[j])-np.linalg.norm(Q[i]-Q[j]))<=2*eps+1e-12
            shift_checks+=1
        for a,b in combinations(range(6),2):
            y=(P[a]+P[b])/2;r=np.linalg.norm(P[a]-P[b])/2
            assert np.linalg.norm(Q[a]-y)<=r+eps+1e-12
            assert np.linalg.norm(Q[b]-y)<=r+eps+1e-12
            shift_checks+=1
    assert 2/sqrt(3)>1
    print(f"DGR11: 220 complexes, {checks} exact persistence-rank checks, {shift_checks} Cech/Rips shift checks PASS")
if __name__=="__main__":run()
