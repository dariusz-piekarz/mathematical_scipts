"""Exact finite measure/functional and ultrametric Riemann-sum fixtures."""
from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(2101)
checks=0
def check(c):
    global checks
    assert c
    checks+=1

def vp(x,p):
    t=0
    while x%p==0:
        t+=1;x//=p
    return t

def abs_p(x,p):
    if not x:return F(0)
    return F(p)**(vp(x.denominator,p)-vp(x.numerator,p))

for Q,depth in [(2,5),(3,4),(4,3),(5,3),(9,2)]:
    N=Q**depth
    for p in (2,3,5):
        absf=lambda x:abs_p(x,p)
        for _ in range(10):
            mass=[F(rng.randrange(-9,10),p**rng.randrange(4)) for i in range(N)]
            norm=max(map(absf,mass))
            f=[F(rng.randrange(-9,10),p**rng.randrange(4)) for i in range(N)]
            g=[F(rng.randrange(-9,10),p**rng.randrange(4)) for i in range(N)]
            I=lambda u:sum((x*y for x,y in zip(mass,u)),F(0))
            check(absf(I(f))<=norm*max(map(absf,f)))
            check(I([x+2*y for x,y in zip(f,g)])==I(f)+2*I(g))
            check(absf(I(f))<=max(absf(mass[i])*absf(f[i]) for i in range(N)))
            j=max(range(N),key=lambda j:absf(mass[j])*absf(f[j]))
            weighted=max(absf(mass[i])*absf(f[i]) for i in range(N))
            check(absf(I([f[i]*int(i==j) for i in range(N)]))==weighted)
            check(absf(I([x*y for x,y in zip(f,g)]))<=weighted*max(map(absf,g)))

            for i,z in enumerate(mass):
                check(I([F(j==i) for j in range(N)])==z)
            i=max(range(N),key=lambda j:absf(mass[j]))
            check(absf(I([F(j==i) for j in range(N)]))==norm)
            for n in range(depth+1):
                width=Q**(depth-n)
                vals=[sum(mass[i:i+width],F(0)) for i in range(0,N,width)]
                reps=[rng.randrange(i,i+width) for i in range(0,N,width)]
                step=[f[reps[i//width]] for i in range(N)]
                coarse=sum((v*f[j] for v,j in zip(vals,reps)),F(0))
                check(I(step)==coarse)
                # Oscillation bound on each finite atom; evaluate for chosen
                # samples and a second independent choice.
                osc=max(absf(f[i]-f[reps[i//width]]) for i in range(N))
                check(absf(I(f)-coarse)<=norm*osc)
                reps2=[rng.randrange(i,i+width) for i in range(0,N,width)]
                actual=max(absf(f[i]-f[j]) for i,j in zip(reps,reps2))
                coarse2=sum((v*f[j] for v,j in zip(vals,reps2)),F(0))
                check(absf(coarse2-coarse)<=norm*actual)
                for i in range(0,N,width):
                    # Point weight at a leaf is |mass|, its supremum on
                    # an atom equals max absolute values of its leaf masses.
                    check(absf(sum(mass[i:i+width],F(0)))<=max(map(absf,mass[i:i+width])))
    # Characteristic-positive trivially valued fields: exact duality on a
    # finite partition and independence from division by Q.
    for ell in (2,3,5,7):
        a=[rng.randrange(ell) for x in range(N)]
        f=[rng.randrange(ell) for x in range(N)]
        for n in range(depth+1):
            width=Q**(depth-n)
            masses=[sum(a[i:i+width])%ell for i in range(0,N,width)]
            coarse=sum(x*f[i*width] for i,x in enumerate(masses))%ell
            check(coarse==sum(a[i]*f[(i//width)*width] for i in range(N))%ell)
        check(all((sum(a[j]*int(i==j) for j in range(N))%ell)==a[i] for i in range(N)))

# Uniform p-adic clopen mass, f(x)=p^j on shell S_j, f(0)=0.
for p in (2,3,5,7):
    for n in range(1,20):
        S=sum(F(p)**j*(F(p)**(-j)-F(p)**(-j-1)) for j in range(n))
        check(S==F(n*(p-1),p))
        T=S+F(p-1,p)
        check(abs_p(T-S,p)==p)
    # Bounded non-Borel measure applied to the continuous f with shell
    # value p^j: partial sums converge p-adically to p/(1-p).
    for n in range(1,20):
        S=sum(F(p)**j for j in range(1,n+1))
        err=F(p,1-p)-S
        check(abs_p(err,p)==F(p)**(-n-1))
print(f"{checks} exact finite-model checks PASS")
