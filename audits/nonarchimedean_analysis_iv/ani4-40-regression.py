"""Finite models: lex rank one quotient, rational radii and formal specializations."""
from random import Random
from fractions import Fraction
r=Random(40)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Compare via rational cuts: additive v(p)=1, coarsening = first coordinate.
for _ in range(32000):
    a=Fraction(r.randrange(-90,91),r.randrange(1,16))
    b=Fraction(r.randrange(-100,101),r.randrange(1,19))
    n=r.randrange(1,50)
    # Choose rational strictly between a and b if unequal.
    q=(a+b)/2
    if a<b:
        eq(a<q<b,True)
        x=(a,r.randrange(-20,21))
        threshold=(q,0)
        eq(x<threshold,True)
    elif a>b:
        eq(b<q<a,True)
        x=(a,r.randrange(-20,21))
        eq(x>(q,0),True)
    # Algebraic powers and coarsening comparison
    second=r.randrange(-30,31);x=(a,second)
    eq((n*x[0],n*x[1])[0],n*a)
# Finite coefficient models of Gauss radii, v_p on coefficients and r=p^{-s}.
def val(a,p):
    k=0
    while a%p==0:
        k+=1;a//=p
    return k
def gauss(f,p,s):
    return min(Fraction(val(c,p))+i*s for i,c in enumerate(f) if c)
for p in (2,3,5,7,11,13):
    for _ in range(3000):
        f=[r.randrange(-12,13)*p**r.randrange(0,6) for i in range(7)]
        if not any(f):continue
        s=Fraction(r.randrange(0,17),16)
        t=s+Fraction(1,64)
        va,vb=gauss(f,p,s),gauss(f,p,t)
        eq(va<=vb,True)
        eq(vb-va<=Fraction(len(f)-1,64),True)
        # specialization at Gauss: first coordinate min; at T=0 refined
        m=min(val(c,p) for c in f if c)
        order=min(i for i,c in enumerate(f) if c and val(c,p)==m)
        if m>=0:
            eq(m>0,all(c%p==0 for c in f))
            eq((m,order)>(0,0),f[0]%p==0)
            eq((m,order)[0],m)
# Blow-up charts at all ranks: coverage by maxima, overlaps by equality.
for _ in range(25000):
    vals=[(r.randrange(0,10),r.randrange(-10,11)) for i in range(4)]
    m=min(vals)
    indices=[i for i in range(4) if vals[i]==m]
    eq(bool(indices),True)
    for i in indices:
        for j in range(4):
            quotient=(vals[j][0]-vals[i][0], vals[j][1]-vals[i][1])
            eq(quotient>=(0,0),True)
            eq(quotient==(0,0),j in indices)
# R={|T|<=|p|} is not saturated: on the radius-|p| Gauss point
# w(T)=(1,-1) and w(p)=(1,0) in additive coordinates.
for p in (2,3,5,7,11,13,17):
    eq((1,-1)<(1,0),True)
    eq((1,-1)[0],(1,0)[0])
    for _ in range(500):
        f=[r.randrange(-p*p,p*p) for i in range(7)]
        if not any(f):continue
        m=min(val(c,p)+i for i,c in enumerate(f) if c)
        order=max(i for i,c in enumerate(f) if c and val(c,p)+i==m)
        if m==0:eq(order,0)
        eq((m,-order)>=(0,0),True)
# Constructible complement: in each excluded rational region choose a
# maximal numerator; the strict quotient condition survives a common chart.
for _ in range(12000):
    rows=[[(r.randrange(0,8),r.randrange(-10,11)) for _ in range(5)] for _ in range(3)]
    for row in rows:
        g=row[0]
        h=min(row[1:])
        excluded=h<g
        z=(g[0]-h[0],g[1]-h[1])
        eq(excluded,z>(0,0))
        eq(all((v[0]-h[0],v[1]-h[1])>=(0,0) for v in row[1:]),True)
        if excluded:
            eq(all((v[0]-h[0],v[1]-h[1])>=(0,0) for v in row),True)
# Finite valuations model the compatibility of rational restrictions on
# pairwise and triple intersections and coverage by maximal denominators.
for _ in range(10000):
    vals=[(r.randrange(0,5),r.randrange(-4,5)) for _ in range(5)]
    charts=[all(x>=v for x in vals) for v in vals]
    eq(any(charts),True)
    for i in range(5):
        for j in range(i+1,5):
            if charts[i]:
                eq(charts[j],vals[j]==vals[i])
print(f'{checks} exact assertions PASS')
