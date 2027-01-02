"""Finite models: generalized eigenspaces, pole orders, Newton slopes, polynomial grouping."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
count=0
def check(c):
    global count
    assert c
    count+=1
def v(x):
    x=Q(x); assert x
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return e
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)
def sub(A,B):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(A,B))
def add(A,B):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(A,B))
def scale(A,t):return tuple(tuple(x*t for x in r) for r in A)
def diag(v):return tuple(tuple(x if i==j else 0 for j in range(len(v))) for i,x in enumerate(v))
def power(A,k):
    B=eye(len(A))
    for _ in range(k):B=mul(B,A)
    return B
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
def poly_mul(A,B):
    C=[Q(0)]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B):C[i+j]+=x*y
    return C
def slopes(c):
    hull=[]
    for i,x in enumerate(c):
        if not x:continue
        p=(i,v(x))
        def sl(a,b):return Q(b[1]-a[1],b[0]-a[0])
        while len(hull)>=2 and sl(hull[-2],hull[-1])>=sl(hull[-1],p):hull.pop()
        hull.append(p)
    return [Q(b[1]-a[1],b[0]-a[0]) for a,b in zip(hull,hull[1:]) for _ in range(b[0]-a[0])]
for d in range(1,7):
    n=d+2;J=tuple(tuple(int(j==i+1 and i<d-1) for j in range(n)) for i in range(n))
    for e in (-2,-1,0,1,2):
        lam=Q(3)**e;mu=lam*3
        T=add(diag((lam,)*d+(mu,mu)),J)
        I=eye(n);A=sub(I,scale(T,1/lam));B=sub(I,scale(T,1/mu))
        for k in range(1,d+3):
            check(n-rank(power(A,k))==min(k,d))
            check(n-rank(power(B,k))==2)
        P=diag((1,)*d+(0,0));S=sub(I,P)
        check(mul(P,S)==scale(I,0) and mul(S,P)==scale(I,0))
        check(mul(power(A,d),P)==scale(I,0))
        check(rank(mul(power(A,d),S))==2)
        check(rank(mul(power(A,d-1),P))==1)
        # Polynomial factor with both slopes annihilates both finite primary components to appropriate powers.
        Qmat=mul(A,B)
        check(power(Qmat,d)==scale(I,0))
        c=[Q(1)]
        for x in (lam,)*d+(mu,mu):c=poly_mul(c,[1,-x])
        check(slopes(c)==sorted([e]*d+[e+1]*2))
# Random clustered valuations with cancellation in elementary symmetric coefficients
for es in product((-1,0,1,2),repeat=5):
    c=[Q(1)]
    for i,e in enumerate(es):
        c=poly_mul(c,[1,-((-1)**i)*Q(3)**e])
    check(slopes(c)==sorted(es))
# Spectral radius of finite diagonal models, and nilpotent powers.
for es in product((-2,-1,0,1,2),repeat=3):
    R=diag(tuple(Q(3)**e for e in es))
    r=Q(3)**(-min(es))
    for k in range(1,7):
        P=power(R,k)
        check(max(Q(3)**(-v(x)) for row in P for x in row if x)==r**k)
for n in range(1,7):
    J=tuple(tuple(int(j==i+1) for j in range(n)) for i in range(n))
    check(power(J,n)==scale(eye(n),0))
print(f'{count} exact assertions PASS')
