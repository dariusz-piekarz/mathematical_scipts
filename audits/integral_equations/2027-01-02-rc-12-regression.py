"""Finite exact checks supplementary to RC-12."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
    global n
    assert c
    n+=1
# Scalar Schur complement block factorization and determinant.
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
for a,b,c,d in product(range(-4,5),repeat=4):
    if not a:continue
    s=d-Q(c*b,a)
    F=((a,b),(c,d))
    L=((1,0),(Q(c,a),1))
    D=((a,0),(0,s))
    U=((1,Q(b,a)),(0,1))
    check(mm(mm(L,D),U)==F)
    check(a*s==a*d-b*c)
# Jordan block and pole formula.
I=((1,0),(0,1))
for z in (Q(k,11) for k in range(-40,50) if k!=11):
    A=((1-z,-z),(0,1-z))
    inv=((1/(1-z),z/(1-z)**2),(0,1/(1-z)))
    check(mm(A,inv)==I and mm(inv,A)==I)
    # exact Laurent coefficient z/(1-z)^2 = (z-1)^-2+(z-1)^-1
    check(z/(1-z)**2==1/(z-1)**2+1/(z-1))
print(f'RC-12: {n} exact checks PASS')
