"""Finite exact checks for the distance, quantile interpolation and shape proofs."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations
n=0
def check(b):
    global n
    assert b
    n+=1
def solve(A,b):
    A=[list(row)+[v] for row,v in zip(A,b)]
    for i in range(len(A)):
        k=next(k for k in range(i,len(A)) if A[k][i])
        A[i],A[k]=A[k],A[i]
        p=A[i][i]; A[i]=[a/p for a in A[i]]
        for k in range(len(A)):
            if k!=i:
                p=A[k][i]; A[k]=[x-p*y for x,y in zip(A[k],A[i])]
    return [row[-1] for row in A]
for m in range(1,5):
    for ex in combinations([F(k,2) for k in range(9)],m):
        G=[[1/(a+b+1) for b in ex] for a in ex]
        for q in [F(i,3) for i in range(7)]:
            v=[1/(a+q+1) for a in ex]
            c=solve(G,v)
            d=1/(2*q+1)-sum(a*b for a,b in zip(c,v))
            e=1/(2*q+1)
            for a in ex:e*=((q-a)/(q+a+1))**2
            check(d==e and d>=0)
# Quantile compression: exact ordered rational nodes, adding nonnegative gaps.
def cardinal(nodes,j,x):
    r=F(1)
    for i,xi in enumerate(nodes):
        if i!=j:r*=(x-xi)/(nodes[j]-xi)
    return r
for degree in range(1,8):
    u=[F(j,degree) for j in range(degree+1)]
    for k in range(1,11):
        y=[v+F(k,50)*j*j for j,v in enumerate(u)]
        L=y[-1]+F(1,3)
        for j in range(degree+1):
            check(abs(cardinal(y,j,L))<=abs(cardinal(u,j,L)))
# Exact Chebyshev extremal nodes for n=1,2,3 (n=3 nodes rational).
def T(n,x):
    a,b=1,x
    for _ in range(n):a,b=b,2*x*b-a
    return a
for degree,u in [(1,[F(0),F(1)]),(2,[F(0),F(1,2),F(1)]),(3,[F(0),F(1,4),F(3,4),F(1)])]:
    for k in range(1,25):
        L=1+F(k,10)
        check(sum(abs(cardinal(u,j,L)) for j in range(degree+1))==T(degree,2*L-1))
# Derivative identity tested with exact Bernstein polynomial coefficients.
def bern_poly(m,k):
    return [F(0)]*k+[F(comb(m,k)*comb(m-k,l)*(-1)**l) for l in range(m-k+1)]
def weighted(m,c):
    out=[F(0)]*(m+1)
    for k in range(m+1):
        for j,v in enumerate(bern_poly(m,k)):out[j]+=c[k]*v
    return out
for m in range(1,12):
    for d in range(1,6):
        c=[F(k,m)**d for k in range(m+1)]
        poly=weighted(m,c)
        for r in range(1,m+1):
            c=[b-a for a,b in zip(c,c[1:])]
            der=[poly[j]*F(factorial(j),factorial(j-r)) for j in range(r,m+1)]
            rhs=[F(factorial(m),factorial(m-r))*a for a in weighted(m-r,c)]
            check(der==rhs)
for x in [F(0),F(1,4),F(3,4),F(1)]:
    P=F(3,2)*x*x-F(9,16)*x+F(1,32)
    check(x**3-P==T(3,2*x-1)/32)
    check(abs(x**3-P)==F(1,32))
# Exact certificate and constrained optimum for monotone quadratic approximation.
def L(f):return F(5,9)*f(F(0))+F(4,9)*f(F(1))-f(F(2,3))
check(L(lambda x:1)==0);check(L(lambda x:x*x)==0)
check(L(lambda x:x)==-F(2,9));check(L(lambda x:x**3)==F(4,27))
for a,b,c in [(F(i,6),F(j,8),F(k,6)) for i in range(-4,5) for j in range(5) for k in range(-4,5)]:
    check(L(lambda x:x**3-a-b*x-c*x*x)==F(4,27)+2*b/9)
for i in range(301):
    x=F(i,300); err=x**3-x*x+F(2,27)
    check(abs(err)<=F(2,27))
for x in [F(0),F(2,3),F(1)]:check(abs(x**3-x*x+F(2,27))==F(2,27))
print(f"TA-13: {n} exact assertions PASS")
