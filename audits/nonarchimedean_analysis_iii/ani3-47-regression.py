"""Finite models: lex rank shift powers, Neumann identities and Fredholm algebra."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
for n in range(1,1001):
    check((0,n)<(1,0));check((n,0)>((n-1),100))
def mv(A,x):return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
for n in range(2,31):
    for c in (Q(1,3),Q(2),Q(-1,2)):
        A=tuple(tuple(Q(i==j)-c*Q(i==j+1) for j in range(n)) for i in range(n))
        x=tuple(c**j for j in range(n))
        check(mv(A,x)==(Q(1),)+(Q(0),)*(n-1))
        for lam in (Q(1),Q(2),Q(-3)):
            B=tuple(tuple(lam*Q(i==j)-Q(i==j+1) for j in range(n)) for i in range(n))
            z=tuple(lam**(-j-1) for j in range(n))
            check(mv(B,z)==(Q(1),)+(Q(0),)*(n-1))
for n in range(2,130):
    check(Q(n)+Q(1,n)==Q(n*n+1,n))
    check((Q(n)+Q(1,n)).denominator==n)
    for c in (Q(0),Q(1,3),Q(-2)):
        check((1-c)*sum(c**i for i in range(n+1))==1-c**(n+1))
def rank(A):
    B=[list(map(Q,row)) for row in A];r=0;m=len(B)
    for j in range(len(B[0])):
        k=next((k for k in range(r,m) if B[k][j]),None)
        if k is None:continue
        B[r],B[k]=B[k],B[r];q=B[r][j];B[r]=[z/q for z in B[r]]
        for k in range(r+1,m):
            z=B[k][j];B[k]=[p-z*q for p,q in zip(B[k],B[r])]
        r+=1
        if r==m:break
    return r
for u,v in product(product(range(-1,2),repeat=3),repeat=2):
    A=tuple(tuple(int(i==j)-u[i]*v[j] for j in range(3)) for i in range(3))
    expected=int(any(u) and any(v) and sum(x*y for x,y in zip(u,v))==1)
    check(3-rank(A)==expected)
print(f'{count} exact assertions PASS')
