"""Finite exact checks for local coefficient projectors and dyadic rates."""
from fractions import Fraction as F
from math import comb
from itertools import combinations
n=0
def check(b):
    global n
    assert b
    n+=1
def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for j,x in enumerate(a):c[j]+=x
    for j,x in enumerate(b):c[j]+=x
    return c
def scale(a,u):return [u*x for x in a]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def ev(a,x):return sum(y*x**i for i,y in enumerate(a))
def prod(t):
    x=F(1)
    for v in t:x*=v
    return x
def elem(t,k):return sum(prod(v) for v in combinations(t,k))
def solve(A,b):
    A=[list(map(F,row))+[F(v)] for row,v in zip(A,b)]
    for i in range(len(A)):
        k=next(k for k in range(i,len(A)) if A[k][i])
        A[k],A[i]=A[i],A[k];q=A[i][i];A[i]=[x/q for x in A[i]]
        for k in range(len(A)):
            if k!=i:
                q=A[k][i];A[k]=[x-q*y for x,y in zip(A[k],A[i])]
    return [row[-1] for row in A]
for p in range(1,6):
    for mult in [1,p,p+1]:
        t=[F(0)]*(p+1)+[F(1,17)]*mult+[F(5,6)]*(p+1-mult+1 if mult>1 else 1)+[F(1)]*(p+1)
        nbas=len(t)-p-1
        pieces={}
        for l in range(len(t)-1):
            if t[l]==t[l+1]:continue
            base=[[F(i==l)] for i in range(len(t)-1)]
            for k in range(1,p+1):
                prev=base;base=[]
                for i in range(len(prev)-1):
                    d=t[i+k]-t[i]; e=t[i+k+1]-t[i+1]
                    A=mul(prev[i],[-t[i]/d,1/d]) if d else [F(0)]
                    B=mul(prev[i+1],[t[i+k+1]/e,-1/e]) if e else [F(0)]
                    base.append(add(A,B))
            pieces[l]=base
            for z in range(1,9):
                x=t[l]+F(z,9)*(t[l+1]-t[l])
                vals=[ev(B,x) for B in base]
                grev=[sum(t[i+1:i+p+1])/p for i in range(nbas)]
                check(sum(vals)==1 and sum(a*b for a,b in zip(vals,grev))==x)
        coeff=[F((-1)**i*(i+3),5) for i in range(nbas)]
        for i in range(nbas):
            l=max([l for l in pieces if i<=l<=i+p],key=lambda l:t[l+1]-t[l])
            c,L=t[l],t[l+1]-t[l]
            P=[F(0)]
            for j,B in enumerate(pieces[l]):P=add(P,scale(B,coeff[j]))
            # Change to local u and recover the spline polynomial via moments.
            U=[F(0)]
            for j,b in enumerate(P):
                U=add(U,[b*comb(j,k)*c**(j-k)*L**k for k in range(j+1)])
            M=[[F(1,j+k+1) for k in range(p+1)] for j in range(p+1)]
            b=[sum(U[k]*F(1,j+k+1) for k in range(len(U))) for j in range(p+1)]
            R=solve(M,b)
            check(R==(U+[F(0)]*(p+1))[:p+1])
            v=[(t[i+j]-c)/L for j in range(1,p+1)]
            check(sum(R[k]*elem(v,k)/comb(p,k) for k in range(p+1))==coeff[i])
# Geometric inverse rate for exact rational 2^{-js}, s integer 1..r−1.
for r in range(2,8):
    for s in range(1,r):
        for m in range(20):
            S=sum(F(1,2**(r*(m-j)))*F(1,2**(s*(j-1))) for j in range(1,m+1))
            C=F(2**s)/(1-F(1,2**(r-s)))
            check(S<=C*F(1,2**(s*m)))
print(f"TA-18: {n} exact assertions PASS")
