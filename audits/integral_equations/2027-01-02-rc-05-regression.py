"""Finite exact checks supplementary to RC-05."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import factorial
ncheck=0
def check(c):
    global ncheck
    assert c
    ncheck+=1
# Exact scalar iterated polynomial kernels and their recursion.
for c in range(-4,5):
    for n in range(1,10):
        for a,b in product((Q(i,4) for i in range(-4,5)),repeat=2):
            if a>b: continue
            d=b-a
            check(Q(c)*Q(c**n,factorial(n-1))*d**n/n==Q(c**(n+1),factorial(n))*d**n)
            check(abs(Q(c**n,factorial(n-1))*d**(n-1))<=Q(abs(c)**n,factorial(n-1))*d**(n-1))
# Strict weighted simplex volume: finite positive atomic measures.
for w in product(range(1,4),repeat=6):
    m=sum(w)
    for r in range(1,7):
        total=sum(__import__('math').prod(w[i] for i in comb) for comb in combinations(range(6),r))
        check(factorial(r)*total<=m**r)
# Strict and inclusive triangular matrices, inverse by nilpotent series.
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def plus(A,B):
    return tuple(tuple(A[i][j]+B[i][j] for j in range(3)) for i in range(3))
def scale(A,l):
    return tuple(tuple(l*A[i][j] for j in range(3)) for i in range(3))
I=tuple(tuple(Q(i==j) for j in range(3)) for i in range(3))
Z=scale(I,0)
for a,b,c in product(range(-2,3),repeat=3):
    K=((0,0,0),(a,0,0),(b,c,0))
    check(mm(mm(K,K),K)==Z)
    for l in (Q(-2),Q(1,2),Q(0),Q(3)):
        for diag in product((Q(1),Q(2),Q(-1)),repeat=3):
            D=tuple(tuple(diag[i] if i==j else 0 for j in range(3)) for i in range(3))
            Di=tuple(tuple(1/diag[i] if i==j else 0 for j in range(3)) for i in range(3))
            A=plus(D,scale(K,-l))
            L=scale(mm(Di,K),l)
            inv=mm(plus(plus(I,L),mm(L,L)),Di)
            check(mm(A,inv)==I and mm(inv,A)==I)
print(f'RC-05: {ncheck} exact checks PASS')
