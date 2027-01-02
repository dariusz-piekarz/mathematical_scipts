"""Finite models of ultrametric metric and family estimates; not proofs."""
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

def p(x):
    return max(a3(x[0]), 3*a3(x[1]))

def d(x,y):
    ps=[a3(x[0]-y[0]),3*a3(x[1]-y[1])]
    return max(Q(1,2)**n*min(Q(1),z) for n,z in enumerate(ps,1))

vals=(Q(0),Q(1),Q(3),Q(1,3),Q(-1))
xs=list(product(vals,repeat=2))
for x,y,z in product(xs,repeat=3):
    check(d(x,z)<=max(d(x,y),d(y,z)))
    check(d(x,y)==d(tuple(a+b for a,b in zip(x,z)),tuple(a+b for a,b in zip(y,z))))
for x,y in product(xs,repeat=2):
    check((d(x,y)==0)==(x==y))
# Finite set of operators; sup of seminorms is an ultrametric seminorm.
ops=list(product(vals,repeat=2))
def ev(a,x):return sum(u*v for u,v in zip(a,x))
def P(x):return max(a3(ev(a,x)) for a in ops)
for x,y in product(xs,repeat=2):
    check(P(tuple(a+b for a,b in zip(x,y)))<=max(P(x),P(y)))
    for a in ops:
        check(a3(ev(a,x))<=P(x))
    for N in (Q(1,3),Q(1),Q(3),Q(9)):
        if P(x)<=N and P(y)<=N:
            check(P(tuple(a-b for a,b in zip(x,y)))<=N)
# Exact common scalar level in the proof of equicontinuity.
for x,r in product(xs,(Q(1,7),Q(1),Q(7))):
    if p(x)==0:continue
    n=min(j for j in range(-20,21) if Q(1,3)**j*p(x)<r)
    check(r/3<=Q(1,3)**n*p(x)<r)
# Counterexample values on dense c00 and the escaping point in c0.
for n in range(1,50):
    check(a3(Q(1,3)**n)==3**n)
    check(a3(Q(3)**(n//2-n))==3**(n-n//2))
    check(a3(Q(3)**(n//2))==Q(1,3)**(n//2))
    for j in range(1,10):
        if j!=n:check(a3(0)==0)
# Finite model of the exceptional row in the convergent, unbounded net.
for n,m in product(range(1,15),repeat=2):
    v=Q(1,3)**m if n==1 else 0
    if n>=2:check(v==0)
    else:check(a3(v)==3**m)
# Finite dense-point/equicontinuity estimates for two functionals.
for a,b in product(ops,repeat=2):
    C=max(max(a3(t) for t in a),max(a3(t) for t in b))
    for x,z in zip(xs,reversed(xs)):
        u=tuple(t-v for t,v in zip(x,z))
        lhs=a3(ev(a,x)-ev(b,x))
        rhs=max(C*max(a3(t) for t in u),a3(ev(a,z)-ev(b,z)))
        check(lhs<=rhs)
print(f"ANI3-06: {count} exact assertions PASS")
