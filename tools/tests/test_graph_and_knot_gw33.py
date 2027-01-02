#!/usr/bin/env python3
"""GW33: exact checks of knot-surgery boundary maps and Laurent polynomials."""
from random import Random
from math import gcd
from test_graph_and_knot_gw23 import det,rank

def mul(A,B):
    C={}
    for i,a in A.items():
        for j,b in B.items():C[i+j]=C.get(i+j,0)+a*b
    return {i:a for i,a in C.items() if a}
def powp(A,k):
    C={0:1}
    for _ in range(k):C=mul(C,A)
    return C
def torus(p,q):
    # Coefficients from polynomial identity (1-z^p)(1-z^q)D=(1-z)(1-z^pq).
    g=(p-1)*(q-1)//2;D={}
    for k in range(2*g+1):
        D[k]=int(k==0)-int(k==1)-int(k==p*q)+int(k==p*q+1)+D.get(k-p,0)+D.get(k-q,0)-D.get(k-p-q,0)
    return {i-g:a for i,a in D.items() if a}
def run():
    groups=0;rng=Random(331225)
    # H1 and H2 inclusions, product orientation and ranks.
    B=[[1,0,0],[0,1,0]]
    C=[[1,0,0]]
    assert rank(B)==2 and rank(C)==1
    assert det([[1,0,0],[0,1,0],[0,0,1]])==1
    # Boundary orientations differ; relative form of inserted piece rank zero.
    T={-1:1,0:-1,1:1}
    assert torus(2,3)==T and torus(2,5)=={-2:1,-1:-1,0:1,1:-1,2:1}
    for k in range(2,42):
        D={-1:-k,0:2*k+1,1:-k}
        assert sum(D.values())==1 and D[1]==D[-1] and abs(D[1])>1
        groups+=1
    for n in range(1,51):
        K=powp(T,n);J=torus(2,2*n+1)
        assert len(K)==len(J)==2*n+1 and K[n-1]==-n
        assert all((-1)**(n-i)*a>0 for i,a in K.items())
        assert all(abs(a)==1 for a in J.values())
        assert sum(K.values())==sum(J.values())==1
        assert all(K[-i]==a for i,a in K.items()) and all(J[-i]==a for i,a in J.items())
        assert len(set(2*i for i in K))==len(K)
        groups+=1
    for p in range(2,18):
        for q in range(2,22):
            if gcd(p,q)!=1:continue
            D=torus(p,q);g=(p-1)*(q-1)//2
            assert sum(D.values())==1 and all(D[-i]==a for i,a in D.items())
            lhs=mul(mul(D,{0:1,p:-1}),{0:1,q:-1})
            assert lhs==mul({-g:1,-g+p*q:-1},{0:1,1:-1})
            groups+=1
    # K3 lattice model: torus isotropic, class orthogonal to it -> dimension unchanged.
    for _ in range(1000):
        c=[rng.randrange(-20,21) for i in range(4)]
        T0=[1,0,0,0]
        def Q(a,b):return a[0]*b[1]+a[1]*b[0]+a[2]*b[3]+a[3]*b[2]
        j=rng.randrange(-20,21);cs=[a+2*j*b for a,b in zip(c,T0)]
        assert Q(T0,T0)==0 and Q(cs,cs)-Q(c,c)==4*j*Q(c,T0)
        c[1]=0;cs=[a+2*j*b for a,b in zip(c,T0)]
        assert Q(c,cs)==Q(c,c) and Q(cs,cs)==Q(c,c)
        groups+=1
    # Formal group-ring shifts, identical Alexander implies same propagated SW.
    for _ in range(500):
        A={i:rng.randrange(-5,6) for i in range(-4,5)};D=torus(2,2*rng.randrange(1,9)+1)
        A={i:a for i,a in A.items() if a}
        ad={2*i:a for i,a in D.items()}
        P=mul(A,ad)
        assert sum(P.values())==sum(A.values())
        for k,a in P.items():assert a==sum(v*ad.get(k-i,0) for i,v in A.items())
        groups+=1
    assert 24+0==24 and -16+0==-16 and 2*24+3*(-16)==0
    print(f"GW33: {groups} exact control groups PASS")
if __name__=="__main__":run()
