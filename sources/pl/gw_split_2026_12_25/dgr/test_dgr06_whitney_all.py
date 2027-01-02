"""Exact rational cochain/Whitney identities in all degrees up to five."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial
from random import Random

def clean(A):return {i:v for i,v in A.items() if v}
def add(A,B,c=1):
    C=dict(A)
    for i,v in B.items():C[i]=C.get(i,0)+c*v
    return clean(C)
def wedge(A,B):
    C={}
    for i,x in A.items():
        for j,y in B.items():
            if set(i)&set(j):continue
            s=(-1)**sum(a>b for a in i for b in j)
            k=tuple(sorted(i+j))
            C[k]=C.get(k,0)+s*x*y
    return clean(C)
def product(A):
    r={():1}
    for a in A:r=wedge(r,a)
    return r
def grads(n):
    return [{(j,):-1 for j in range(n)}]+[{(j,):1} for j in range(n)]
def whitney(I,L,G):
    if len(set(I))!=len(I):return {}
    r={}
    for j,i in enumerate(I):
        r=add(r,product([G[k] for k in I[:j]+I[j+1:]]),
              factorial(len(I)-1)*(-1)**j*L[i])
    return r
def derivative(I,G):
    return {k:factorial(len(I))*v for k,v in product([G[i] for i in I]).items()}
def run():
    rng=Random(60126);identities=traces=0
    for n in range(1,6):
        G=grads(n)
        for p in range(n+1):
            faces=list(combinations(range(n+1),p+1))
            for J in faces:
                localG=grads(p)
                GJ=[localG[J.index(i)] if i in J else {} for i in range(n+1)]
                LJ=[Q(1,p+1) if i in J else Q(0) for i in range(n+1)]
                for I in faces:
                    actual=whitney(I,LJ,GJ)
                    expected={tuple(range(p)):factorial(p)} if I==J else {}
                    assert actual==expected,(n,p,I,J,actual,expected)
                    traces+=1
            if p==n:continue
            for _ in range(30):
                raw=[rng.randrange(1,10) for i in range(n+1)]
                L=[Q(v,sum(raw)) for v in raw]
                z={I:Q(rng.randrange(-8,9),5) for I in faces}
                dW={}
                for I in faces:dW=add(dW,derivative(I,G),z[I])
                Wd={}
                for J in combinations(range(n+1),p+2):
                    dz=sum((-1)**j*z[J[:j]+J[j+1:]] for j in range(p+2))
                    Wd=add(Wd,whitney(J,L,G),dz)
                assert dW==Wd,(n,p,dW,Wd)
                identities+=1
    print(f"DGR06: {traces} exact Whitney trace/integration basis checks, {identities} rational all-degree chain identities PASS")
if __name__=="__main__":run()
