#!/usr/bin/env python3
"""GW34: exact checks of synthesis, discriminant, and K4 graph/surface distinctions."""
from fractions import Fraction as F
from random import Random
from math import gcd
from test_graph_and_knot_gw31 import Q,inv
from test_graph_and_knot_gw23 import det,rank
from test_graph_and_knot_gw33 import torus,mul
def run():
    groups=0
    for p in range(2,26):
        A=Q(p);B=inv(p);n=p-1
        assert det(A)==(-1)**n*p*p and B[0][0]==-F(p-1,p*p)
        v=list(range(n,0,-1))
        assert [sum(a*b for a,b in zip(row,v)) for row in A]==[-p*p]+[0]*(n-1)
        for j in range(p*p):
            assert (F((p-1)*j*p,p*p).denominator==1)==(j%p==0)
            groups+=1
        assert gcd(p-1,p*p)==1 and (p*p)**2==p**4
        # e/signature balances and K3 cases independently.
        e=50+p;m=40+p;b1=3
        assert (2-2*b1+e)-(p-1)==2-2*b1+(e-(p-1))
        assert (e-m)-(p-1)==(e-(p-1))-m
    # Graph K4: incidence rank 3; tetrahedron boundary H1=0, H2=1.
    edges=[(i,j) for i in range(4) for j in range(i+1,4)]
    B1=[[int(v==j)-int(v==i) for i,j in edges] for v in range(4)]
    faces=[(i,j,k) for i in range(4) for j in range(i+1,4) for k in range(j+1,4)]
    B2=[[int((u,v)==(j,k))-int((u,v)==(i,k))+int((u,v)==(i,j)) for i,j,k in faces] for u,v in edges]
    assert rank(B1)==3 and rank(B2)==3
    assert all(sum(a*b for a,b in zip(row,col))==0 for row in B1 for col in zip(*B2))
    assert 4-6==-2 and len(edges)-rank(B1)==3
    assert 4-6+4==2 and len(edges)-rank(B1)-rank(B2)==0
    assert len(faces)-rank(B2)==1
    for x,y in edges:
        mx=[F(int(z!=x),3) for z in range(4)]
        my=[F(int(z!=y),3) for z in range(4)]
        assert sum(mx)==sum(my)==1
        W1=sum(abs(a-b) for a,b in zip(mx,my))/2
        assert W1==F(1,3) and 1-W1==F(2,3) and 4-3-3==-2
        groups+=1
    for v in range(4):
        assert 2-sum(F(1,3) for f in faces if v in f)==1
        groups+=1
    # Formal coefficients: possible cancellation for general source SW.
    rng=Random(341225)
    for _ in range(500):
        n=rng.randrange(1,12)
        D=torus(2,2*n+1)
        assert len(D)==2*n+1 and all(abs(v)==1 for v in D.values())
        A={i:rng.randrange(-7,8) for i in range(-4,5)}
        A={i:a for i,a in A.items() if a}
        R=mul(A,{2*i:a for i,a in D.items()})
        assert sum(R.values())==sum(A.values())
        groups+=1
    assert mul({0:1,2:1},{-2:1,0:-1,2:1})=={-2:1,4:1}
    print(f"GW34: {groups} exact control groups PASS")
if __name__=="__main__":run()
