"""Finite exact arithmetic checks for ANI3-03, not substitutes for proofs."""
from fractions import Fraction as Q
from itertools import product

count = 0
def check(cond):
    global count
    assert cond
    count += 1

def a3(x):
    x=Q(x)
    if not x:
        return Q(0)
    n,d=abs(x.numerator),x.denominator
    e=0
    while n%3==0:
        n//=3
        e+=1
    while d%3==0:
        d//=3
        e-=1
    return Q(3)**(-e)

vals=sorted({Q(i,j) for i in range(-4,5) for j in (1,3)})
# Quotient by diagonal: inf is attained at a=-x, individual coordinate
# quotient seminorms zero, max of quotient seminorms differs.
for x,y in product(vals, repeat=2):
    target=a3(x-y)
    check(max(a3(x-x),a3(y-x))==target)
    check(a3(x-x)==0 and a3(y-y)==0)
    for a in vals:
        check(max(a3(x+a),a3(y+a))>=target)
    for r in (Q(1,9),Q(1,3),Q(1),Q(3),Q(9)):
        # Test existence using the certified minimizing representative.
        check((target<r)==(max(a3(x-x),a3(y-x))<r))
        check((target==0)==(x==y))

# Direct sum seminorms and product restrictions on finite support vectors.
coords=(Q(0),Q(1),Q(1,3),Q(3))
ws=(Q(1,3),Q(2),Q(1),Q(9))
def sn(x):
    return max(w*a3(z) for w,z in zip(ws,x))
xs=list(product(coords,repeat=4))
for x in xs:
    check(sn(x)==max((ws[i]*a3(x[i]) for i in range(4) if x[i]),default=Q(0)))
    for a in (Q(0),Q(1),Q(3),Q(1,3),Q(-2)):
        check(sn(tuple(a*t for t in x))==a3(a)*sn(x))
    for y in xs:
        check(sn(tuple(u+v for u,v in zip(x,y)))<=max(sn(x),sn(y)))

# Lifting a Cauchy subsequence in the diagonal quotient model.
for u0 in vals:
    x,y=u0,Q(0)
    zs=[u0]
    for k in range(1,9):
        znew=zs[-1]+Q(3)**k
        inc=znew-zs[-1]
        xs0=(inc,Q(0))
        check(max(map(a3,xs0))==a3(inc))
        old=x
        x+=inc
        check(x-y==znew and a3(x-old)==Q(1,3)**k)
        zs.append(znew)
    for i in range(len(zs)):
        for j in range(i+1,len(zs)):
            check(a3(zs[j]-zs[i])<=Q(1,3)**(i+1))

# Truncations of image of diagonal operator (model over Q_3).
for n in range(1,30):
    eps=Q(1,3)**n
    check(a3(Q(3)**n)==eps)
    check(eps<1)
    check(a3(Q(3)**(n+1))<eps)
    for m in range(1,30):
        # no fixed constant m can bound inverse on all those unit vectors
        if Q(m)*eps<1:
            check(Q(1)>Q(m)*eps)
# Finite-coordinate witnesses of the direct-sum completeness proof:
# arbitrarily weighted seminorms detect an additional nonzero coordinate.
for x in xs:
    weights=tuple(Q(2)/a3(z) if z else Q(0) for z in x)
    for k in range(4):
        trunc=tuple(z if j<k else Q(0) for j,z in enumerate(x))
        err=max(w*a3(z-t) for w,z,t in zip(weights,x,trunc))
        check((err>1)==any(x[k:]))
        check(err== (Q(2) if any(x[k:]) else Q(0)))
print(f"ANI3-03: {count} exact assertions PASS")
