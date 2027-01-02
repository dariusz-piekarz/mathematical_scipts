"""Finite models for ultrametric projective/injective norms and tensor duality."""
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
def outer(x,y):return tuple(tuple(a*b for b in y) for a in x)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def add(A,B):return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))
def norm(x,w):return max(wi*a3(xi) for wi,xi in zip(w,x))
def pn(U,w,z):return max(w[i]*z[j]*a3(U[i][j]) for i,j in product(range(len(w)),range(len(z))))
def val(U,f,g):return sum(f[i]*U[i][j]*g[j] for i,j in product(range(len(f)),range(len(g))))
e=((Q(1),Q(0)),(Q(0),Q(1)))
for w,z in [((Q(1),Q(2)),(Q(3),Q(1,2))),((Q(1),)*2,(Q(1),)*2)]:
    dw=tuple(1/t for t in w);dz=tuple(1/t for t in z)
    for x,y in product(xs,repeat=2):
        U=outer(x,y)
        check(pn(U,w,z)==norm(x,w)*norm(y,z))
        for a,b in ((e[0],e[1]),(e[1],e[0]),((1,1),(1,-1))):
            V=outer(a,b)
            check(pn(add(U,V),w,z)<=max(pn(U,w,z),pn(V,w,z)))
    for coeff in product((Q(-1),Q(0),Q(1,3),Q(3)),repeat=4):
        U=(coeff[:2],coeff[2:])
        P=pn(U,w,z)
        check(max(a3(val(U,f,g))/(norm(f,dw)*norm(g,dz)) for f,g in product(e,repeat=2))==P)
        for f,g in product(xs[::5],repeat=2):
            check(a3(val(U,f,g))<=P*norm(f,dw)*norm(g,dz))
        # Quotient by first coordinate on E: delete first row; exact distance in weighted max norm.
        Qnorm=max(w[1]*z[j]*a3(U[1][j]) for j in range(2))
        for h in xs:
            W=add(U,(h,(0,0)))
            check(pn(W,w,z)>=Qnorm)
        check(pn(((0,0),U[1]),w,z)==Qnorm)
# Associative weighted norm of simple 3-tensor.
for x,y,z in product(xs[::4],repeat=3):
    w=(Q(1),Q(3));r=(Q(1,2),Q(7));s=(Q(1),Q(2))
    t=max(w[i]*r[j]*s[k]*a3(x[i]*y[j]*z[k]) for i,j,k in product(range(2),repeat=3))
    check(t==norm(x,w)*norm(y,r)*norm(z,s))
# Bounded bilinear form with a finite coefficient matrix and its operator form.
for coeff in product((Q(0),Q(1),Q(1,3)),repeat=4):
    M=(coeff[:2],coeff[2:])
    C=max(map(a3,coeff))
    for x,y in product(xs,repeat=2):
        Ay=tuple(sum(M[i][j]*x[i] for i in range(2)) for j in range(2))
        b=sum(M[i][j]*x[i]*y[j] for i,j in product(range(2),repeat=2))
        check(b==dot(Ay,y) and a3(b)<=C*max(map(a3,x))*max(map(a3,y)))
# Degenerate tensor pairing of two coordinate quotient models.
for a,b,c,d in product(v,repeat=4):
    U=((a,b),(c,d))
    for f,g in product(v,repeat=2):
        check(val(U,(0,f),(0,g))==f*d*g)
    check((a3(val(U,(0,1),(0,1)))==0)==(d==0))
print(f"ANI3-25: {count} exact assertions PASS")
