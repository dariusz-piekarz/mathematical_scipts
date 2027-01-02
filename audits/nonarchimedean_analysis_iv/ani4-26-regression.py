"""Finite exact disc/polynomial regression; not a model of type 4 existence."""
from fractions import Fraction
from math import comb
from random import Random
r=Random(26)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
def v(x,p):
    x=Fraction(x)
    if x==0:return None
    n,d=abs(x.numerator),x.denominator
    e=0
    while n%p==0:n//=p;e+=1
    while d%p==0:d//=p;e-=1
    return Fraction(e)
def valmin(*xs):
    vals=[x for x in xs if x is not None]
    return min(vals) if vals else None
def shift(poly,a):
    return [sum(Fraction(poly[j])*comb(j,i)*a**(j-i) for j in range(i,len(poly))) for i in range(len(poly))]
def normexp(poly,a,s,p):
    # log_p(radius) = -s, valuation (negative log norm).
    vals=[v(c,p)+i*s for i,c in enumerate(shift(poly,a)) if c]
    return min(vals) if vals else None
def mul(f,g):
    h=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            h[i+j]+=x*y
    return h

for p in (2,3,5,7,11):
    for _ in range(1100):
        a=Fraction(r.randrange(-12,13),p**r.randrange(3))
        s=Fraction(r.randrange(-4,8),r.randrange(1,5))
        f=[r.randrange(-12,13) for _ in range(r.randrange(2,7))]
        g=[r.randrange(-12,13) for _ in range(r.randrange(2,7))]
        if not any(f):f[0]=1
        if not any(g):g[0]=1
        vf,vg=normexp(f,a,s,p),normexp(g,a,s,p)
        eq(normexp(mul(f,g),a,s,p),vf+vg)
        b=a+Fraction(r.randrange(-12,13))*Fraction(p)**(int(s.__ceil__()))
        eq(normexp(f,b,s,p),vf)
        t=s+Fraction(r.randrange(0,7),r.randrange(1,5))
        eq(normexp(f,b,t,p)>=vf,True)
        c=Fraction(r.randrange(-12,13),p**r.randrange(3))
        eq(normexp([-c,1],a,s,p),valmin(s,v(a-c,p)))
        # if c outside larger disc, its value is unchanged on subdiscs.
        vc=v(a-c,p)
        if vc is not None and vc<s:
            eq(v(b-c,p),vc)
            eq(normexp([-c,1],b,t,p),vc)
        # 0 radii: evaluate exactly in two ways.
        eq(shift(f,a)[0],sum(Fraction(x)*a**i for i,x in enumerate(f)))
# Inversion formulas for all linear factors in rational valuation models.
for p in (2,3,5,7,11):
    for _ in range(1600):
        c=Fraction(r.randrange(-12,13),p**r.randrange(3))
        d=Fraction(r.randrange(-12,13),p**r.randrange(3))
        s=Fraction(r.randrange(-4,8),r.randrange(1,5))
        vT=valmin(s,v(c,p))
        num=normexp([1,-d],c,s,p)
        actual=num-vT
        if c and s>v(c,p):
            expected=normexp([-d,1],1/c,s-2*v(c,p),p)
        else:
            expected=normexp([-d,1],0,-s,p)
        eq(actual,expected)
        if c and s>v(c,p):
            # Two inversions recover the center and radius.
            eq((s-2*v(c,p))-2*v(1/c,p),s)
print(f'{checks} exact assertions PASS')
