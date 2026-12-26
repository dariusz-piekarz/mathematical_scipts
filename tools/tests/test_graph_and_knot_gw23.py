#!/usr/bin/env python3
"""Independent exact linear algebra for plumbing trees and fiber matrices."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd
import random

def det(M):
    A=[list(map(F,row)) for row in M]; n=len(A); ans=F(1)
    for k in range(n):
        q=next((i for i in range(k,n) if A[i][k]),None)
        if q is None:return F(0)
        if q!=k:A[q],A[k]=A[k],A[q];ans=-ans
        p=A[k][k];ans*=p
        for i in range(k+1,n):
            v=A[i][k]/p
            for j in range(k+1,n):A[i][j]-=v*A[k][j]
            A[i][k]=0
    return ans
def rank(M,mod=None):
    if not M:return 0
    A=[list(row) if mod else list(map(F,row)) for row in M]; r=0
    for j in range(len(A[0])):
        q=next((i for i in range(r,len(A)) if A[i][j]%mod),None) if mod else next((i for i in range(r,len(A)) if A[i][j]),None)
        if q is None:continue
        A[q],A[r]=A[r],A[q]
        d=pow(A[r][j],-1,mod) if mod else 1/A[r][j]
        A[r]=[(v*d)%mod if mod else v*d for v in A[r]]
        for i in range(r+1,len(A)):
            c=A[i][j]
            A[i]=[(a-c*b)%mod if mod else a-c*b for a,b in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r
def inverse_entry(A,i,j):
    # (A^-1)ij = cofactor ji / det A
    B=[[a for c,a in enumerate(row) if c!=i] for r,row in enumerate(A) if r!=j]
    return (-1)**(i+j)*det(B)/det(A)
def Q(weights,edges):
    A=[[0]*len(weights) for _ in weights]
    for i,w in enumerate(weights):A[i][i]=w
    for i,j in edges:A[i][j]+=1;A[j][i]+=1
    return A
def matvec(A,x):return [sum(a*b for a,b in zip(row,x)) for row in A]
def quad(A,x):return sum(a*b for a,b in zip(x,matvec(A,x)))
def minors_gcd(A,k):
    n=len(A);g=0
    for rs in combinations(range(n),k):
        for cs in combinations(range(n),k):
            g=gcd(g,int(det([[A[i][j] for j in cs] for i in rs])))
    return g
def run():
    count=0
    # Finite exact chain determinant/cyclic relation recurrence.
    for n in range(1,5):
        for weights in product(range(-2,3),repeat=n):
            A=Q(weights,[(i,i+1) for i in range(n-1)])
            d0,d1=1,weights[0]
            for w in weights[1:]:d0,d1=d1,w*d1-d0
            assert det(A)==d1
            if n>1:assert gcd(int(det(A)),int(det([row[1:] for row in A[1:]])))==1
            count+=1
    # D_n and A_n: inverse entries, mod-2 rank and extremal minors.
    for n in range(1,31):
        A=Q([-2]*n,[(i,i+1) for i in range(n-1)])
        assert det(A)==(-1)**n*(n+1)
        assert inverse_entry(A,0,0)==-F(n,n+1)
        count+=1
    for n in range(4,26):
        # long-arm first, then central, then two leaves
        A=Q([-2]*n,[(i,i+1) for i in range(n-3)]+[(n-3,n-2),(n-3,n-1)])
        assert det(A)==(-1)**n*4
        assert rank(A,2)==n-(2 if n%2==0 else 1)
        assert -inverse_entry(A,0,0)==1
        assert -inverse_entry(A,0,n-2)==F(1,2)
        assert -inverse_entry(A,n-2,n-2)==F(n,4)
        count+=1
    A=Q([-2]*8,[(i,i+1) for i in range(6)]+[(2,7)])
    assert det(A)==1
    assert [det([row[:k] for row in A[:k]]) for k in range(1,9)]==[-2,3,-4,5,-6,7,-8,1]
    count+=1
    # Explicit fiber blowups and affine D4, determinantal divisors.
    for A,m,smith in [
        (Q([-1,-1],[(0,1)]),[1,1],[1]),
        (Q([-2,-1,-2],[(0,1),(1,2)]),[1,2,1],[1,1]),
        (Q([-2]*5,[(0,i) for i in range(1,5)]),[2,1,1,1,1],[1,1,2,2])
    ]:
        n=len(A)
        assert matvec(A,m)==[0]*n and rank(A)==n-1
        dd=1
        for k,s in enumerate(smith,1):
            dd*=s
            assert minors_gcd(A,k)==dd
        assert det(A)==0
        count+=1
    # Independent random connected graphs with integer positive kernel.
    rng=random.Random(231225)
    for _ in range(1200):
        n=rng.randrange(1,8);m=[rng.randrange(1,5) for i in range(n)]
        es={(rng.randrange(i),i) for i in range(1,n)}
        es|={(i,j) for i in range(n) for j in range(i+1,n) if rng.random()<.2}
        A=[[0]*n for i in range(n)]
        for i,j in es:
            a=m[i]*m[j]*rng.randrange(1,4)
            A[i][j]=A[j][i]=a;A[i][i]-=a*m[j]//m[i];A[j][j]-=a*m[i]//m[j]
        assert matvec(A,m)==[0]*n
        assert rank(A)==n-1
        x=[rng.randrange(-5,6) for i in range(n)]
        rhs=sum(A[i][j]*m[i]*m[j]*(F(x[i],m[i])-F(x[j],m[j]))**2 for i,j in es)
        assert -quad(A,x)==rhs and rhs>=0
        for j in range(n):
            B=[[a for k,a in enumerate(row) if k!=j] for i,row in enumerate(A) if i!=j]
            assert (-1)**(n-1)*det(B)>0
        count+=1
    # Leaf blow-down, congruence and determinants.
    for b,a in product(range(-5,6),range(-5,6)):
        A=Q([-1,b,a],[(0,1),(1,2)])
        P=[[1,1,0],[0,1,0],[0,0,1]]
        B=[[sum(P[k][i]*A[k][l]*P[l][j] for k in range(3) for l in range(3)) for j in range(3)] for i in range(3)]
        assert B==[[-1,0,0],[0,b+1,1],[0,1,a]]
        assert det(A)==-((b+1)*a-1)
        count+=1
    print(f"GW23: {count} exact algebraic groups PASS")
if __name__=="__main__":run()
