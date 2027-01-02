"""Finite exact regressions for digit carries, precision balls, inversion."""
from itertools import product
from math import gcd
from fractions import Fraction as F

def vp(x,p):
    if x==0:return float('inf')
    e=0
    while x%p==0:x//=p;e+=1
    return e

def digits(x,p,n):
    out=[]
    for _ in range(n):
        x,d=divmod(x,p);out.append(d)
    return out

def value(ds,p):return sum(d*p**j for j,d in enumerate(ds))
count=0
for p in (2,3,5):
    n=3;Q=p**n
    for A,B in product(range(Q),repeat=2):
        a,b=digits(A,p,n),digits(B,p,n)
        for sig in (-1,1):
            carry=0;ds=[]
            for j in range(n):
                carry,d=divmod(a[j]+sig*b[j]+carry,p)
                ds.append(d)
                assert carry in ({0,1} if sig==1 else {0,-1})
                count+=1
            assert value(ds,p)==(A+sig*B)%Q
            count+=1
        carry=0;ds=[]
        for j in range(n):
            t=sum(a[k]*b[j-k] for k in range(j+1))
            carry,d=divmod(t+carry,p);ds.append(d)
            assert carry>=0;count+=1
        assert value(ds,p)==A*B%Q;count+=1
    def ball(x,N):
        return {z for z in range(Q) if (z-x)%(p**min(n,N))==0}
    for N,M in product(range(n+1),repeat=2):
        for x,y in product(range(p**N),range(p**M)):
            X,Y=ball(x,N),ball(y,M)
            assert {(a+b)%Q for a in X for b in Y}==ball(x+y,min(N,M))
            assert {(a-b)%Q for a in X for b in Y}==ball(x-y,min(N,M))
            L=min(N+vp(y,p),M+vp(x,p),N+M)
            assert {(a*b)%Q for a in X for b in Y}==ball(x*y,L)
            count+=3
    for N in range(1,n+1):
        for x in range(p**N):
            if x%p:
                X=ball(x,N);xi=pow(x,-1,Q)
                assert {pow(a,-1,Q) for a in X}==ball(xi,N)
                count+=1
    for N in range(1,8):
        modulus=p**N
        for A in range(1,40):
            if A%p==0:continue
            b=pow(A,-1,p);prec=1
            while prec<N:
                b=b*(2-A*b)%modulus;prec*=2
                assert (1-A*b)%(p**min(N,prec))==0
                count+=1
            assert A*b%modulus==1
            count+=1
print(count,'exact checks passed')
