"""Finite exact regressions for ANI2-07, not a proof of infinite limits."""
from fractions import Fraction as F
from random import Random

checks=0
def check(value):
    global checks
    assert value
    checks+=1

def tree(vals,q,depth):
    result=[]
    for n in range(depth+1):
        w=q**(depth-n)
        result.append([sum(vals[i:i+w],F(0))/w for i in range(0,len(vals),w)])
    return result

def maximal(averages,q,depth,levels):
    return [max(averages[n][i//(q**(depth-n))] for n in levels)
            for i in range(q**depth)]

def cover(averages,q,depth,levels,t):
    # Choose only maximal qualifying atoms, even if intermediate levels omitted.
    chosen=[]
    for n in levels:
        for i,v in enumerate(averages[n]):
            if v<=t: continue
            if any(k<n and i//q**(n-k)==j for k,j in chosen): continue
            chosen.append((n,i))
    return chosen

rng=Random(707)
for q,depth in [(2,5),(3,4),(4,3),(5,3),(8,2),(9,2)]:
    size=q**depth
    for _ in range(14):
        vals=[abs(F(rng.randrange(-12,13),rng.randrange(1,6))) for i in range(size)]
        av=tree(vals,q,depth)
        for levels in [list(range(depth+1)),list(range(0,depth+1,2)),[depth]]:
            m=maximal(av,q,depth,levels)
            check(all(0<=x<=max(vals) for x in m))
            if depth in levels:
                check(all(x>=y for x,y in zip(m,vals)))
            for r in (2,3,4):
                check(sum(x**r for x in m)<=F(r,r-1)**r*sum(y**r for y in vals))
                check(sum(x**r for x in m)<=F(r,r-1)*sum(y*x**(r-1) for x,y in zip(m,vals)))
            # Levels in finite model: check all discontinuities and midpoint samples.
            unique=sorted(set(x for x in m if x>0))
            thresholds=unique+[x/2 for x in unique[:1]]+[(x+y)/2 for x,y in zip(unique,unique[1:])]
            for t in thresholds:
                chosen=cover(av,q,depth,levels,t)
                union=set()
                for n,i in chosen:
                    w=q**(depth-n)
                    atom=set(range(i*w,(i+1)*w))
                    check(not union.intersection(atom))
                    union.update(atom)
                    check(av[n][i]>t)
                    if n-1 in levels:
                        check(av[n-1][i//q]<=t)
                        check(av[n][i]<=q*t)
                exact={i for i in range(size) if m[i]>t}
                check(union==exact)
                check(t*len(union)<=sum((vals[i] for i in union),F(0)))
                check(t*len(union)<=sum(vals,F(0)))
                for r in (2,3,4):
                    check(t**r*len(union)<=sum(v**r for v in vals))
            # For a nonnegative finite atomic measure masses vals/size,
            # averages of the density and ratios of masses agree exactly.
            for n in levels:
                w=q**(depth-n)
                for i,x in enumerate(av[n]):
                    mass=sum(vals[i*w:(i+1)*w],F(0))/size
                    check(mass/F(w,size)==x)

# Exact infinite-model shell formulas, checked by finite partial sum + tail.
for Q in [2,3,4,5,7,8,9,16,25,27,64]:
    for m in range(-4,5):
        dmass=F(Q)**(-m)
        for k in range(1,25):
            v=F(Q)**(-k)
            shell=(1-F(1,Q))*F(Q)**(k-m)
            check(v*shell==(1-F(1,Q))*dmass)
        for r in (2,3,4,5):
            ratio=F(Q)**(-(r-1))
            for N in [1,2,5,10,20]:
                partial=sum((F(Q)**(-k*r)*(1-F(1,Q))*F(Q)**(k-m)
                             for k in range(1,N+1)),F(0))
                tail=dmass*(1-F(1,Q))*ratio**(N+1)/(1-ratio)
                check(dmass+partial+tail==dmass*(1+(1-F(1,Q))/(Q**(r-1)-1)))
                check(dmass+partial<dmass*(1+(1-F(1,Q))/(Q**(r-1)-1)))
        for ell in [2,3,4,10,100]:
            t=1-F(1,ell)
            if t>=F(1,Q):
                check(t*dmass/dmass==t)
        for k in range(-5,6):
            for ell in [2,3,5,100]:
                t=F(Q)**k*(1-F(1,ell))
                if F(Q)**(k-1)<=t<F(Q)**k:
                    check(t*F(Q)**(-k)==1-F(1,ell))
# Sharp strong-type construction: exact rational parameters and
# geometric tails on the block tree.
for Q in (2,3,4,5,7,9):
    for k in range(1,9):
        eps=F(1,Q**k); a=1-eps
        for r in range(2,7):
            c=1+eps/r
            check(1<c and a*c**r<1)
            C=(1-a)/(1-a*c)
            check(C==F(r)/(r-1+eps))
            check(C<F(r,r-1))
            for j in range(6):
                mass=eps*a**j
                tail=eps*(a*c**r)**j/(1-a*c**r)
                check(tail-mass*c**(j*r)==eps*(a*c**r)**(j+1)/(1-a*c**r))
                check(sum((eps*a**ell*c**(j+ell) for ell in range(8)),F(0)) + eps*c**j*(a*c)**8/(1-a*c)==C*c**j)
print(f"{checks} exact finite-model checks PASS")
