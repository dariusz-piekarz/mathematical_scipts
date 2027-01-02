"""Finite exact checks supplementary to RC-08."""
from fractions import Fraction as Q
from itertools import product
from math import factorial,isqrt
n=0
def check(c):
    global n
    assert c
    n+=1
# Gamma(m/2) represented by rational multiplier and power of sqrt(pi).
def gammahalf(m):
    assert m>0
    if m%2==0:return Q(factorial(m//2-1)),0
    k=(m-1)//2
    return Q(factorial(2*k),4**k*factorial(k)),1
def mul(x,y):return x[0]*y[0],x[1]+y[1]
def div(x,y):return x[0]/y[0],x[1]-y[1]
for m,k in product(range(1,21),repeat=2):
    # Beta(x,y) recurrence B(x+1,y)=x/(x+y)B(x,y).
    B=div(mul(gammahalf(m),gammahalf(k)),gammahalf(m+k))
    Bnext=div(mul(gammahalf(m+2),gammahalf(k)),gammahalf(m+k+2))
    check(Bnext==(B[0]*Q(m,m+k),B[1]))
    check(div(B,mul(gammahalf(m),gammahalf(k)))==div((Q(1),0),gammahalf(m+k)))
# alpha=1/2 exact Hölder bounds for rational t,h with rational square roots.
for x,y in product(range(1,100),repeat=2):
    if y<x:continue
    h=y*y-x*x
    z=isqrt(h)
    check((y-x)**2<=h)
    if z*z==h:
        check(x-y+z>=0 and x-y+z<=z)
# Exponential similarity on finite causal matrices: exact discrete weight q^j.
for a,b,c in product(range(-3,4),repeat=3):
    K=((0,0,0),(a,0,0),(b,c,0))
    for q in (Q(1,2),Q(1,3),Q(3,4),Q(1)):
        L=tuple(tuple(q**(i-j)*K[i][j] if i>j else 0 for j in range(3)) for i in range(3))
        # bounds from a dominating displacement kernel (discrete Schur).
        S=q*max(abs(a),abs(c))+q*q*abs(b)
        check(max(sum(map(abs,row)) for row in L)<=S)
        check(max(sum(abs(L[i][j]) for i in range(3)) for j in range(3))<=S)
        for u in product((-1,0,1),repeat=3):
            lhs=[sum(L[i][j]*q**j*u[j] for j in range(3)) for i in range(3)]
            rhs=[q**i*sum(K[i][j]*u[j] for j in range(3)) for i in range(3)]
            check(lhs==rhs)
print(f'RC-08: {n} exact checks PASS')
