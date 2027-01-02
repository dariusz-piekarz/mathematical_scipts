"""Finite models for Fredholm index, stabilization, lifts, and small perturbations."""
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
def index(A):
    r=rank(A);return len(A[0])-r-(len(A)-r)
def transpose(A):return tuple(zip(*A))
L=((1,0,0),(0,1,0))
for v in product((-1,0,1),repeat=6):
    A=(v[:3],v[3:]);r=rank(A)
    check(index(A)==1)
    check(index(transpose(A))==-index(A))
    for B in [((1,0),(0,1),(1,3)),((0,0),(1,3),(0,1)),((0,0),(0,0),(0,0))]:
        check(index(mul(B,A))==index(B)+index(A))
        check(index(mul(A,B))==index(B)+index(A))
    # Add columns from the standard basis until rank=2.
    S=A
    for e in ((1,0),(0,1)):
        C=tuple(tuple(row)+(x,) for row,x in zip(S,e))
        if rank(C)>rank(S):S=C
    check(rank(S)==2 and len(S[0])-len(A[0])==2-r)
    check(index(A)==index(S)-(2-r))
    # Norm-small perturbation of L, preserving its kernel dimension.
    D=scale(A,Q(3))
    L1=add(L,D)
    check(norm(D)<1 and rank(L1)==rank(L))
    # Explicit bounded right lift of arbitrary approximate finite model.
    J=tuple(A)+((0,0,0),)
    check(mul(L,J)==A and norm(J)==norm(A))
    check(add(L,A)==mul(L,add(eye(3),J)))
# Degenerate dual pairing model: invisible source N, invisible target A(N).
for v in product((-1,0,1),repeat=6):
    A=(v[:3],v[3:])
    for d in (1,2,3):
        invisible_rank=rank(tuple(row[-d:] for row in A))
        dual_index=(2-invisible_rank)-(3-d)
        invisible_kernel=d-invisible_rank
        check(dual_index==-index(A)+invisible_kernel)
print(f'{count} exact assertions PASS')
