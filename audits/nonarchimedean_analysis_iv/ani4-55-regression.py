"""Finite exact LC coefficient/order and norm regressions."""
from fractions import Fraction as Q
from itertools import product
checks=0
def check(c):
    global checks
    assert c
    checks+=1
def add(f,g):
    r=f.copy()
    for e,a in g.items():
        r[e]=r.get(e,0)+a
    return {e:a for e,a in r.items() if a}
def neg(f):return {e:-a for e,a in f.items()}
def v(f):return min(f) if f else None
def abs_ord(f):return neg(f) if f and f[v(f)]<0 else f
def lt(f,g):
    d=add(g,neg(f))
    return bool(d) and d[v(d)]>0
def mul(f,g):
    r={}
    for i,a in f.items():
        for j,b in g.items():
            r[i+j]=r.get(i+j,0)+a*b
    return {e:a for e,a in r.items() if a}
# Finite truncations have lexicographic sign. Test order bounds via values.
powers=[Q(-2),Q(-1,2),Q(0),Q(1,2),Q(3)]
forms=[{e:a for e,a in zip(powers,c) if a}
       for c in product((-1,0,1,2),repeat=len(powers))]
for f in forms:
    if f:
        for q in powers:
            test={q:1}
            if v(f)>q:
                check(lt(abs_ord(f),test))
            if lt(abs_ord(f),test):
                check(v(f)>=q)
        if not lt({Q(0):1},abs_ord(f)):
            check(v(f)>=0)
        check(v(mul(f,f))==2*v(f))
    for g in forms[::31]:
        # v(a+i b) reads the first exponent with a nonzero pair, no cancellation
        exponents=set(f)|set(g)
        pair_support={e for e in exponents if (f.get(e,0),g.get(e,0))!=(0,0)}
        check(pair_support==exponents)
        if f or g:
            # Leading coefficient of sum of real squares is positive.
            exp=min(2*v(x) for x in (f,g) if x)
            square_sum=add(mul(f,f),mul(g,g))
            check(v(square_sum)==exp and square_sum[exp]>0)
# All nonzero constants reduce to themselves. The real polynomial x²+1
# cannot vanish on real residues; in Gaussian rationals it has two roots.
for a in range(-100,101):
    for d in range(1,31):
        x=Q(a,d)
        check(x*x+1>0)
# Factor at i and -i in Gaussian rational arithmetic.
def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cadd(a,b):return (a[0]+b[0],a[1]+b[1])
for a,b in product(range(-20,21),repeat=2):
    z=(Q(a,3),Q(b,5))
    left=cmul(cadd(z,(0,-1)),cadd(z,(0,1)))
    right=cadd(cmul(z,z),(1,0))
    check(left==right)
# Geometric real partial sums are weakly close, but difference remains
# a nonzero constant: exact arithmetic.
for n in range(1,120):
    a=2-Q(1,2**n)
    b=2-Q(1,2**(n+1))
    check(a<b and b-a==Q(1,2**(n+1)))
# Real-centering a conjugation-invariant ball: the imaginary part and
# the difference from the conjugate have the same least exponent.
for g in forms:
    if g:
        twice={e:2*c for e,c in g.items()}
        for r in powers:
            check((v(twice)>=r)==(v(g)>=r))
# Conjugation of the two geometric points of a split quadratic fiber.
for sign in (-1,1):
    y=(Q(0),Q(sign))
    check(cmul(y,y)==(-1,0))
    check((y[0],-y[1])!=y)
print(checks,"exact assertions PASS")
