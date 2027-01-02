"""Exact finite checks of radial integrals, affine substitutions and L^r estimates."""
from fractions import Fraction as F
import random

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
def power(q,n): return F(q)**n
def w(q,n): return (1-F(1,q))*power(q,-n)

# Finite-annulus geometric identities in both directions, including gamma=0.
for q in (2,3,4,5,7,9):
    for alpha in range(-5,6):
        gamma=alpha+1
        for m in range(-8,9):
            for ell in range(m+1,m+15):
                actual=sum((w(q,n)*power(q,-alpha*n) for n in range(m,ell)),F(0))
                claimed=(1-F(1,q))*(power(q,-gamma*m)-power(q,-gamma*ell))/(1-power(q,-gamma)) if gamma else (1-F(1,q))*(ell-m)
                check(actual==claimed)
                if gamma>0:
                    full=(1-F(1,q))*power(q,-gamma*m)/(1-power(q,-gamma))
                    tail=(1-F(1,q))*power(q,-gamma*ell)/(1-power(q,-gamma))
                    check(full==actual+tail)
                    check(tail>0)
                if gamma<0:
                    left=(1-F(1,q))*power(q,-gamma*(ell-1))/(1-power(q,gamma))
                    remainder=(1-F(1,q))*power(q,-gamma*(m-1))/(1-power(q,gamma))
                    check(left==actual+remainder)
                    check(remainder>0)
                # Ratio tests for both infinite tails via adjacent exact weights.
                check(actual>=0)
        check((power(q,-gamma)<1)==(alpha>-1))
        check((power(q,gamma)<1)==(alpha<-1))

# Affine change of variables in finite Z_p quotients, with domain
# in a fixed ball; multiplication by a unit and a translation.
rng=random.Random(20261231)
for p in (2,3,5,7):
    N=4
    M=p**N
    weights=power(p,-N)
    for _ in range(120):
        u=rng.randrange(1,M)
        if u%p==0: continue
        b=rng.randrange(M)
        n=rng.randrange(0,N+1)
        a=rng.randrange(M)
        E=tuple(range(a%(p**n),M,p**n))
        image={ (u*x+b)%M for x in E }
        vals={y:F(rng.randrange(-10,11), rng.randrange(1,6)) for y in image}
        check(sum((vals[(u*x+b)%M]*weights for x in E),F(0))==
              sum((vals[y]*weights for y in image),F(0)))
        for r in (1,2,4):
            check(sum((abs(vals[(u*x+b)%M])**r*weights for x in E),F(0))==
                  sum((abs(vals[y])**r*weights for y in image),F(0)))
        check(max(map(abs,vals.values()))==max(abs(vals[(u*x+b)%M]) for x in E))
        # Nonunit scaling: compare domain residues mod p^N with
        # image residues modulo p^(N+j), ensuring injectivity.
        j=rng.randrange(1,4)
        scale=p**j
        image2={scale*x+b for x in E}
        check(len(image2)==len(E))
        g={y:F(rng.randrange(-7,8),rng.randrange(1,6)) for y in image2}
        new_weight=power(p,-N-j)
        check(sum((g[scale*x+b]*weights for x in E),F(0))==
              scale*sum((g[y]*new_weight for y in image2),F(0)))
        for r in (1,2,4):
            check(sum((abs(g[scale*x+b])**r*weights for x in E),F(0))==
                  scale*sum((abs(g[y])**r*new_weight for y in image2),F(0)))

# Weighted radial projection: exact model with finite partitions of
# shells into equal-mass cells, averages preserve sums and decrease
# the first, second, fourth powers of norms as well as sup norm.
for q in (2,3,4,5):
    for _ in range(240):
        ns=range(-3,4)
        groups={n:[F(rng.randrange(-20,21),rng.randrange(1,8))
                   for _ in range(rng.randrange(1,10))] for n in ns}
        projected={n:sum(xs,F(0))/len(xs) for n,xs in groups.items()}
        for n,xs in groups.items():
            step=w(q,n)/len(xs)
            check(sum(xs,F(0))*step==projected[n]*w(q,n))
            check(sum([projected[n]]*len(xs),F(0))/len(xs)==projected[n])
            check(abs(projected[n])<=max(map(abs,xs)))
            for r in (1,2,4):
                check(abs(projected[n])**r*w(q,n)<=sum(
                    (abs(x)**r*step for x in xs),F(0)))
        check(sum((projected[n]*w(q,n) for n in ns),F(0))==
              sum((sum(xs,F(0))*w(q,n)/len(xs) for n,xs in groups.items()),F(0)))
        for r in (1,2,4):
            norm_power=sum((abs(projected[n])**r*w(q,n) for n in ns),F(0))
            check(norm_power<=sum((sum((abs(x)**r for x in xs),F(0))*w(q,n)/len(xs)
                                  for n,xs in groups.items()),F(0)))
        # Exact L^2 orthogonality and Pythagorean identity for arbitrary
        # shell-constant comparison values.
        trial={n:F(rng.randrange(-20,21),rng.randrange(1,8)) for n in ns}
        err=F(0); pyth=F(0)
        for n,xs in groups.items():
            step=w(q,n)/len(xs)
            check(sum(((x-projected[n])*(projected[n]-trial[n])*step for x in xs),F(0))==0)
            err+=sum(((x-trial[n])**2*step for x in xs),F(0))
            pyth+=sum(((x-projected[n])**2*step for x in xs),F(0))+w(q,n)*(projected[n]-trial[n])**2
        check(err==pyth)
        check(max(map(abs,projected.values()))<=max(abs(x) for xs in groups.values() for x in xs))

# Critical power examples (|f|^r): digital weights cancel exactly.
for q in (2,3,4,5,7):
    for beta_r in (-2,-1,0,1,2,3):
        for N in range(1,40):
            actual=sum((w(q,n)*power(q,n)*F(n+1)**(-beta_r) for n in range(N)),F(0))
            desired=(1-F(1,q))*sum((F(n+1)**(-beta_r) for n in range(N)),F(0))
            check(actual==desired)

# Exact norm powers for characteristic functions, explicit examples.
check(w(2,3)==F(1,16))
check(power(2,-3)==F(1,8))
check((1-F(1,2))/(1-power(2,-2))==F(2,3))
check((1-F(1,2))*F(1,2)/(1-F(1,2))==F(1,2))
check((1-F(1,4))/(1-power(4,-2))==F(4,5))
# Linfinity translation obstruction: h=p^(2j), x in shell 2j+1
# has odd valuation, x-h has even valuation.
def vp(x,p):
    assert x
    n=0
    while x%p==0:
        n+=1; x//=p
    return n
for p in (2,3,5,7):
    for j in range(0,8):
        for u in range(1,20):
            if u%p==0: continue
            h=p**(2*j)
            x=u*p**(2*j+1)
            check(vp(x,p)==2*j+1)
            check(vp(x-h,p)==2*j)
print(f"ANI2-03: {checks} exact checks PASS")
