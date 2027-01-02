"""Finite models for weighted matrices, operator composition and left/right truncation."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(c):
    global count
    assert c
    count+=1
def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)
v=[Q(-3),Q(-1),Q(0),Q(1,3),Q(1),Q(3)]
xs=list(product(v,repeat=2))
def norm(x,w):return max(wi*a3(xi) for wi,xi in zip(w,x))
def opnorm(A,w,z):return max(z[j]*a3(A[j][i])/w[i] for j,i in product(range(len(z)),range(len(w))))
def apply(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def transpose(A):return tuple(zip(*A))
def sub(A,B):return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(A,B))
def mul(A,B):return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)
e=((1,0),(0,1))
w=(Q(2),Q(1,3));z=(Q(3),Q(1,2))
for coeff in product((Q(-1),Q(0),Q(1,3),Q(3)),repeat=4):
    A=(coeff[:2],coeff[2:])
    C=opnorm(A,w,z)
    check(C==max(norm(apply(A,x),z)/norm(x,w) for x in e))
    check(C==opnorm(transpose(A),tuple(1/t for t in z),tuple(1/t for t in w)))
    for x in xs:check(norm(apply(A,x),z)<=C*norm(x,w))
    for D in ((),(0,),(1,),(0,1)):
        PA=tuple(row if j in D else (0,0) for j,row in enumerate(A))
        AQ=tuple(tuple(a if i in D else 0 for i,a in enumerate(row)) for row in A)
        check(opnorm(sub(A,PA),w,z)==max([z[j]*a3(A[j][i])/w[i] for j in range(2) if j not in D for i in range(2)]+[0]))
        check(opnorm(sub(A,AQ),w,z)==max([z[j]*a3(A[j][i])/w[i] for i in range(2) if i not in D for j in range(2)]+[0]))
    for B in [((1,1),(0,1)),((0,3),(1,0)),((Q(1,3),0),(0,0))]:
        M=mul(B,A)
        check(opnorm(M,w,w)<=opnorm(B,z,w)*C)
        for x in xs[::6]:check(apply(M,x)==apply(B,apply(A,x)))
# A rank-one matrix with all nonzero columns: left truncations exact, right errors persist.
for n in range(2,31):
    u=(Q(1),)*n
    A=(u,)+((Q(0),)*n,)*(n-1)
    w=(Q(1),)*n
    for m in range(1,n):
        PA=tuple(row if j<m else (0,)*n for j,row in enumerate(A))
        AQ=tuple(tuple(t if i<m else 0 for i,t in enumerate(row)) for row in A)
        check(opnorm(sub(A,PA),w,w)==0 and opnorm(sub(A,AQ),w,w)==1)
# Matrix whose row norms really decay; exact largest omitted row.
for n in range(2,31):
    A=tuple(tuple(Q(3)**j if i==j else 0 for i in range(n)) for j in range(n))
    w=(Q(1),)*n
    for m in range(n):
        PA=tuple(row if j<m else (0,)*n for j,row in enumerate(A))
        check(opnorm(sub(A,PA),w,w)==Q(3)**(-m))
# Tensor representation in a weighted coordinate range via rows.
w=(Q(2),Q(1,3));z=(Q(3),Q(1,2))
for coeff in product(v,repeat=4):
    A=(coeff[:2],coeff[2:])
    f_norms=tuple(max(a3(row[i])/w[i] for i in range(2)) for row in A)
    check(max(z[j]*f_norms[j] for j in range(2))==opnorm(A,w,z))
print(f"ANI3-26: {count} exact assertions PASS")
