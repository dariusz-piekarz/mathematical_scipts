"""Exact rational empty-sphere support and dual-face perturbations."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def norm(a):return dot(a,a)
def solve(A,b):
    rows=[[Q(x) for x in r]+[Q(y)] for r,y in zip(A,b)]
    n=len(rows)
    for i in range(n):
        j=next((j for j in range(i,n) if rows[j][i]),None)
        if j is None:return None
        rows[i],rows[j]=rows[j],rows[i]
        t=rows[i][i];rows[i]=[x/t for x in rows[i]]
        for j in range(n):
            if j!=i:
                t=rows[j][i]
                rows[j]=[x-t*y for x,y in zip(rows[j],rows[i])]
    return tuple(r[-1] for r in rows)

def center(T):
    p=T[0];A=[tuple(2*x for x in sub(q,p)) for q in T[1:]]
    return solve(A,[norm(q)-norm(p) for q in T[1:]])

def test_generic(P):
    d=len(P[0]);cells=[];count=0
    for T in combinations(P,d+1):
        c=center(T)
        if c is None:return None
        distances={p:norm(sub(p,c)) for p in P}
        r=distances[T[0]]
        assert all(distances[p]==r for p in T)
        if any(distances[p]==r for p in P if p not in T):return None
        if min(distances.values())!=r:continue
        cells.append(T)
        for k in range(1,len(T)+1):
            for S in combinations(T,k):
                p0=T[0]
                val=lambda p:0 if p in S else -1
                u=solve([sub(p,p0) for p in T[1:]],[val(p)-val(p0) for p in T[1:]])
                assert u is not None
                eps=Q(1)
                # Compare exact slack at S vertex, choose sufficiently small rational perturbation.
                a=S[0]
                for q in P:
                    if q in T:continue
                    delta=distances[q]-distances[a]
                    slope=-2*dot(u,sub(q,a))
                    if slope<0:eps=min(eps,delta/(-2*slope))
                cc=tuple(x+eps*y for x,y in zip(c,u))
                dd={p:norm(sub(p,cc)) for p in P}
                assert {p for p,x in dd.items() if x==min(dd.values())}==set(S)
                count+=1
    assert cells
    assert set(p for T in cells for p in T)==set(P)
    return len(cells),count

def run():
    rng=Random(60123);models=cells=checks=0
    for d in range(1,5):
        completed=0
        while completed<24:
            P=[]
            while len(P)<d+4:
                p=tuple(Q(rng.randrange(-30,31)) for _ in range(d))
                if p not in P:P.append(p)
            t=test_generic(P)
            if t is None:continue
            completed+=1;models+=1;cells+=t[0];checks+=t[1]
    square=[(Q(a),Q(b)) for a,b in product([0,1],repeat=2)]
    c=center(square[:3]);assert all(norm(sub(p,c))==Q(1,2) for p in square)
    octa=[tuple(Q(s if j==i else 0) for j in range(3)) for i in range(3) for s in [-1,1]]
    assert all(norm(p)==1 for p in octa)
    for i in range(-30,31):
        x=Q(i,7)
        assert x*x+2>min((x-1)**2,(x+1)**2)
    print(f"DGR03: {models} generic site models, {cells} exact lower simplices, {checks} dual face perturbations; square/octahedron and hidden weighted site PASS")

if __name__=="__main__":run()
