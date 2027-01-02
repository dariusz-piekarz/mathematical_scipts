"""Finite exact checks supplementary to RC-04."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
    global n
    assert c
    n+=1
I=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))
def sub(A,B,l):return tuple(tuple(A[i][j]-l*B[i][j] for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def add(A,B,l):return sub(A,B,-l)
mat=list(tuple(tuple(t[2*i+j] for j in range(2)) for i in range(2)) for t in product((-1,0,1),repeat=4))
for U,V in product(mat,repeat=2):
    T,M=mm(U,V),mm(V,U)
    check(mm(V,T)==mm(M,V) and mm(T,U)==mm(U,M))
    for l in (-2,-1,0,1,2):
        A,C=sub(I,T,l),sub(I,M,l)
        check(det(A)==det(C))
        # Denominator-free formula, valid also at resonance.
        d=det(C)
        numerator=add(tuple(tuple(d*x for x in row) for row in I),mm(mm(U,adj(C)),V),l)
        di=tuple(tuple(d*x for x in row) for row in I)
        check(mm(A,numerator)==di and mm(numerator,A)==di)
        if d==0:
            # Search finite kernel instances; check bijection.
            for c in product((-1,0,1),repeat=2):
                if mv(C,c)==(0,0):
                    u=tuple(l*x for x in mv(U,c))
                    check(mv(A,u)==(0,0) and mv(V,u)==c)
# Biorthogonal polynomial moments and Jordan example.
def moment(b,k): return sum(Q(c,i+k+1) for i,c in enumerate(b))
check([moment((4,-6),k) for k in (0,1)]==[1,0])
check([moment((-6,12),k) for k in (0,1)]==[0,1])
J=((1,1),(0,1))
for c in range(-20,21):
    u=(c,-1)
    check(mv(sub(I,J,1),u)==(1,0))
for lam in (Q(i,3) for i in range(-12,13) if i not in (-3,3)):
    v=((1+2*lam)/(1-lam*lam),(2+lam)/(1-lam*lam))
    check(mv(((1,-lam),(-lam,1)),v)==(1,2))
print(f'RC-04: {n} exact checks PASS')
