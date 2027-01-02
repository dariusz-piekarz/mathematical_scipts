"""Finite models for trace, cyclicity and nuclear-factor independence."""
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
def trace(A):return sum(A[i][i] for i in range(len(A)))
def norm(A):return max(a(x) for r in A for x in r)
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)
def transpose(A):return tuple(zip(*A))
def tensor(A,B):return tuple(tuple(x*y for x in r for y in s) for r in A for s in B)
def diag(v):return tuple(tuple(x if i==j else 0 for j in range(len(v))) for i,x in enumerate(v))
def sub(A,B):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(A,B))
mats=[(v[:2],v[2:]) for v in product((Q(0),Q(1),Q(3),Q(1,3)),repeat=4)]
for A in mats:
    check(a(trace(A))<=norm(A))
    check(trace(transpose(A))==trace(A))
    for B in mats[::13]:
        check(trace(mul(A,B))==trace(mul(B,A)))
        check(a(trace(A)-trace(B))<=norm(sub(A,B)))
        check(trace(tensor(A,B))==trace(A)*trace(B))
    # Three rectangular factors E -> B1 -> B2 -> E, E and B2 dimension 1.
    for x,y in product((Q(1),Q(3),Q(0)),repeat=2):
        X=((x,),(y,));Y=(A[0],);Z=((Q(3),),)
        T=mul(Z,mul(Y,X))
        H=mul(X,mul(Z,Y))
        check(trace(T)==trace(H))
        if T==((0,),):
            check(mul(H,H)==((0,0),(0,0)) and trace(H)==0)
for n in range(1,31):
    vals=tuple(Q(3)**i for i in range(n))
    T=diag(vals)
    check(trace(T)==(1-Q(3)**n)/(1-Q(3)))
    check(a(Q(1)/(1-Q(3))-trace(T))==Q(3)**(-n))
    for k in range(n):
        P=diag(tuple(int(i<k) for i in range(n)))
        check(a(trace(T)-trace(mul(P,T)))<=norm(sub(T,mul(P,T))))
# Sum per block exact; 3^k copies of 3^k, real sum of valuations grows.
for k in range(1,7):
    blocks=[Q(3)**i for i in range(1,k+1) for _ in range(3**i)]
    check(sum(blocks)==sum(Q(3)**(2*i) for i in range(1,k+1)))
    check(sum(a(x) for x in blocks)==k)
# Trace bound by every positive power, with exact comparisons.
for A in mats:
    P=A
    for m in range(1,7):
        check(a(trace(A))**m<=norm(P))
        P=mul(P,A)
print(f'{count} exact assertions PASS')
