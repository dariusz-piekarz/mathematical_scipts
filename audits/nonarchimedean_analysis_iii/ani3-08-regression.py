"""Finite models of nested balls, weighted products and approximation estimates."""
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

# In Z/(3^4), additive congruence balls model discrete 3-adic balls.
m=81
balls=[]
for k in range(5):
    period=3**k
    for center in range(period):
        balls.append((k,center,{x for x in range(m) if (x-center)%period==0}))
for k,a,A in balls:
    for l,b,B in balls:
        if A&B:
            check(A<=B if k>=l else B<=A)
            if k==l:check(A==B)
# Coordinate ball intersection is equivalent to weighted maximum inequality.
w=(Q(1,2),Q(5,3))
vals=(Q(0),Q(1),Q(1,3),Q(3),Q(-1))
xs=list(product(vals,repeat=2))
for x,y in product(xs,repeat=2):
    dist=max(wi*a3(u-v) for wi,u,v in zip(w,x,y))
    for r in (Q(1,3),Q(1),Q(2),Q(7)):
        check((dist<=r)==all(a3(u-v)<=r/wi for wi,u,v in zip(w,x,y)))
# Closest-point set for a weighted direct sum.
for x,y,u in product(vals,repeat=3):
    r=Q(5,3)*a3(y)
    d=max(w[0]*a3(x-u),r)
    check(d>=r)
    check((d==r)==(w[0]*a3(x-u)<=r))
# Finite model for asymptotic norm: once outside one ball, later centers
# in it give exactly the same distance. This does not produce an empty
# nest or prove non-spherical completeness of C_p.
for j in range(1,5):
    for center in range(3**j):
        radius=Q(1,3)**j
        for b in range(27):
            dd=a3(b-center)
            if dd>radius:
                for shift in range(-2,3):
                    a=center+shift*3**j
                    check(a3(b-a)==dd)
                    for y in (Q(1),Q(3),Q(1,3)):
                        check(a3(y*b-y*a)==a3(y)*dd)
# Tail distances in the real-weighted nonproximinal example of c0.
for n in range(1,100):
    tail=1+Q(1,n+1)
    check(tail>1 and tail<1+Q(1,n))
    for j in range(n+1,n+12):
        check(1<1+Q(1,j)<=tail)
# Best approximation onto arbitrary one-dimensional subspace of
# a weighted orthogonal two-dimensional model.
def norm(x):return max(wi*a3(t) for wi,t in zip(w,x))
for x,y in product(xs,repeat=2):
    if not norm(x):continue
    j=max(range(2),key=lambda j:w[j]*a3(x[j]))
    c=y[j]/x[j]
    err=tuple(t-c*u for t,u in zip(y,x))
    for t in vals:
        check(norm(err)<=norm(tuple(v-t*u for v,u in zip(err,x))))
print(f"ANI3-08: {count} exact assertions PASS")
