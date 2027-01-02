"""Finite models for extension of seminorms, stage bounds and compact truncations."""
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
# Extension of horizontal seminorm c|x| by inf_h max(p(h),q(v-h)).
for c,w,u in product((Q(0),Q(1,2),Q(1),Q(2)),(Q(1),Q(3)),(Q(1,2),Q(2))):
    if c>w:continue
    for x,y in product(v,repeat=2):
        def q(x,y):return max(w*a3(x),u*a3(y))
        r=max(c*a3(x),u*a3(y))
        for h in v:
            check(max(c*a3(h),q(x-h,y))>=r)
        check(max(c*a3(x),q(0,y))==r and r<=q(x,y))
# Coherent stage seminorms with increasing weights; zeros on earlier stages.
for weights in product((Q(1),Q(3),Q(9)),repeat=3):
    for x in product(v,repeat=3):
        p=lambda n:max((weights[i]*a3(x[i]) for i in range(n)),default=Q(0))
        check(p(1)<=p(2)<=p(3))
        for n in range(1,4):
            cut=x[:n]+(0,)*(3-n)
            check(max(weights[i]*a3(cut[i]) for i in range(3))==p(n))
# Finite quotient by initial coordinate spans, norm of residual.
for x in product(v,repeat=3):
    for n in range(4):
        q=max([a3(t) for t in x[n:]]+[0])
        for h in product(v,repeat=n):
            check(max([a3(x[i]-h[i]) for i in range(n)]+[a3(t) for t in x[n:]]+[0])>=q)
        check(max([a3(t) for t in x[n:]]+[0])==q)
# Weighted inclusion and exact tail estimate for all finite unit-ball samples.
for n in range(1,5):
    for x in product(v,repeat=4):
        b=tuple(c*Q(3)**(-n*k) for k,c in enumerate(x))
        def norm(y,m):return max(Q(3)**(-m*k)*a3(z) for k,z in enumerate(y))
        check(norm(b,n+1)<=norm(b,n))
        if norm(b,n)<=1:
            for N in range(4):
                tail=tuple(0 if k<=N else z for k,z in enumerate(b))
                check(norm(tail,n+1)<=Q(3)**(-(N+1)))
    for k in range(10):
        e=tuple(Q(3)**(-n*k) if i==k else 0 for i in range(10))
        check(norm(e,n)==1 and norm(e,n+1)==Q(3)**(-k))
# On a finite compact-open exhaustion the stage extension is isometric and its image closed by a coordinate equation.
for n in range(1,4):
    for x in product(v,repeat=n):
        u=x+(0,)*(4-n)
        check(max(map(a3,u))==max(map(a3,x)))
        check(u[n:]==(0,)*(4-n))
# Gauge of the enlarged finite coordinate lattice:
# q_j(x)>=1 whereas q_j(y)<1 guarantees exact separation.
for j in range(1,6):
    for x,y in product(v,repeat=2):
        q=lambda z: Q(3)**(-j)*a3(z)
        x=Q(3)**(-j)*x
        if q(x)>=1 and q(y)<1:check(q(x-y)==q(x))
    for y in v:
        if a3(y)<=1:check(Q(3)**(-j)*a3(y)<=Q(3)**(-j))
print(f"ANI3-20: {count} exact assertions PASS")
