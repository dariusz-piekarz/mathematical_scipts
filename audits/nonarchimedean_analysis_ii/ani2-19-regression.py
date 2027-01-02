"""Riesz coefficients and exact finite heat mixtures, plus bounded numerical heat checks."""
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, ceil, log
from random import Random

checks=0
def check(c):
    global checks
    assert c
    checks+=1

# Strip s0 where it may be irrational; independently sum positive
# collapsed geometric series and check Fourier pair normalization.
for q,d,c,m in product((2,3,4,5,9),range(2,7),range(-3,4),range(-4,5)):
    for a in range(1,d):
        qa=F(q)**a; Q=F(q)**d; k=c+m
        ratio=qa/Q
        coeff=(1-1/qa)*ratio**k/(1-ratio)
        finite=sum((1-1/qa)*ratio**j for j in range(k,k+10))
        tail=(1-1/qa)*ratio**(k+10)/(1-ratio)
        check(finite+tail==coeff)
        # potential multiplier = ||xi||^-a is itself a telescoping series.
        h=-m
        partial=sum((1-1/qa)*qa**j for j in range(h-12,h+1))
        check(partial+qa**(h-13)==qa**h)
        # chi_D0 potential formula divided by s0^2.
        B_over_s0=ratio**c*(1-1/qa)/(1-ratio)
        direct=B_over_s0*(1-1/Q)*(sum(qa**(-j) for j in range(12))
                                  +qa**(-12)/(1-1/qa))
        expected=B_over_s0*(1-1/Q)/(1-1/qa)
        check(direct==expected)

# Independently model normalised ball kernels as uniform masses on
# Z/p^k with p-adic partitions. Arbitrary rational increasing profiles
# on annihilator balls give positive exact weights; convolution and
# product of profiles respect the finite semigroup identity.
rng=Random(1901)
for p,k in [(2,4),(3,3),(5,2)]:
    N=p**k
    subgroups=[[x for x in range(N) if x%p**n==0] for n in range(k+1)]
    laws=[[F(int(x%p**n==0),len(subgroups[n])) for x in range(N)] for n in range(k+1)]
    def mixture(ws):
        return [sum((w*law[x] for w,law in zip(ws,laws)),F(0)) for x in range(N)]
    def conv(x,y):
        return [sum(x[z]*y[(i-z)%N] for z in range(N)) for i in range(N)]
    for _ in range(15):
        aa=[rng.randrange(1,20) for n in laws];bb=[rng.randrange(1,20) for n in laws]
        a=[F(x,sum(aa)) for x in aa];b=[F(x,sum(bb)) for x in bb]
        fa=mixture(a);fb=mixture(b)
        check(sum(fa)==sum(fb)==1)
        # A_i A_j=A_min, so coefficients of the convolved laws.
        ws=[sum((x*y for i,x in enumerate(a) for j,y in enumerate(b)
                 if min(i,j)==r),F(0)) for r in range(k+1)]
        check(conv(fa,fb)==mixture(ws))
        for r in range(k+1):
            # Fourier multipliers at dual frequency of valuation k-r:
            # Law supported on p^n is trivial on that frequency iff n>=r.
            check(sum(ws[r:])==sum(a[r:])*sum(b[r:]))
            check(sum(fa[x] for x in subgroups[r])>=sum(a[r:]))

# Exact integral tails including the critical exponent.
for q,d,alpha,r in product((2,3,5),(2,3,5),(1,2,3),(1,2,3,4)):
    if alpha>=d: continue
    e=r*(d-alpha)-d
    for M in range(1,11):
        a=F(q)**(-e)
        tail=sum(a**j for j in range(1,M+1))
        check(tail==(M if a==1 else a*(1-a**M)/(1-a)))
        check((a<1)==(e>0))
for d,alpha,gamma in product(range(2,7),range(1,5),range(1,5)):
    if alpha>=d or gamma>=d: continue
    e=d-alpha-gamma
    for j in range(1,6):
        check(F(2)**(e*j)*F(2)**(-e*j)==1)
        check(max(F(2)**(e*j),F(2)**(-e*j))>=1)

# Supplemental floating-point checks of stable heat weights and explicit
# analytic bounds. Counts separate from exact assertions.
numeric=0
def ncheck(c):
    global numeric
    assert c
    numeric+=1

for q,d,beta,c,t,m in product((2,3),(1,3),(0.5,1.0,2.0),(-2,0,2),
                            (0.01,0.2,1.0,9.0,100.0),range(-3,4)):
    J=c+m; j0=ceil(log(t,q)/beta)
    s0=q**(c*d/2)
    def w(j):
        v=t*q**(-beta*j)
        return exp(-v)*(-expm1(-(q**beta-1)*v))
    # Tail after cutoff j0+180 is uniformly negligible at these inputs.
    top=max(J,j0)+180
    value=s0*sum(q**(-d*j)*w(j) for j in range(J,top+1))
    v=t*q**(-beta*J)
    if v<=1:
        scale=s0*(q**beta-1)*t*q**(-(d+beta)*J)/(1-q**(-d-beta))
        ncheck(exp(-q**beta)*scale<=value*(1+1e-12))
        ncheck(value<=scale*(1+1e-12))
    else:
        low=s0*q**(-d)*t**(-d/beta)*(q**beta-1)*exp(-q**beta)*q**(-beta)
        ncheck(low<=value*(1+1e-12))
    # Explicit two-sided comparison constants independently of t and x.
    z1=s0*(1-q**(-d))*sum(q**(-d*j)*exp(-q**(-beta*j))
                            for j in range(-180,181))
    A=s0*(q**beta-1)*exp(-q**beta)*min(1/(1-q**(-d-beta)),q**(-d-beta))
    B=2**(d+beta)*max(s0*(q**beta-1)/(1-q**(-d-beta)),q**d*z1)
    model=t/(t**(1/beta)+q**J)**(d+beta)
    ncheck(A*model<=value*(1+1e-12))
    ncheck(value<=B*model*(1+1e-12))
    # exact dilation change shifts the series index alongside t.
    for l in (-1,1):
        scaled_t=t*q**(beta*l)
        scaled_J=J-l # pi^l x -> valuation increases by l
        scaled=s0*sum(q**(-d*j)*w(j) for j in range(scaled_J,top+1))
        def ww(j):
            z=scaled_t*q**(-beta*j)
            return exp(-z)*(-expm1(-(q**beta-1)*z))
        right=q**(d*l)*s0*sum(q**(-d*j)*ww(j) for j in range(J,top+l+1))
        ncheck(abs(scaled-right)<=1e-11*max(abs(scaled),abs(right),1e-200))
print(f"{checks} exact finite-model checks PASS; {numeric} supplemental numerical checks PASS")
