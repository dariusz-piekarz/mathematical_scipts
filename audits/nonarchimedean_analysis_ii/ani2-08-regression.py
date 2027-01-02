"""Exact finite checks of phases modulo 1 and conductor calculations (ANI2-08)."""
from fractions import Fraction as F
from random import Random
from math import floor
from itertools import product

checks=0
def check(cond):
    global checks
    assert cond
    checks+=1

def vp(n,p):
    assert n != 0
    n=abs(n); k=0
    while n%p==0:
        n//=p;k+=1
    return k

def valuation(x,p):
    return vp(x.numerator,p)-vp(x.denominator,p)

def phase(x,p):
    if x==0 or valuation(x,p)>=0: return F(0)
    k=-valuation(x,p); mod=p**k
    # reduce the p-integral unit p^k*x modulo p^k
    u=x*mod
    return F((u.numerator*pow(u.denominator,-1,mod))%mod,mod)

rng=Random(808)
for p in (2,3,5,7,11,13):
    values=[F(n,p**k) for k in range(5) for n in range(-9,10)]
    values.extend(F(rng.randrange(-50,51),rng.randrange(1,51)) for _ in range(75))
    for x in values:
        b=phase(x,p)
        check(0<=b<1)
        check(x==b or valuation(x-b,p)>=0)
        check((b==0)==(x==0 or valuation(x,p)>=0))
        check((phase(-x,p)+b)%1==0)
        for k in range(-4,5):
            a=F(p)**k
            check(phase(a*(x+F(1,p)),p)==(phase(a*x,p)+phase(a*F(1,p),p))%1)
            if x:
                check((phase(a*x,p)==0)==(valuation(x,p)>=-k))
        for y in values:
            check((phase(x,p)+phase(y,p))%1==phase(x+y,p))
    for k in range(-8,9):
        a=F(p)**k
        check(phase(a*F(p)**(-k),p)==0)
        check(phase(a*F(p)**(-k-1),p)==F(1,p))

# Finite fields: tuples of polynomial coefficients; irreducible monic moduli
# are X^2+X+1, X^3+X+1, X^2+1 over F3, X^2+2 over F5;
# include prime fields (modulus X).
for p,mod in [(2,(0,1)),(2,(1,1,1)),(2,(1,1,0,1)),(3,(1,0,1)),(5,(2,0,1))]:
    d=len(mod)-1
    els=list(product(range(p),repeat=d))
    zero=(0,)*d;one=(1,)+(0,)*(d-1)
    def add(a,b): return tuple((x+y)%p for x,y in zip(a,b))
    def mul(a,b):
        u=[0]*(2*d-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):u[i+j]=(u[i+j]+x*y)%p
        for i in range(len(u)-1,d-1,-1):
            c=u[i]
            for j in range(d):u[i-d+j]=(u[i-d+j]-c*mod[j])%p
        return tuple(u[:d])
    def power(a,n):
        b=one
        for _ in range(n):b=mul(b,a)
        return b
    def tr(a):
        s=zero
        for j in range(d):s=add(s,power(a,p**j))
        check(all(x==0 for x in s[1:]))
        return s[0]
    traces={a:tr(a) for a in els}
    check(set(traces.values())==set(range(p)))
    for a in els:
        if a!=zero:
            check(power(a,len(els)-1)==one)
            check(set(mul(a,b) for b in els)==set(els))
        for b in els:
            check(traces[add(a,b)]==(traces[a]+traces[b])%p)
            check(F(traces[add(a,b)],p)==(F(traces[a],p)+F(traces[b],p))%1)
    nonzero=next(a for a in els if traces[a]==1)
    for k in range(-6,7):
        series={2:zero,-1-k:nonzero}
        check(F(traces[series.get(-1-k,zero)],p)==F(1,p))
        # shifting s^{p-1} applied to an embedded t-series (t=s^p)
        coefficients={j:els[rng.randrange(len(els))] for j in range(-4,5)}
        embedded={p*j:c for j,c in coefficients.items()}
        shifted={j+p-1:c for j,c in embedded.items()}
        check(traces[embedded.get(-1,zero)]==0)
        check(traces[shifted.get(-1,zero)]==traces[coefficients[-1]])

# root-p extensions, a^n=p. Trace a^j = n*p^(j/n) for n|j, zero otherwise.
for p in (2,3,5,7,11):
    for n in range(1,12):
        delta=n*vp(n,p)+n-1
        for c in range(-7,8):
            cL=n*c-delta
            for r in range(-25,26):
                # fractional ideal has basis a^r,...,a^(r+n-1)
                j=next(j for j in range(r,r+n) if j%n==0)
                exponent=vp(n,p)+j//n
                check(exponent==(r+delta)//n)
                check((exponent>=c)==(r>=cL))
            check((cL+delta)//n==c)
            check((cL-1+delta)//n==c-1)
# Coordinate projection in a basis adapted to ramification indices:
# exact ideal image and conductor threshold, both signs.
for e in range(1,16):
    for n in range(-40,41):
        proj=-((-n)//e)
        check(e*(proj-1)<n<=e*proj)
        for c in range(-10,11):
            check((proj>=c)==(n>=e*(c-1)+1))
        for i in range(e):
            vi=-((i-n)//e)
            check(e*(vi-1)+i<n<=e*vi+i)
print(f"{checks} exact finite-model checks PASS")
