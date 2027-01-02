"""Finite models: equicontinuity, scalar separation, disks and bilinear bounds."""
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
def norm(x):return max(map(a3,x),default=Q(0))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
v=[Q(-3),Q(-1),Q(0),Q(1,3),Q(1),Q(3)]
xs=list(product(v,repeat=2))
# Exact supremum for a finite collection of coordinate forms.
for b,c in product(xs,repeat=2):
    C=max(norm(b),norm(c))
    for x in xs:
        P=max(a3(dot(b,x)),a3(dot(c,x)))
        check(P<=C*norm(x))
    check(max(max(a3(dot(b,e)),a3(dot(c,e))) for e in ((1,0),(0,1)))==C)
# Unit-ball polar separates each point in the finite scalar model.
for x in product(v,repeat=3):
    if norm(x)>1:
        i=max(range(3),key=lambda j:a3(x[j]))
        l=tuple(int(j==i) for j in range(3))
        check(norm(l)==1 and a3(dot(l,x))==norm(x))
# Weighted disk gauges and continuity bounds.
for w in product((Q(1,3),Q(1),Q(3)),repeat=2):
    p=lambda x:max(wi*a3(xi) for wi,xi in zip(w,x))
    for x,y in product(xs,repeat=2):
        check(p(tuple(a+b for a,b in zip(x,y)))<=max(p(x),p(y)))
        check(norm(x)<=max(1/t for t in w)*p(x))
        for a in v:check(p(tuple(a*b for b in x))==a3(a)*p(x))
# Bounded sets and scalar expansion of disks with discrete values.
for a in (Q(1,9),Q(1,3),Q(1),Q(3),Q(9)):
    for x in xs:
        check((norm(x)<=a3(a))==(norm(tuple(z/a for z in x))<=1))
# Operator norm growth on the c00 finite truncations.
for n in range(1,31):
    e=tuple(int(i==n-1) for i in range(n))
    check(norm(e)==1 and a3(Q(3)**(-n)*e[-1])==Q(3)**n)
    for k in range(n):
        check(a3(Q(3)**(-k-1)*e[k])<=Q(3)**n)
# Bilinear matrix form estimates.
for m in product((Q(0),Q(1),Q(1,3)),repeat=4):
    C=norm(m)
    for x,y in product(xs,repeat=2):
        z=sum(m[2*i+j]*x[i]*y[j] for i,j in product(range(2),repeat=2))
        check(a3(z)<=C*norm(x)*norm(y))
# Two coordinate linear forms in 3D have a common kernel vector;
# in rank-two cases use the cross product and scale it.
for a,b in product(product(v[1:4],repeat=3),repeat=2):
    c=(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    if not norm(c):continue
    check(dot(a,c)==dot(b,c)==0)
    check(norm(tuple(Q(1,3)**5*t for t in c))==Q(3)**5*norm(c))
# Norming weighted coordinate forms, not necessarily norming with constant one.
for w in product((Q(1,3),Q(1)),repeat=3):
    for x in product(v,repeat=3):
        q=max(wi*a3(xi) for wi,xi in zip(w,x))
        check(min(w)*norm(x)<=q<=norm(x))
print(f"ANI3-21: {count} exact assertions PASS")
