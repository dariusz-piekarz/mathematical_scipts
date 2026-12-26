#!/usr/bin/env python3
"""Independent exact models of Seifert local actions, gluing and geometry."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
import random
from test_graph_and_knot_gw23 import det, rank, inverse_entry, Q, minors_gcd

def cf(A):
    v=F(A[-1])
    for a in reversed(A[:-1]):v=a-1/v
    return v

def matrix_rel(b,pairs):
    n=len(pairs);A=[[0]*(n+1) for _ in range(n+1)]
    for i,(a,q) in enumerate(pairs):A[i][i]=a;A[i][n]=q;A[n][i]=1
    A[n][n]=-b
    return A

def multiply(x,y):
    a,b,c=x;d,e,f=y
    return (a+d,b+e,c+f+a*e)
def inverse(x):
    a,b,c=x
    return (-a,-b,-c+a*b)

def run():
    count=0
    # Twisted local cyclic action and the unimodular gluing basis.
    for a in range(2,31):
        for b in range(1,a):
            if gcd(a,b)!=1:continue
            p=(-pow(b,-1,a))%a
            s=(1+b*p)//a
            assert a*s-b*p==1
            k=-p
            q=pow(k,-1,a)
            assert gcd(q,a)==1 and (q*k-1)%a==0
            assert len({q*j%a for j in range(a)})==a
            assert all((q*j)%a!=0 for j in range(1,a))
            # orientation reversing: columns -meridian, longitude
            assert det([[-a,p],[-b,s]])==-1
            assert -a*p+p*a==0 and -b*p+s*a==1
            count+=1
    rng=random.Random(241225)
    for _ in range(1000):
        r=rng.randrange(1,5);arms=[[rng.randrange(2,7) for _ in range(rng.randrange(1,4))] for j in range(r)]
        b=rng.randrange(-4,3);fractions=[cf(arm) for arm in arms]
        pairs=[(v.numerator,v.denominator) for v in fractions]
        n=1+sum(map(len,arms));weights=[b];edges=[]
        for arm in arms:
            start=len(weights);weights.extend(-v for v in arm)
            edges.append((0,start))
            edges.extend((j,j+1) for j in range(start,len(weights)-1))
        A=Q(weights,edges)
        s=b+sum(fractions[i]**-1 for i in range(r))
        alpha=prod(v.numerator for v in fractions)
        assert det(A)==(-1)**(n-1)*alpha*s
        B=matrix_rel(b,pairs)
        assert det(B)==-alpha*s
        assert rank(A)==(n if s else n-1)
        assert rank(B)==(r+1 if s else r)
        if s:assert inverse_entry(A,0,0)==1/s
        count+=1
    # Specific torsion and Poincare examples via determinantal divisors.
    for b,pairs,expected in [(-2,[(2,1),(3,2),(5,4)],[1,1,1,1]),(-1,[(3,1)]*3,[1,1,3])]:
        A=matrix_rel(b,pairs);g=1
        for k,d in enumerate(expected,1):
            g*=d
            assert minors_gcd(A,k)==g
        assert rank(A)==len(expected)
        count+=1
    # Heisenberg law and central commutator.
    for _ in range(800):
        X,Y,Z=[tuple(rng.randrange(-5,6) for i in range(3)) for j in range(3)]
        assert multiply(multiply(X,Y),Z)==multiply(X,multiply(Y,Z))
        assert multiply(X,inverse(X))==(0,0,0)==multiply(inverse(X),X)
        comm=multiply(multiply(multiply(X,Y),inverse(X)),inverse(Y))
        assert comm==(0,0,X[0]*Y[1]-Y[0]*X[1])
        count+=1
    A=[[0,-1],[1,1]]
    B=[[1,0],[0,1]]
    orders=[]
    for k in range(1,7):
        B=[[sum(B[i][h]*A[h][j] for h in range(2)) for j in range(2)] for i in range(2)]
        if k<=3:orders.append(abs(det([[B[i][j]-(i==j) for j in range(2)] for i in range(2)])))
    assert orders==[1,3,4] and B==[[1,0],[0,1]]
    assert 60*(F(1,2)+F(1,3)+F(1,5)-1)==2
    assert 6*(F(1,2)+F(1,3)+F(1,6)-1)==0
    assert F(1,2)+F(1,3)+F(1,7)-1==-F(1,42)
    count+=3
    print(f"GW24: {count} exact groups PASS")
if __name__=="__main__":run()
