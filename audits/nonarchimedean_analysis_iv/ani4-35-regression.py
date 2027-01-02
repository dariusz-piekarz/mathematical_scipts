"""Finite exact models: valuations on rational charts, disk blow-up and saturation."""
from random import Random
from fractions import Fraction
from itertools import product
r=Random(35)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# A pi^N generator ensures nonempty maximum charts. In valuation form,
# chart overlap is the zero valuation of the ratio of denominators.
for _ in range(16000):
    N=r.randrange(1,20)
    vals=[Fraction(N),*(Fraction(r.randrange(0,40),r.randrange(1,8)) for _ in range(4))]
    m=min(vals)
    chart=[i for i in range(len(vals)) if vals[i]==m]
    eq(bool(chart),True)
    eq(m<=N,True)
    for i in chart:
        eq(all(v-vals[i]>=0 for v in vals),True)
        for j in range(len(vals)):
            eq(vals[j]-vals[i]==0,j in chart)
# Product of generators: maximum charts correspond exactly to pairs of maxima.
for _ in range(5000):
    a=[Fraction(r.randrange(0,18),r.randrange(1,7)) for _ in range(3)]
    b=[Fraction(r.randrange(0,18),r.randrange(1,7)) for _ in range(4)]
    c=min(x+y for x,y in product(a,b))
    eq(c,min(a)+min(b))
    for x,y in product(a,b):
        eq(x+y==c,x==min(a) and y==min(b))
# p-adic finite reductions in the disk chart T=p U; in the annulus
# chart (T,V)=(p U,U^{-1}) on the overlap where U is a unit.
for p in (2,3,5,7,11,13):
    for _ in range(1000):
        n=r.randrange(2,8);mod=p**n
        u=r.randrange(mod)
        t=p*u%mod
        eq((t-p*u)%mod,0)
        f=[r.randrange(-mod,mod) for _ in range(6)]
        eq(sum(a*t**j for j,a in enumerate(f))%mod,
           sum(a*p**j*u**j for j,a in enumerate(f))%mod)
        if u%p:
            v=pow(u,-1,mod)
            eq(u*v%mod,1)
            eq(t*v%mod,p)
# Torsion in naive chart: modulo p^n choose T=p U+p^(n-1).
# The naive relation p(pU-T)=0 holds; the saturated relation does not.
for p in (2,3,5,7,11,13,17):
    for n in range(2,9):
        mod=p**n
        for u in range(min(mod,100)):
            t=(p*u+p**(n-1))%mod
            eq((p*(p*u-t))%mod,0)
            eq((p*u-t)%mod!=0,True)
# Geometry of the special fibre: UV=0, gluing via units U and V.
for p in (2,3,5,7,11,13,17,19,23):
    xy=[(t,v) for t,v in product(range(p),repeat=2) if t*v%p==0]
    eq(len(xy),2*p-1)
    eq(sum(t==0 for t,v in xy),p)
    eq(sum(v==0 for t,v in xy),p)
    eq(sum(t==v==0 for t,v in xy),1)
    for u in range(1,p):
        v=pow(u,-1,p)
        eq(u*v%p,1)
    eq(p+p-(p-1),p+1) # exceptional P^1(k)
# A single pi^N chart covers the generic model for bounded b_i.
for p in (2,3,5,7,11):
    for _ in range(1200):
        N=r.randrange(1,8)
        bs=[r.randrange(0,p**5) for i in range(3)]
        aa=[p**N*b for b in bs]
        eq(all(a%(p**N)==0 for a in aa),True)
        eq([a//p**N for a in aa],bs)
        mod=p**r.randrange(2,7)
        for a,b in zip(aa,bs):
            eq((p**N*(b%mod)-a)%mod,0)
print(f'{checks} exact assertions PASS')
