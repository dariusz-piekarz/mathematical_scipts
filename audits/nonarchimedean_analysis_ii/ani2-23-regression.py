"""Exact invariant-mass and Fourier models in cross-characteristic fields."""
from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(2301)
checks=0
def check(c):
    global checks
    assert c
    checks+=1

def vp(x,p):
    t=0
    while x%p==0:x//=p;t+=1
    return t

def abs_p(x,p):
    if not x:return F(0)
    return F(p)**(vp(x.denominator,p)-vp(x.numerator,p))

for p,d,k,ell in product((2,3,5),(1,2,3),range(-5,6),(2,3,5,7)):
    Q=p**d
    u=F(Q)**(-k)
    check(Q*F(Q)**(-k-1)==u)
    check(abs_p(u,ell)==(F(p)**(d*k) if p==ell else 1))
    # masses of disjoint boxes at progressively smaller levels never tend to zero.
    for j in range(1,6):
        check(abs_p(F(Q)**(-j-1),ell)>=1)
    if Q%ell==0:check(all((Q*x)%ell==0 for x in range(ell)))

# Coefficient fields F_l with the required p^k-th roots. Work in exact
# arithmetic rather than binary floating point; F_l has trivial norm.
for p,k,ell,d in [(2,3,17,1),(3,2,19,1),(5,1,11,1),(2,2,17,2),(3,1,7,2)]:
    N=p**k
    zeta=next(z for z in range(1,ell) if pow(z,N,ell)==1 and pow(z,N//p,ell)!=1)
    G=list(product(range(N),repeat=d))
    size=len(G); inv=pow(size,-1,ell)
    dot=lambda a,x:sum(ai*xi for ai,xi in zip(a,x))
    phase=lambda e:pow(zeta,e%N,ell)
    add=lambda a,b:tuple((x+y)%N for x,y in zip(a,b))
    neg=lambda a:tuple(-x%N for x in a)
    for a in G:
        check(sum(phase(dot(a,x)) for x in G)%ell==(size%ell if not any(a) else 0))
    def Fourier(f,s=1):
        return {a:s*sum(f[x]*phase(-dot(a,x)) for x in G)%ell for a in G}
    def conv(f,g):
        return {x:sum(f[y]*g[add(x,neg(y))] for y in G)%ell for x in G}
    for _ in range(10):
        f={x:rng.randrange(ell) for x in G}
        g={x:rng.randrange(ell) for x in G}
        ff=Fourier(f)
        check(Fourier(ff)=={x:size*f[neg(x)]%ell for x in G})
        check(Fourier(Fourier(f,inv),inv)=={x:inv*f[neg(x)]%ell for x in G})
        check(Fourier(conv(f,g))=={a:ff[a]*Fourier(g)[a]%ell for a in G})
        # Recover general finite mass system from an arbitrary frequency profile.
        h={a:rng.randrange(ell) for a in G}
        mass={x:inv*sum(h[a]*phase(dot(a,x)) for a in G)%ell for x in G}
        check(Fourier(mass)==h)
        indicator={a:rng.randrange(2) for a in G}
        idem={x:inv*sum(indicator[a]*phase(dot(a,x)) for a in G)%ell for x in G}
        check(conv(idem,idem)==idem)
        profile={a:rng.randrange(1,ell) for a in G}
        inverse_profile={a:pow(profile[a],-1,ell) for a in G}
        M={x:inv*sum(profile[a]*phase(dot(a,x)) for a in G)%ell for x in G}
        Minv={x:inv*sum(inverse_profile[a]*phase(dot(a,x)) for a in G)%ell for x in G}
        check(conv(M,Minv)=={x:int(not any(x)) for x in G})

        # Uniform mass is a delta in frequency; point mass gives constant 1.
        check(Fourier({x:inv for x in G})=={a:int(not any(a)) for a in G})
        check(Fourier({x:int(not any(x)) for x in G})=={a:1 for a in G})
    # Ball formula: normalized measure 1/|G|, p^n Z/p^k in each coordinate.
    for n in range(k+1):
        step=p**n
        reps=list(product(range(step),repeat=d))
        sample=reps if len(reps)<5 else [reps[0],reps[1],reps[-1]]
        ann=p**(k-n)
        for b in sample:
            f={x:int(all((xi-bi)%step==0 for xi,bi in zip(x,b))) for x in G}
            out=Fourier(f,inv)
            factor=pow(p**(n*d),-1,ell)
            for a in G:
                want=factor*phase(-dot(a,b))%ell if all(ai%ann==0 for ai in a) else 0
                check(out[a]==want)

# Compatibility between adjacent finite Fourier inversions on Z/p^k.
for p,k,ell in [(2,3,17),(3,2,19),(5,1,11)]:
    N=p**k; zeta=next(z for z in range(1,ell) if pow(z,N,ell)==1 and pow(z,N//p,ell)!=1)
    h=[rng.randrange(ell) for a in range(N)]
    inv=lambda x:pow(x,-1,ell)
    mass=[inv(N)*sum(h[a]*pow(zeta,a*x%N,ell) for a in range(N))%ell for x in range(N)]
    for n in range(k+1):
        L=p**n; factor=N//L
        coarse=[sum(mass[x] for x in range(N) if x%L==y)%ell for y in range(L)]
        wanted=[inv(L)*sum(h[factor*a]*pow(zeta,(factor*a*y)%N,ell) for a in range(L))%ell for y in range(L)]
        check(coarse==wanted)

print(f"{checks} exact finite-model checks PASS")
