"""Finite exact models for nuclear factorization, traces of dual maps and tensor norms."""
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
def tr(A):return tuple(zip(*A))
def tensor(A,B):return tuple(tuple(x*y for x in r for y in s) for r in A for s in B)
def diag(v):return tuple(tuple(x if i==j else 0 for j in range(len(v))) for i,x in enumerate(v))
mats=[(v[:2],v[2:]) for v in product((Q(0),Q(1),Q(3),Q(1,3)),repeat=4)]
for A in mats:
    check(tr(tr(A))==A)
    for B in mats[::13]:
        check(norm(mul(A,B))<=norm(A)*norm(B))
        check(tr(mul(A,B))==mul(tr(B),tr(A)))
        check(norm(tensor(A,B))==norm(A)*norm(B))
    for k in range(1,6):
        S=diag((Q(3)**k,Q(3)**(k+1)))
        AS=mul(A,S)
        check(norm(AS)<=norm(A)*Q(3)**(-k))
        P=diag((1,0))
        check(norm(sub(AS,mul(AS,P)))<=norm(A)*Q(3)**(-k-1))
        # Decomposition into normalized rank-one factors.
        C=tuple(tuple(sum(A[i][l]*S[l][l]*(j==l) for l in range(2)) for j in range(2)) for i in range(2))
        check(C==AS)
for n in range(2,31):
    S=diag(tuple(Q(3)**i for i in range(n)))
    for k in range(1,n):
        P=diag(tuple(int(i<k) for i in range(n)))
        check(norm(sub(S,mul(P,S)))==Q(3)**(-k))
# Direct compactoid tensor error bound for individually approximated factors.
for A,B in product(mats[::5],repeat=2):
    P=diag((1,0))
    A0=mul(P,A); B0=mul(P,B)
    error=norm(sub(tensor(A,B),tensor(A0,B0)))
    check(error<=max(norm(sub(A,A0))*norm(B),norm(A0)*norm(sub(B,B0))))
print(f'{count} exact assertions PASS')
