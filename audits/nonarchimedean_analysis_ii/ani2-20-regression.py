"""Finite models for valued clopen measures with no division by branching."""
from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(2001)
checks=0
def check(c):
    global checks
    assert c
    checks+=1

def vp(x,p):
    if not x:return None
    n=0
    while x%p==0:
        n+=1;x//=p
    return n

def abs_p(x,p):
    if not x:return F(0)
    return F(p)**(vp(x.denominator,p)-vp(x.numerator,p))

for Q,depth in [(2,5),(3,4),(4,3),(5,3),(9,2)]:
    N=Q**depth
    # Positive-characteristic coefficient fields, including characteristics
    # dividing Q, with trivially valued absolute value.
    for ell in (2,3,5,7):
        for _ in range(12):
            levels=[[rng.randrange(ell)]]
            for n in range(depth):
                fine=[]
                for root in levels[-1]:
                    kids=[rng.randrange(ell) for x in range(Q-1)]
                    kids.append((root-sum(kids))%ell)
                    check(sum(kids)%ell==root)
                    fine.extend(kids)
                levels.append(fine)
            check(sum(levels[-1])%ell==levels[0][0])
            for n in range(depth+1):
                width=Q**(depth-n)
                for i,m in enumerate(levels[n]):
                    check(sum(levels[-1][i*width:(i+1)*width])%ell==m)
                A=[i for i in range(len(levels[n])) if rng.randrange(2)]
                coarse=sum(levels[n][i] for i in A)%ell
                direct=sum(sum(levels[-1][i*width:(i+1)*width]) for i in A)%ell
                check(coarse==direct)
                B=[i for i in range(len(levels[n])) if i not in A and rng.randrange(2)]
                check(sum(levels[n][i] for i in A+B)%ell==
                      (coarse+sum(levels[n][i] for i in B))%ell)
            # Section assigning all the mass to one child works even when ell|Q.
            for x in levels[-1]:
                check(sum([x]+[0]*(Q-1))%ell==x)
    # Rational weights with exact nonarchimedean norms on different Q_p.
    for p in (2,3,5):
        for _ in range(6):
            leaves=[F(rng.randrange(-8,9),p**rng.randrange(4)) for i in range(N)]
            M=max(map(lambda x:abs_p(x,p),leaves))
            old=F(0)
            for n in range(depth+1):
                width=Q**(depth-n)
                vals=[sum(leaves[i:i+width],F(0)) for i in range(0,N,width)]
                norm=max(abs_p(x,p) for x in vals)
                check(old<=norm<=M);old=norm
                for _ in range(5):
                    ids=[i for i in range(len(vals)) if rng.randrange(2)]
                    check(abs_p(sum(vals[i] for i in ids),p)<=norm)
                    check(sum(vals[i] for i in ids)==sum(sum(leaves[i*width:(i+1)*width]) for i in ids))
            check(norm==M)

# Uniform masses over fields with different residue characteristics.
for p,d,ell,n in product((2,3,5),(1,2,3),(2,3,5,7),range(8)):
    Q=p**d
    u=F(1,Q**n)
    check(Q*F(1,Q**(n+1))==u)
    check(abs_p(u,ell)==(ell**(d*n) if p==ell else 1))
    if Q%ell==0:check(all((Q*x)%ell!=1 for x in range(ell)))

# Counterexample to sigma extension: m=sum_j(delta_{p^j}-delta_0).
# On Z/p^k Z, only terms j<k remain; each shell j<k has mass 1.
for p,k in [(2,7),(3,5),(5,3)]:
    N=p**k
    masses=[0]*N
    for j in range(1,k):
        masses[p**j]+=1;masses[0]-=1
    check(sum(masses)==0)
    for j in range(1,k):
        shell=[i for i in range(N) if i%p**j==0 and i%p**(j+1)!=0]
        check(sum(masses[i] for i in shell)==1)
    for ell in (2,3,5,7):
        for _ in range(20):
            a=[i for i in range(N) if rng.randrange(2)]
            check(abs_p(F(sum(masses[i] for i in a)),ell)<=1)
# Atomic approximation: exact sup norm of tail and isolation by sufficiently fine cylinders.
for p,k in [(2,7),(3,5),(5,3)]:
    N=p**k
    pts=[0]+[p**j for j in range(1,k)]
    weights=[F(p)**j for j in range(len(pts))]
    for j in range(len(pts)):
        residual=[weights[i] if i>=j else F(0) for i in range(len(pts))]
        mx=max(abs_p(a,p) for a in residual)
        check(mx==F(1,p**j))
        for _ in range(40):
            A=[i for i in range(len(pts)) if rng.randrange(2)]
            check(abs_p(sum(residual[i] for i in A),p)<=mx)
        check(abs_p(residual[j],p)==mx)
print(f"{checks} exact finite-model checks PASS")
