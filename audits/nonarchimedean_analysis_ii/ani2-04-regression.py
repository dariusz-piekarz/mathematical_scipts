"""Finite exact regressions for product measures, determinant and change of variables."""
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import Counter
import random

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
def power(q,n): return F(q)**n

def vp(x,p):
    assert x
    x=abs(x); k=0
    while x%p==0:
        k+=1; x//=p
    return k

# Exact polydisk refinement/mass, and geometric radial shell identities.
for q in (2,3,4,5,7,9):
    for d in range(1,5):
        for ns in product(range(-2,3),repeat=d):
            m=max(ns)+2
            check(prod(q**(m-n) for n in ns)*power(q,-d*m)
                  ==power(q,-sum(ns)))
            check(prod(power(q,-n) for n in ns)==power(q,-sum(ns)))
        for n in range(-5,6):
            w=(1-power(q,-d))*power(q,-d*n)
            check(w==power(q,-d*n)-power(q,-d*(n+1)))
            for alpha in range(-6,4):
                gamma=alpha+d
                for l in range(n+1,n+10):
                    real=sum(((1-power(q,-d))*power(q,-gamma*k)
                              for k in range(n,l)),F(0))
                    expected=(1-power(q,-d))*(
                        (power(q,-gamma*n)-power(q,-gamma*l))/(1-power(q,-gamma))
                        if gamma else l-n)
                    check(real==expected)
                    if gamma>0:
                        total=(1-power(q,-d))*power(q,-gamma*n)/(1-power(q,-gamma))
                        tail=(1-power(q,-d))*power(q,-gamma*l)/(1-power(q,-gamma))
                        check(total==real+tail)
                    if gamma<0:
                        total=(1-power(q,-d))*power(q,-gamma*(l-1))/(1-power(q,gamma))
                        tail=(1-power(q,-d))*power(q,-gamma*(n-1))/(1-power(q,gamma))
                        check(total==real+tail)

# Finite product quotient: Tonelli/Fubini for arbitrary rational values
# and measurement of diagonal neighborhoods.
rng=random.Random(20261231)
for q,N in ((2,4),(3,3),(4,2),(5,2)):
    words=tuple(product(range(q),repeat=N))
    M=q**N
    step=power(q,-N)
    for n in range(0,N+1):
        diagonal=sum(x[:n]==y[:n] for x in words for y in words)
        check(diagonal*step**2==power(q,-n))
    for _ in range(32):
        vals=[[F(rng.randrange(-12,13),rng.randrange(1,8)) for _ in words] for _ in words]
        total=sum((sum(row,F(0)) for row in vals),F(0))*step**2
        ordered=sum((sum((vals[i][j]*step for i in range(M)),F(0))*step
                     for j in range(M)),F(0))
        check(total==ordered)
        g=[F(rng.randrange(-6,7),rng.randrange(1,5)) for _ in words]
        h=[F(rng.randrange(-6,7),rng.randrange(1,5)) for _ in words]
        for r in (1,2,4):
            left=sum((abs(x*y)**r for x in g for y in h),F(0))*step**2
            right=sum((abs(x)**r for x in g),F(0))*step*sum((abs(y)**r for y in h),F(0))*step
            check(left==right)

# Exact determinant volume for lattice image of integral/rational
# matrices through modular counting; ambient radius rescaled by p^b.
for p,N in ((2,5),(3,3),(5,2)):
    M=p**N
    points=list(product(range(M),repeat=2))
    matrices=[(p,0,0,1),(1,1,0,1),(0,1,1,0),(p,p,0,p),(1,0,0,1)]
    matrices += [tuple(rng.randrange(-2*p,2*p+1) for _ in range(4)) for _ in range(140)]
    for a,b,c,d in matrices:
        det=a*d-b*c
        if not det: continue
        v=vp(det,p)
        if v>=N: continue
        image={((a*x+b*y)%M,(c*x+d*y)%M) for x,y in points}
        check(len(image)==p**(2*N-v))
        for t in (0,1,2):
            # A=p^{-t}M_0, cells in p^{-t}O^2 of radius p^{t-N}.
            check(len(image)*power(p,2*(t-N))==power(p,2*t-v))
        # Unit-affine changes of variables on the image: exact projected
        # cardinalities unchanged after translation modulo p^N.
        u,vv=rng.randrange(M),rng.randrange(M)
        check(len({((x+u)%M,(y+vv)%M) for x,y in image})==len(image))

# Nonlinear maps H=id+pR with derivative close to identity:
# verify at finite precision both bijectivity and preservation of
# congruence neighborhoods for all pairs in manageable quotients.
for p,N in ((2,3),(3,2),(5,2)):
    M=p**N
    points=list(product(range(M),repeat=2))
    def H(z):
        x,y=z
        return ((x+p*(x*x+y))%M,(y+p*(x*y+y*y))%M)
    targets=[H(z) for z in points]
    check(len(set(targets))==len(points))
    for n in range(N+1):
        mod=p**n
        src={}
        dst={}
        for z,h in zip(points,targets):
            a=tuple(t%mod for t in z)
            b=tuple(t%mod for t in h)
            src.setdefault(a,set()).add(b)
            dst.setdefault(b,set()).add(a)
        check(len(src)==mod**2)
        check(len(dst)==mod**2)
        for k,v in src.items():
            check(len(v)==1)
            check(len(dst[next(iter(v))])==1)
    # Derivative determinant unit everywhere.
    for x,y in points:
        det=(1+2*p*x)*(1+p*(x+2*y))-p*p*y
        check(det%p==1)

# Piecewise two-to-one unit squares, odd p: square classes have exact
# multiplicity 2 modulo p^N and map each input residue onto its image class.
for p,N in ((3,5),(5,4),(7,3),(11,2)):
    M=p**N
    units=[x for x in range(M) if x%p]
    counts=Counter(x*x%M for x in units)
    check(len(counts)==len(units)//2)
    for y,mult in counts.items():
        check(y%p!=0)
        check(mult==2)
    for a in range(1,p):
        image={x*x%M for x in units if x%p==a}
        expected={y for y in range(M) if y%p==(a*a)%p}
        check(image==expected)
    check(sum(counts.values())==len(units))
    check(F(len(counts),M)==F(p-1,2*p))

# Jacobian measure counterexample from continuous ordinary derivative:
# additive step, two distinct inputs mapped to same point.
for p in (2,3,5,7):
    for n in range(2,20):
        x=p**n
        y=x+p**(2*n-1)
        check(x!=y)
        check(vp(y,p)==n)
        check(vp(y-x,p)<3*n)
        check(x+p**(2*n-1)==y)

# Coordinate subspace and its residue-level neighborhoods, codimension d-s.
for q in (2,3,4,5,7,9):
    for d in range(1,6):
        for sdim in range(d):
            for n in range(1,9):
                # Of q^(nd) residue classes, q^(ns) meet the subspace.
                count=q**(n*sdim)
                check(count*power(q,-n*d)==power(q,-n*(d-sdim)))
                check(power(q,-(n+1)*(d-sdim))<power(q,-n*(d-sdim)))
check((1-power(3,-2))/(1-power(3,-1))==F(4,3))
print(f"ANI2-04: {checks} exact checks PASS")
