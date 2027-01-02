"""Finite models: matrix norms, Neumann, Jacobson radical over F3, module action."""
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
def vec(A,x):return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inverse(A):
    d=det(A)
    return scale(((A[1][1],-A[0][1]),(-A[1][0],A[0][0])),Q(1)/d)
I=((1,0),(0,1));O=((0,0),(0,0))
for v in product((Q(0),Q(1),Q(3),Q(1,3)),repeat=4):
    A=(v[:2],v[2:])
    for w in product((Q(0),Q(1),Q(3)),repeat=4):
        B=(w[:2],w[2:])
        check(norm(mul(A,B))<=norm(A)*norm(B))
        check((det(sub(I,mul(A,B)))!=0)==(det(sub(I,mul(B,A)))!=0))
        for x in ((1,0),(0,1),(Q(3),Q(1,3))):
            check(vec(mul(A,B),x)==vec(A,vec(B,x)))
            check(max(map(a,vec(A,x)))<=norm(A)*max(map(a,x)))
    b=scale(A,9 if norm(A)>1 else 3)
    check(norm(b)<1)
    J=inverse(sub(I,b));check(norm(J)==1)
    S=I;P=I
    for k in range(1,5):
        P=mul(P,b);S=add(S,P)
        check(norm(sub(J,S))<=norm(b)**(k+1))
        check(mul(sub(I,b),S)==sub(I,mul(P,b)))
# Radical criterion for all upper triangular matrices over F3.
upper=[((x,y),(0,z)) for x,y,z in product(range(3),repeat=3)]
for A in upper:
    criterion=all(det(sub(I,mul(B,A)))%3!=0 for B in upper)
    check(criterion==(A[0][0]==0 and A[1][1]==0))
A=((0,1),(0,0));B=((0,0),(1,0))
check(mul(A,A)==O and det(sub(I,mul(B,A)))==0)
# Unitization of scalar algebra, exact associativity and submultiplicativity.
vals=list(product((Q(-1),Q(0),Q(1),Q(3),Q(1,3)),repeat=2))
def star(x,y):return (x[0]*y[0],x[0]*y[1]+x[1]*y[0]+x[1]*y[1])
def nrm(x):return max(map(a,x))
for x,y in product(vals,repeat=2):
    check(nrm(star(x,y))<=nrm(x)*nrm(y))
    for z in vals[::5]:check(star(star(x,y),z)==star(x,star(y,z)))
# Inverse norm locally constant under strictly small perturbations.
for v in product((Q(0),Q(1),Q(3),Q(1,3)),repeat=4):
    A=(v[:2],v[2:])
    if det(A)==0:continue
    ai=inverse(A)
    h=Q(3)
    while norm(ai)*a(h)>=1:h*=3
    H=scale(I,h)
    check(norm(inverse(add(A,H)))==norm(ai))
# Invertibility of upper triangular matrices is reflected by diagonal quotient.
for A in upper:
    check((det(A)%3!=0)==all(A[i][i]%3!=0 for i in range(2)))
print(f'{count} exact assertions PASS')
