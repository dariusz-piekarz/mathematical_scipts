#!/usr/bin/env python3
"""Independent exact Kirby matrix, Dehn slope and framing checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import random
from test_graph_and_knot_gw23 import det, rank, inverse_entry

def tr(A): return [list(row) for row in zip(*A)]
def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def mv(A,x): return [sum(a*b for a,b in zip(row,x)) for row in A]
def inv(A):
    return [[inverse_entry(A,i,j) for j in range(len(A))] for i in range(len(A))]
def paired(A,x,y): return -sum(a*b for a,b in zip(x,mv(A,y)))
def run():
    ncheck=0
    rng=random.Random(251225)
    for _ in range(1200):
        n=rng.randrange(1,5)
        B=[[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i,n): B[i][j]=B[j][i]=rng.randrange(-5,6)
        ell=[rng.randrange(-3,4) for _ in range(n)]
        e=rng.choice((-1,1))
        Q=[row+[ell[i]] for i,row in enumerate(B)]+[ell+[e]]
        P=[[int(i==j) for j in range(n+1)] for i in range(n+1)]
        for j in range(n):P[n][j]=-e*ell[j]
        S=[[B[i][j]-e*ell[i]*ell[j] for j in range(n)] for i in range(n)]
        D=[row+[0] for row in S]+[[0]*n+[e]]
        assert mm(mm(tr(P),Q),P)==D
        assert det(Q)==e*det(S)
        assert rank(Q)==rank(S)+1
        x=[rng.randrange(-3,4) for _ in range(n+1)]
        y=[rng.randrange(-3,4) for _ in range(n+1)]
        px=mv(tr(P),x);py=mv(tr(P),y)
        assert px[:-1]==[a-e*x[-1]*b for a,b in zip(x[:-1],ell)]
        if det(Q):
            assert (paired(inv(Q),x,y)-paired(inv(S),px[:-1],py[:-1])).denominator==1
        # independent slide: column add, check diagonal/off-diagonal and pairing
        i,j=rng.sample(range(n+1),2)
        T=[[int(k==l) for l in range(n+1)] for k in range(n+1)]
        T[j][i]=e
        Q2=mm(mm(tr(T),Q),T)
        assert Q2[i][i]==Q[i][i]+2*e*Q[i][j]+Q[j][j]
        assert all(Q2[i][k]==Q[i][k]+e*Q[j][k] for k in range(n+1) if k!=i)
        assert det(Q2)==det(Q)
        if det(Q):assert paired(inv(Q),x,y)==paired(inv(Q2),mv(tr(T),x),mv(tr(T),y))
        ncheck+=1
    # primitive slope transformation for slam-dunk r integral and s=c/d.
    for r,c,d in product(range(-4,5),range(-5,6),range(1,6)):
        if c==0 or gcd(c,d)!=1:continue
        assert gcd(r*c-d,c)==1
        assert F(r*c-d,c)==r-F(d,c)
        if r*c==d:assert abs(c)==1
        ncheck+=1
    assert abs(det([[1,2],[1,4]]))==2 and F(1,2)-F(1,4)==F(1,4)
    # Framing/contact arithmetic and rotation changes.
    for k in range(0,20):
        tb=-1-k;n=tb-1
        rots={p-(k-p) for p in range(k+1)}
        assert rots==set(range(-k,k+1,2))
        assert n==-2-k
        assert all((n-r)%2==0 for r in rots)
        ncheck+=1
    assert paired(inv([[-2]]),[1],[1])==F(1,2)
    assert paired(inv([[-3,-1],[-1,-4]]),[1,0],[1,0])==F(4,11)
    print(f"GW25: {ncheck} exact groups PASS")
if __name__=="__main__":run()
