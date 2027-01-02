"""Finite models for quotient duals, annihilators and transpose norms."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(cond):
    global count
    assert cond
    count+=1

def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)

vals=(Q(0),Q(1),Q(-1),Q(3),Q(1,3))
# E=K², M=diagonal. Quotient norm |x-y|, pullback functional g(z)=a z.
for a,x,y,m in product(vals, repeat=4):
    q=a3(x-y)
    check(a3(a*(x-y))==a3(a)*q)
    check(a3(a*(x-y))<=a3(a)*max(a3(x+m),a3(y+m)))
    check(a3(a*((x+m)-(y+m)))==a3(a*(x-y)))
for a,b in product(vals,repeat=2):
    check((a+b==0)==all(a*t+b*t==0 for t in vals))
# Weighted sup dual is max_i |a_i|/w_i by test of e_i.
w=(Q(1,2),Q(3));v=(Q(2),Q(1,3))
def norm(x,w):return max(wi*a3(xi) for wi,xi in zip(w,x))
def dn(a,w):return max(a3(ai)/wi for ai,wi in zip(a,w))
def ev(a,x):return sum(ai*xi for ai,xi in zip(a,x))
def mv(A,x):return tuple(ev(row,x) for row in A)
def transpose(A):return tuple(zip(*A))
def mn(A,w,v):return max(v[i]*a3(A[i][j])/w[j] for i in range(len(v)) for j in range(len(w)))
xs=list(product(vals, repeat=2))
for a,x in product(xs,repeat=2):
    check(a3(ev(a,x))<=dn(a,w)*norm(x,w))
    check(a3(ev(a,x))<=dn(a,v)*norm(x,v))
# Transpose between dual weighted max norms. Natural pairing identity.
for entries in product(vals,repeat=4):
    A=(entries[:2],entries[2:]);At=transpose(A)
    check(mn(A,w,v)==mn(At,tuple(1/t for t in v),tuple(1/t for t in w)))
    for a,x in product((vals[:2],),repeat=2):
        check(ev(a,mv(A,x))==ev(mv(At,a),x))
    for f in xs:
        check(dn(mv(At,f),w)<=mn(A,w,v)*dn(f,v))
# Norm of evaluation (ratio, not a unit sphere): choose a coordinate attaining norm.
for x in xs:
    Nx=norm(x,w)
    if Nx:
        check(max(a3(ev(e,x))/dn(e,w) for e in ((1,0),(0,1)))==Nx)
# Rank-one T(x,y)=(x-y,0), image of transpose is diagonal annihilator.
A=((Q(1),Q(-1)),(Q(0),Q(0)))
for t,x,y in product(vals,repeat=3):
    f=(t,-t);g=(t,Q(0))
    check(mv(transpose(A),g)==f)
    check(ev(f,(x,x))==0)
    check(ev(f,(x,y))==ev(g,mv(A,(x,y))))
    check(a3(ev(f,(x,y)))<=dn(g,v)*norm(mv(A,(x,y)),v))
print(f"ANI3-11: {count} exact assertions PASS")
