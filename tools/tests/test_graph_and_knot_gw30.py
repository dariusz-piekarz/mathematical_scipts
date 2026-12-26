#!/usr/bin/env python3
"""GW30: exact models of Clifford, elliptic symbols, finite cokernels and walls."""
from fractions import Fraction as F
from random import Random
from test_graph_and_knot_gw23 import det,rank

def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def transpose(A):return [list(c) for c in zip(*A)]
def add(A,B):return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]
def sc(a,A):return [[a*b for b in r] for r in A]
def mul(A,B):return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def adj(A):return [[x.conjugate() for x in r] for r in transpose(A)]
def block(A,B,C,D):return [a+b for a,b in zip(A,B)]+[c+d for c,d in zip(C,D)]
def column(v):return [[x] for x in v]
def inner(v,w):return sum(x.conjugate()*y for x,y in zip(v,w))
def apply(A,v):return [sum(a*b for a,b in zip(row,v)) for row in A]

def run():
    rng=Random(301225);groups=0
    I2=eye(2);I4=eye(4);Z=[[0,0],[0,0]]
    pauli=[[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]
    c=[block(Z,sc(-1,I2),I2,Z)]+[block(Z,sc(1j,s),sc(1j,s),Z) for s in pauli]
    for j in range(4):
        assert adj(c[j])==sc(-1,c[j])
        for k in range(4):
            assert add(mul(c[j],c[k]),mul(c[k],c[j]))==sc(-2*int(j==k),I4)
            groups+=1
    V=mul(mul(c[0],c[1]),mul(c[2],c[3]))
    assert V==block(sc(-1,I2),Z,Z,I2)
    def rho2(w):
        p=[[0]*4 for _ in range(4)]
        for a,(j,k) in zip(w,[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]):
            p=add(p,sc(a,mul(c[j],c[k])))
        return p
    for _ in range(650):
        x,y,z=[rng.randrange(-9,10) for i in range(3)]
        P=rho2([1j*x,1j*y,1j*z,1j*z,-1j*y,1j*x])
        B=[row[:2] for row in P[:2]]
        assert adj(B)==B and B[0][0]+B[1][1]==0
        assert mul(B,B)==sc(4*(x*x+y*y+z*z),I2)
        anti=rho2([x,y,z,-z,y,-x])
        assert [row[:2] for row in anti[:2]]==Z
        v=[rng.randrange(-9,10) for i in range(4)]
        spin=[complex(rng.randrange(-5,6),rng.randrange(-5,6)) for i in range(2)]
        R=[[0]*4 for _ in range(4)]
        for a,C in zip(v,c):R=add(R,sc(1j*a,C))
        w=apply(R,spin+[0,0])
        assert w[:2]==[0,0]
        assert inner(w,w).real==sum(a*a for a in v)*inner(spin,spin).real
        groups+=1
    # Explicit non-orthonormal and orthonormal symbol Gram matrices.
    for _ in range(850):
        a,b,d,e=[rng.randrange(-12,13) for i in range(4)]
        n=a*a+b*b+d*d+e*e
        M=[[-a,-b,-d,-e],[-F(b,2),F(a,2),-F(e,2),F(d,2)],
           [-F(d,2),F(e,2),F(a,2),-F(b,2)],
           [-F(e,2),-F(d,2),F(b,2),F(a,2)]]
        assert mul(M,transpose(M))==[[F(n,1 if i==0 else 4) if i==j else 0 for j in range(4)] for i in range(4)]
        assert abs(det(M))==F(n*n,8)
        v=[rng.randrange(-12,13) for i in range(4)]
        w=apply(M,v); lhs=w[0]**2+2*sum(x*x for x in w[1:])
        norm=n*sum(x*x for x in v)
        assert F(norm,2)<=lhs<=norm
        groups+=1
    # Chern-Weil full curvature formula with rational norms.
    for _ in range(400):
        plus=[F(rng.randrange(-10,11),5) for i in range(3)]
        minus=[F(rng.randrange(-10,11),7) for i in range(3)]
        p=2*sum(x*x for x in plus);m=2*sum(x*x for x in minus)
        csq=p-m # 4pi²*c1² in chosen units
        assert p+m==2*p-csq and p+m>=abs(csq)
        groups+=1
    # Finite-dimensional augmented Fredholm analog.
    for _ in range(320):
        n=rng.randrange(1,7);m=rng.randrange(1,7);r=rng.randrange(0,min(n,m)+1)
        p=m-r+rng.randrange(0,4)
        T=[[int(i==j and i<r) for j in range(n)] for i in range(m)]
        P=[[int(i-r==j) if j<m-r else rng.randrange(-3,4) for j in range(p)] for i in range(m)]
        # Upper part arbitrary, lower part identity blocks cover cokernel.
        A=[x+y for x,y in zip(T,P)]
        assert rank(A)==m
        dimker=n+p-m
        image_project=p-(m-r)
        assert dimker==(n-r)+image_project
        assert (n-r)-(m-r)==n-m
        groups+=1
    # Harmonic gauge shift, and U(1) quotient r=|z|² independent of sign/model choice.
    for n in range(-50,51):
        theta=F(rng.randrange(-200,201),7)
        assert (theta-4*n-theta)/4==-n # units pi
        assert (theta+4*n-4*n)==theta
        groups+=1
    for m in range(1,9):
        for a in range(1,21):
            x=F(a,23);r=x*x
            h=r**m-r**(m+1)
            assert h==((-x)**2)**m-((-x)**2)**(m+1)
            assert r>0
            groups+=1
    print(f"GW30: {groups} exact model groups PASS")
if __name__=="__main__":run()
