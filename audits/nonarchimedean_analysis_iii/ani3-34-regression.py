"""Finite models: resolvent identity, commuting radii and operator power norms."""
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
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inverse(A):return scale(((A[1][1],-A[0][1]),(-A[1][0],A[0][0])),Q(1)/det(A))
def power(A,n):
    B=eye(len(A))
    for _ in range(n):B=mul(B,A)
    return B
I=eye(2);vals=(Q(0),Q(1),Q(-1),Q(3),Q(1,3))
for v in product(vals,repeat=4):
    A=(v[:2],v[2:]);R={}
    for l in vals+(Q(1,27),):
        X=sub(scale(I,l),A)
        if det(X):
            R[l]=inverse(X)
            check(mul(R[l],X)==I and mul(X,R[l])==I)
            if a(l)>norm(A):check(norm(R[l])==1/a(l))
    for l,m in product(R,repeat=2):
        check(sub(R[l],R[m])==scale(mul(R[l],R[m]),m-l))
        check(mul(R[l],R[m])==mul(R[m],R[l]))
for x,y,b in product(vals,repeat=3):
    A=((x,b),(0,y));B=add(A,I)
    r=max(a(x),a(y));M=max(norm(A),r)
    for n in range(1,8):
        check(norm(power(A,n))>=r**n)
        check(norm(power(A,n))<=max(r**n,M*r**(n-1)))
    check(max(a(x+1),a(y+1))<=max(r,1))
    check(max(a(x*(x+1)),a(y*(y+1)))<=r*max(a(x+1),a(y+1)))
# Shift weight products: exact norms of finite sections until all vanish.
for d in range(2,12):
    A=tuple(tuple(Q(3)**(j+1) if i==j+1 else 0 for j in range(d)) for i in range(d))
    for n in range(1,d):check(norm(power(A,n))==Q(3)**(-n*(n+1)//2))
    check(norm(power(A,d))==0)
# Commuting nilpotent perturbation preserves every scalar resolvent point.
for x,y,t in product(vals,repeat=3):
    A=((x,y),(0,x));B=((0,t),(0,0))
    check(mul(A,B)==mul(B,A) and mul(B,B)==((0,0),(0,0)))
    for l in vals:
        check(det(sub(scale(I,l),A))==det(sub(scale(I,l),add(A,B))))
print(f'{count} exact assertions PASS')
