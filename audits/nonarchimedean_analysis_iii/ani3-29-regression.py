"""Finite models: principal minors, coefficient bounds, cyclicity and Newton identities."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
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
def tr(A):return sum(A[i][i] for i in range(len(A)))
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def det(A):
    if not A:return 1
    total=0
    for p in permutations(range(len(A))):
        x=sign(p)
        for i,j in enumerate(p):x*=A[i][j]
        total+=x
    return total
def coeff(A):
    n=len(A)
    return [(-1)**m*sum(det(tuple(tuple(A[i][j] for j in I) for i in I)) for I in combinations(range(n),m)) for m in range(n+1)]
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def scale(A,t):return tuple(tuple(x*t for x in r) for r in A)
mats=[(v[:2],v[2:]) for v in product((Q(0),Q(1),Q(3),Q(1,3)),repeat=4)]
for A in mats:
    c=coeff(A);M=norm(A)
    check(c[1]==-tr(A))
    for k in (1,2):check(a(c[k])<=M**k)
    check(2*c[2]==-c[1]*tr(A)-tr(mul(A,A)))
    for B in mats[::23]:
        cb=coeff(B);d=norm(sub(A,B));L=max(M,norm(B))
        for k in (1,2):check(a(c[k]-cb[k])<=d*L**(k-1))
        check(sum(coeff(add(add(A,B),scale(mul(A,B),-1))))==sum(c)*sum(cb))
        check(coeff(mul(A,B))==coeff(mul(B,A)))
    for k in (1,2,3,4):
        S=((A[0][0],A[0][1]),(0,0))
        R=add(S,scale(A,Q(3)**k))
        delta=Q(3)**(-k)*norm(A)
        if delta:
            L=max(norm(S),delta)
            check(a(coeff(R)[2])<=L*delta)
# 3x3 rank-one perturbations and row-product estimates
for k in range(1,6):
    for u in product((0,1,3),repeat=3):
        v=(Q(1),Q(1,3),Q(3))
        S=tuple(tuple(x*y for y in v) for x in u)
        D=scale(eye(3),Q(3)**k);R=add(S,D)
        d=norm(D);M=max(norm(S),d);c=coeff(R)
        for j in (2,3):check(a(c[j])<=M*d**(j-1))
        rr=sorted([max(a(x) for x in row) for row in R],reverse=True)
        for j in (1,2,3):
            prod=Q(1)
            for x in rr[:j]:prod*=x
            check(a(c[j])<=prod)
# Rectangular cyclicity; extra dimension only creates trailing zero coefficient.
for A in mats:
    X=((Q(1),Q(3)),(Q(0),Q(1)),(Q(3),Q(1)))
    Y=(A[0]+(Q(1),),A[1]+(Q(3),))
    check(coeff(mul(X,Y))==coeff(mul(Y,X))+[0])
# Infinite geometric coefficient recurrence verified with exact truncation error.
b=Q(3)
c=[Q(1)]
for m in range(1,15):c.append(-b**(m-1)*c[-1]/(1-b**m))
for n in range(1,31):
    q=[Q(1)]
    for j in range(n):
        q=[(q[m] if m<len(q) else 0)-(b**j*q[m-1] if m else 0) for m in range(len(q)+1)]
    for m in range(1,min(n,14)+1):
        check(a(c[m])==Q(3)**(-m*(m-1)//2))
        check(a(c[m]-q[m])<=Q(3)**(-n))
# Coefficient estimate via norm of powers, without dividing by m.
for A in mats:
    P=A
    c=coeff(A)
    for k in range(1,6):
        for m in (1,2):check(a(c[m])**k<=norm(P)**m)
        P=mul(P,A)
# Positive-characteristic obstruction: I on F_p^p has zero traces of
# all powers but determinant (1-z)^p = 1-z^p, independently of zero.
from math import comb
for p in (2,3,5,7,11,13,17,19):
    coeff_id=[((-1)**m * comb(p,m)) % p for m in range(p+1)]
    check(coeff_id == [1]+[0]*(p-1)+[(-1)%p])
    check(coeff_id != [1]+[0]*p)
    for k in range(1,2*p+1):
        check(sum(1 for _ in range(p)) % p == 0)
print(f'{count} exact assertions PASS')
