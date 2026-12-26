#!/usr/bin/env python3
"""GW27 exact arithmetic: negative continued fractions, dual forms, correction."""
from fractions import Fraction as F
from math import gcd
from random import Random
from test_graph_and_knot_gw26 import solve
from test_graph_and_knot_gw23 import det

def expansion(a,b):
    v=[]
    while b:
        d=(a+b-1)//b
        v.append(d)
        a,b=b,d*b-a
    return v

def contfrac(v):
    t=F(v[-1])
    for a in v[-2::-1]:
        t=a-1/t
    return t

def mat(v):
    return [[-a if i==j else int(abs(i-j)==1) for j in range(len(v))]
            for i,a in enumerate(v)]

def tridiagonal(v,b):
    """Solve Q x=b by exact elimination; negative definite Q."""
    d=[F(-a) for a in v]; b=list(map(F,b))
    for i in range(1,len(v)):
        h=1/d[i-1]
        d[i]-=h;b[i]-=h*b[i-1]
    x=[F(0)]*len(v);x[-1]=b[-1]/d[-1]
    for i in range(len(v)-2,-1,-1):
        x[i]=(b[i]-x[i+1])/d[i]
    return x

def run():
    rng=Random(271225);count=0
    for p in range(2,46):
        for q in range(1,p):
            if gcd(p,q)!=1: continue
            v=expansion(p*p,p*q-1);n=len(v);A=mat(v)
            assert all(a>=2 for a in v) and contfrac(v)==F(p*p,p*q-1)
            assert expansion(*contfrac(v).as_integer_ratio())==v
            # Leading minors and cyclic boundary presentation.
            u,w=1,v[0]
            for a in v[1:]:
                u,w=w,a*w-u
                assert w>u>0
            assert w==p*p
            coeff=[1]
            if n>1: coeff.append(v[0])
            while len(coeff)<n:
                coeff.append(v[len(coeff)-1]*coeff[-1]-coeff[-2])
            assert all(sum(a*c for a,c in zip(row,coeff))%(p*p)==0 for row in A)
            assert coeff[0]==1
            e=[1]+[0]*(n-1)
            z=tridiagonal(v,e)
            assert -z[0]==F(p*q-1,p*p)
            assert all(sum(a*x for a,x in zip(row,z))==b for row,b in zip(A,e))
            assert gcd(p,p*q-1)==1
            k=[a-2 for a in v]
            x=tridiagonal(v,k)
            assert all(sum(a*c for a,c in zip(row,x))==b for row,b in zip(A,k))
            assert sum(a*b for a,b in zip(k,x))==-n
            areas=[F(rng.randrange(1,20),rng.randrange(1,20)) for a in v]
            assert -sum(a*b for a,b in zip(x,areas))>0
            if p<=15:
                assert solve(A,k)==x and solve(A,e)==z
                assert det(A)==(-1)**n*p*p
            if q==1:
                assert v==[p+2]+[2]*(p-2)
                assert x==[F(-(p-i),p) for i in range(1,p)]
            count+=1
    # Finite independent rational fraction checks.
    for _ in range(800):
        n=rng.randrange(1,9);v=[rng.randrange(2,10) for _ in range(n)]
        f=contfrac(v);assert expansion(f.numerator,f.denominator)==v
        x=[rng.randrange(-10,11) for _ in v]
        t=sum(-sum(a*b for a,b in zip(row,x))*c for row,c in zip(mat(v),x))
        s=(v[0]*x[0]**2 if n==1 else
            sum((a-b)**2 for a,b in zip(x,x[1:]))+
            (v[0]-1)*x[0]**2+(v[-1]-1)*x[-1]**2+
            sum((v[i]-2)*x[i]**2 for i in range(1,n-1)))
        assert t==s and (t>0 or not any(x))
        count+=1
    assert expansion(25,4)==[7,2,2,2]
    assert expansion(25,9)==[3,5,2]
    assert expansion(25,14)==[2,5,3]
    assert expansion(49,20)==[3,2,6,2]
    assert tridiagonal([3,5,2],[1,3,0])==[F(-3,5),F(-4,5),F(-2,5)]
    assert 4*11**2%25==9 and pow(21,-1,25)==6 and 16 not in (21,6)
    count+=6
    print(f"GW27: {count} exact groups PASS")
if __name__=="__main__":run()
