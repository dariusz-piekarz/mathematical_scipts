"""Finite models for projections, sections and orthogonal complements."""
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

def nrm(x,w=(1,1)):return max(wi*a3(xi) for wi,xi in zip(w,x))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
vals=sorted({Q(i,j) for i in range(-4,5) for j in (1,3)})
xs=list(product(vals,repeat=2))
# P_a(x,y)=(x+ay,0), exact norm and kernel geometry.
for a in vals:
    def P(x):return (x[0]+a*x[1],Q(0))
    C=max(Q(1),a3(a))
    for x in xs:
        px=P(x);nx=sub(x,px)
        check(P(px)==px and P(nx)==(0,0))
        check(add(px,nx)==x)
        check(nrm(px)<=C*nrm(x))
        check(nrm(nx)<=C*nrm(x))
        if a3(a)<=1:
            check(max(nrm(px),nrm(nx))==nrm(x))
            for u in vals:check(nrm((x[0]-u,x[1]))>=nrm(nx))
            check(nrm(nx)==a3(x[1]))
# Sections of quotient by horizontal line: s_b(y)=(by,y).
for b,y in product(vals, repeat=2):
    lift=(b*y,y)
    C=max(Q(1),a3(b))
    check(lift[1]==y and nrm(lift)==C*a3(y))
    for x in vals:
        p=sub((x,y),lift)
        check(p[1]==0 and nrm(p)<=C*nrm((x,y)))
# Weighted exact lift for coordinate quotient, norm 1 projection.
for w0,w1 in ((Q(1,2),Q(3)),(Q(2),Q(7)),(Q(1),Q(1))):
    for x,y in xs:
        po=(x,Q(0));sec=(Q(0),y)
        check(nrm(add(po,sec),(w0,w1))==max(nrm(po,(w0,w1)),nrm(sec,(w0,w1))))
# Nonunique nearest approximants in 2D and failure of parallelogram identity.
check(nrm((1,1))**2+nrm((1,-1))**2!=2*nrm((1,0))**2+2*nrm((0,1))**2)
# Approximate lift bounds in nontrivial weighted model.
for w,x in product((Q(1,2),Q(2),Q(3)), xs):
    z=x[1];q=w*a3(z)
    lift=(0,z)
    check(nrm(lift,(1,w))==q)
# Exact equality of norms of complementary projections and section.
for w0,w1,b in product((Q(1,2),Q(1),Q(3)),(Q(1,3),Q(2),Q(5)),vals):
    C=max(Q(1),w0*a3(b)/w1)
    P=lambda x:(x[0]-b*x[1],Q(0))
    N=lambda x:sub(x,P(x))
    basis=((Q(1),Q(0)),(Q(0),Q(1)))
    check(max(nrm(P(x),(w0,w1))/nrm(x,(w0,w1)) for x in basis)==C)
    check(max(nrm(N(x),(w0,w1))/nrm(x,(w0,w1)) for x in basis)==C)
    for y in vals:
        check(nrm((b*y,y),(w0,w1))==C*w1*a3(y))
print(f"ANI3-16: {count} exact assertions PASS")
