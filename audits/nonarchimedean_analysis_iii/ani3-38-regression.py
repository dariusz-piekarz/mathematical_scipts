"""Finite exact models of polarization, weighted adjoints and projection."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
def abs3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)
def h(x,y,d):return sum(di*xi*yi for di,xi,yi in zip(d,x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(a,x):return tuple(a*b for b in x)
def norm(x,w):return max(abs3(xi)*wi for xi,wi in zip(x,w))
v=(Q(-1),Q(0),Q(1),Q(3),Q(1,3))
for x in product(v,repeat=2):
    check(abs3(h(x,x,(1,1)))==norm(x,(1,1))**2)
    for y in product(v,repeat=2):
        check(h(add(x,y),add(x,y),(1,1))-h(x,x,(1,1))-h(y,y,(1,1))==2*h(x,y,(1,1)))
        if y!=(0,0):
            p=mul(h(x,y,(1,1))/h(y,y,(1,1)),y)
            r=add(x,mul(-1,p))
            check(h(r,y,(1,1))==0)
            check(max(norm(p,(1,1)),norm(r,(1,1)))==norm(x,(1,1)))
d=(Q(9),Q(1,9));w=(Q(1,3),Q(3))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
for a,b,c,e in product(v,repeat=4):
    A=((a,b),(c,e)); B=tuple(tuple(d[j]/d[i]*A[j][i] for j in range(2)) for i in range(2))
    check(max(abs3(A[i][j])*w[i]/w[j] for i,j in product(range(2),repeat=2))==max(abs3(B[i][j])*w[i]/w[j] for i,j in product(range(2),repeat=2)))
    for x,y in (((1,0),(0,1)),((1,1),(3,-1)),((Q(1,3),1),(1,Q(1,3)))):
        check(h(mv(A,x),y,d)==h(x,mv(B,y),d))
# Characteristic-two alternating form; self-adjoint nilpotent model.
for p in (2,3,5,7):
    for x1,x2,y1,y2 in product(range(p),repeat=4):
        Tx=(x2,0);Ty=(y2,0)
        check((Tx[0]*y2+Tx[1]*y1-x1*Ty[1]-x2*Ty[0])%p==0)
        if p==2:check((x1*x2+x2*x1)%p==0)
        check((Tx[1]%p,0)==(0,0))
# Exact hermitian polarization on Gaussian integer pairs.
def ga(a,b):return (Q(a),Q(b))
def gadd(x,y):return (x[0]+y[0],x[1]+y[1])
def gneg(x):return (-x[0],-x[1])
def gsub(x,y):return gadd(x,gneg(y))
def gm(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):return (x[0],-x[1])
def quad(x):return gm(x,conj(x))
i=ga(0,1)
for a,b,c,e in product(range(-2,3),repeat=4):
    x,y=ga(a,b),ga(c,e)
    A=gsub(gsub(quad(gadd(x,y)),quad(x)),quad(y))
    B=gsub(gsub(quad(gadd(x,gm(i,y))),quad(x)),quad(y))
    check(gsub(B,gm(i,A))==gm(gsub(conj(i),i),gm(x,conj(y))))
# Riccati block lifting: exact finite scalar models of the contraction
# (the estimates here do not require a formally real residue field).
for a,h0,c,x,y in product((Q(0),Q(3),Q(-3)),repeat=5):
    A=1+a; H=h0; B=C=c
    def phi(t):return (t*(A-1)-C+t*B*t)/(H-1)
    check(abs3(phi(x))<=Q(1,3))
    check(abs3(phi(x)-phi(y))<=Q(1,3)*abs3(x-y))
    # Residual of the graph invariance equation.
    check(C+H*x-x*(A+B*x)==(H-1)*(x-phi(x)))
    x1=phi(x)
    check(abs3(x1-phi(x1))<=Q(1,3)*abs3(x-phi(x)))
# Orthogonal conjugation over Q, exact spectral rank truncations.
for r in range(-4,5):
    t=Q(r,5); u=(1-t*t)/(1+t*t); v=2*t/(1+t*t)
    U=((u,-v),(v,u))
    check(u*u+v*v==1)
    for l,m in product((-9,-3,-1,0,1,3,9),repeat=2):
        A=tuple(tuple(l*U[i][0]*U[j][0]+m*U[i][1]*U[j][1] for j in range(2)) for i in range(2))
        for k,eig in enumerate((l,m)):
            vec=tuple(U[i][k] for i in range(2))
            check(mv(A,vec)==mul(eig,vec))
        check(A[0][1]==A[1][0])
print(f'{count} exact assertions PASS')
