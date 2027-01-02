"""Finite models for Fredholm kernel, cokernel, dual condition and resolvent."""
from fractions import Fraction as Q
from itertools import product, permutations
count=0
def check(c):
    global count
    assert c
    count+=1
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)
def sub(A,B):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(A,B))
def add(A,B):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(A,B))
def scale(A,t):return tuple(tuple(x*t for x in r) for r in A)
def tr(A):return sum(A[i][i] for i in range(len(A)))
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def rank(A):
    A=[list(map(Q,r)) for r in A];m=len(A);n=len(A[0]);i=0
    for j in range(n):
        k=next((k for k in range(i,m) if A[k][j]),None)
        if k is None:continue
        A[i],A[k]=A[k],A[i]
        t=A[i][j];A[i]=[x/t for x in A[i]]
        for k in range(m):
            if k!=i:
                t=A[k][j];A[k]=[x-t*y for x,y in zip(A[k],A[i])]
        i+=1
        if i==m:break
    return i
def append(A,y):return tuple(tuple(r)+(t,) for r,t in zip(A,y))
def transpose(A):return tuple(zip(*A))
def vec(A,x):return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def det2(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj2(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
I=eye(2);Z=((0,0),(0,0))
for v in product((-1,0,1,3),repeat=4):
    R=(v[:2],v[2:]);L=sub(I,R);r=rank(L)
    check(r==rank(transpose(L)))
    check((r==2)==(det2(L)!=0))
    check(mul(L,adj2(L))==scale(I,det2(L)))
    check(mul(adj2(L),L)==scale(I,det2(L)))
    # im L iff Ry lies in L(R(E)).
    LR=mul(L,R)
    for y in product((-1,0,1),repeat=2):
        ok=rank(append(L,y))==r
        Ry=vec(R,y)
        check(ok==(rank(append(LR,Ry))==rank(LR)))
        for f in product((-1,0,1),repeat=2):
            if vec(transpose(L),f)==(0,0) and ok:check(dot(f,y)==0)
    # P_R(z) = I + z(R - trace(R) I), higher coefficients all zero.
    V1=sub(R,scale(I,tr(R)))
    V2=add(scale(I,det2(R)),mul(R,V1))
    check(V2==Z)
    for a in (Q(0),Q(1),Q(3),Q(1,3)):
        H=sub(I,scale(R,a));P=add(I,scale(V1,a))
        check(mul(H,P)==scale(I,det2(H)) and mul(P,H)==scale(I,det2(H)))
# Local finite rank reduction A(I-W), A invertible and small C=3I.
A=scale(I,-2);Ainv=scale(I,Q(-1,2))
for v in product((-1,0,1),repeat=4):
    R=(v[:2],v[2:]);T=add(scale(I,3),R);W=mul(Ainv,R)
    L=sub(I,T);LW=sub(I,W)
    check(L==mul(A,LW))
    check(rank(L)==rank(LW))
    check(det2(L)==det2(A)*det2(LW))
# Quantitative bound for diagonal finite-rank approximations.
for exponents in product(range(-1,4),repeat=4):
    moduli=tuple(Q(3)**(-i) for i in exponents)
    for r in range(4):
        M=max(moduli); delta=max(moduli[r:])
        for h in range(-2,3):
            H=Q(3)**h
            if H*delta>=1:continue
            for N in range(r,5):
                if (H*M)**r*(H*delta)**(N+1-r)<1:
                    check(sum(H*v>=1 for v in moduli)<=N)
print(f'{count} exact assertions PASS')
