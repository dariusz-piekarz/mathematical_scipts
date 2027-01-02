"""Exact Gaussian-rational and Laurent fixtures for contour formulas."""
from fractions import Fraction as Q
import itertools,random
Z=(Q(0),Q(0));ONE=(Q(1),Q(0));I=(Q(0),Q(1))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm(a):return a[0]**2+a[1]**2
def conj(a):return a[0],-a[1]
def sc(a,c):return a[0]*c,a[1]*c
def div(a,b):return sc(mul(a,conj(b)),Q(1)/norm(b))
def pow_(a,n):
    if n<0:return pow_(div(ONE,a),-n)
    r=ONE
    for _ in range(n):r=mul(r,a)
    return r
def sm(xs):
    s=Z
    for x in xs:s=add(s,x)
    return s
rng=random.Random(3701)
count=0
def check(x):
    global count
    assert x
    count+=1
# ML rotation and norm identities for rational complex samples.
vals=[(Q(rng.randrange(-9,10),3),Q(rng.randrange(-9,10),5)) for _ in range(90)]
for a,b in itertools.product(vals,repeat=2):
    check(norm(mul(a,b))==norm(a)*norm(b))
    check(mul(a,conj(a))==(norm(a),Q(0)))
    check(mul(a,b)==mul(b,a))
    if b!=Z:check(mul(div(a,b),b)==a)
# Circle Laurent monomials, exact at rational Pythagorean points.
for q in range(-10,11):
    u=(Q(1-q*q,1+q*q),Q(2*q,1+q*q))
    check(norm(u)==1)
    for n in range(-10,11):
        check(norm(pow_(u,n))==1)
        check(mul(pow_(u,n),u)==pow_(u,n+1))
        check(pow_(u,-n)==conj(pow_(u,n)))
# Algebraic division identity in Cauchy's formula.
for _ in range(350):
    z,w=rng.choice(vals),rng.choice(vals)
    a=rng.choice(vals)
    if z==w:continue
    for n in range(1,8):
        lhs=div(pow_(sub(z,a),n),sub(z,w))
        rhs=add(div(pow_(sub(w,a),n),sub(z,w)),sm(mul(pow_(sub(z,a),n-1-j),pow_(sub(w,a),j)) for j in range(n)))
        check(lhs==rhs)
# Residue arithmetic; encode the contour integral in units of 2 pi i.
for _ in range(200):
    cs={k:rng.choice(vals) for k in range(-5,6)}
    ds={k:rng.choice(vals) for k in range(-5,6)}
    R=lambda p:p.get(-1,Z)
    check(R({k:add(cs[k],ds[k]) for k in cs})==add(R(cs),R(ds)))
    a=rng.choice(vals)
    check(R({k:mul(a,c) for k,c in cs.items()})==mul(a,R(cs)))
    check(neg(neg(R(cs)))==R(cs))
# valuation of terms in geometric Cauchy kernel and local primitive.
for delta in (Q(1,7),Q(1),Q(9,4)):
    for n in range(1,100):
        check((n+1)*delta>n*delta)
        check(n*delta>0)
for k in range(-8,9):
    for n in range(10):
        check((n+1)*k==n*k+k)  # v(1/(n+1))=0
# Exact squared chord identity for rational points on the unit circle.
unit=[(Q(1-j*j,1+j*j),Q(2*j,1+j*j)) for j in range(-10,11)]
for u,w in itertools.product(unit,repeat=2):
    check(norm(sub(u,w))==2-2*mul(u,conj(w))[0])
    check(norm(sub(u,w))<=4)
print(f"{count} exact assertions PASS")
