"""Finite exact checks supplementary to RC-09."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
n=0
def check(c):
    global n
    assert c
    n+=1
# Exact scalar bounded-memory reduction: B(r,s)=r^i s^j, u(s)=s^k.
for i,j,k in product(range(7),repeat=3):
    for t in (Q(x,4) for x in range(9)):
        # integral_0^t dr r^i integral_0^r ds s^(j+k)
        nested=t**(i+j+k+2)/Q((j+k+1)*(i+j+k+2))
        reversed_=(t**(i+1)*t**(j+k+1)/Q(j+k+1)-t**(j+k+i+2)/Q(j+k+i+2))/Q(i+1)
        check(nested==reversed_)
# Laplace rational transform and state-space elimination for exponential memory.
for d,beta,c,z in product(range(1,7),range(1,7),range(1,7),(Q(i,3) for i in range(20,41))):
    S=1/(z+d); B=Q(c)/(z+beta)
    R=1/(z+d-B)
    check(R==S+S*B*R)
    check(R== (z+beta)/((z+d)*(z+beta)-c))
# Polynomial coefficients of cosh, u''=u and u'(0)=0.
for k in range(1,30):
    ck=Q(1,factorial(2*k))
    check((2*k)*(2*k-1)*ck==Q(1,factorial(2*k-2)))
# Noncommutative operator ordering and resolvent identity (2x2 matrices).
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def add(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def scale(A,l):return tuple(tuple(l*A[i][j] for j in range(2)) for i in range(2))
def inv(A):
    d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return scale(((A[1][1],-A[0][1]),(-A[1][0],A[0][0])),Q(1)/d)
I=((1,0),(0,1))
mat=[tuple(tuple(t[2*i+j] for j in range(2)) for i in range(2)) for t in product((-1,0,1),repeat=4)]
for A,B in product(mat,repeat=2):
    zI_A=add(scale(I,5),scale(A,-1))
    S=inv(zI_A)
    R=inv(add(zI_A,scale(B,-1)))
    check(R==add(S,mm(mm(S,B),R)))
    check(R==mm(inv(add(I,scale(mm(S,B),-1))),S))
print(f'RC-09: {n} exact checks PASS')
