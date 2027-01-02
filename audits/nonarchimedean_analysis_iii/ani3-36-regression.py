"""Finite models: polynomial and Laurent evaluation, rational calculus, idempotent correction."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
def a(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)
def norm(A):return max(a(x) for r in A for x in r)
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)
def sub(A,B):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(A,B))
def add(A,B):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(A,B))
def scale(A,t):return tuple(tuple(x*t for x in r) for r in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inverse(A):return scale(((A[1][1],-A[0][1]),(-A[1][0],A[0][0])),Q(1)/det(A))
I=((1,0),(0,1));O=((0,0),(0,0))
def evaluate(P,A):
    X=O
    for c in reversed(P):X=add(mul(A,X),scale(I,c))
    return X
def poly_mul(P,Q_):
    R=[0]*(len(P)+len(Q_)-1)
    for i,x in enumerate(P):
        for j,y in enumerate(Q_):R[i+j]+=x*y
    return R
vals=(Q(0),Q(1),Q(-1),Q(3),Q(1,3))
polys=list(product((Q(0),Q(1),Q(3)),repeat=3))
for v in product(vals,repeat=4):
    A=(v[:2],v[2:])
    R=max(norm(A),Q(1))
    for P in polys[::4]:
        PA=evaluate(P,A)
        check(norm(PA)<=max(a(c)*R**n for n,c in enumerate(P)))
        for Q_ in polys[::8]:
            QA=evaluate(Q_,A)
            check(evaluate(poly_mul(P,Q_),A)==mul(PA,QA))
            if det(QA) and det(A):
                H=mul(PA,inverse(QA))
                check(mul(H,QA)==PA)
                check(mul(inverse(QA),PA)==H)
    if det(A):
        B=inverse(A)
        check(mul(A,B)==I and mul(B,A)==I)
        # Laurent polynomial 1+3X+X^{-1}, and its square.
        W=add(add(I,scale(A,3)),B)
        expected=add(add(scale(I,7),scale(A,6)),add(scale(mul(A,A),9),add(scale(B,2),mul(B,B))))
        check(mul(W,W)==expected)
# Correct idempotent from p-adically small defect: exact local model.
for p,q,r,s in product((-1,0,1),repeat=4):
    M=((p,q),(r,s))
    b=add(((1,0),(0,0)),scale(M,3))
    d=norm(sub(mul(b,b),b))
    check(norm(b)<=1 and d<1)
    for k in range(2):
        N=sub(scale(mul(b,b),3),scale(mul(mul(b,b),b),2))
        d1=norm(sub(mul(N,N),N))
        check(norm(sub(N,b))<=d and d1<=d*d)
        b=N;d=d1
# Identity b^n=P_n(q)+b Q_n(q), with q=b^2-b.
for v in product(vals,repeat=4):
    b=(v[:2],v[2:]);q=sub(mul(b,b),b)
    P=(1,);Q_=(0,)
    actual=I
    for n in range(1,6):
        XQ=(0,)+Q_
        size=max(len(P),len(Q_))
        P,Q_=XQ,tuple((P[i] if i<len(P) else 0)+(Q_[i] if i<len(Q_) else 0) for i in range(size))
        actual=mul(actual,b)
        check(actual==add(evaluate(P,q),mul(b,evaluate(Q_,q))))
print(f'{count} exact assertions PASS')
