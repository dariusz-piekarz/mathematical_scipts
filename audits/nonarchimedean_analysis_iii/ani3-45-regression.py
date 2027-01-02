"""Finite models for lexicographic Krull values and quotient cuts."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
count=0
def check(c):
    global count
    assert c
    count+=1
# Finite Laurent supports in Z² with lexicographic order.
def clean(x):return {k:Q(v) for k,v in x.items() if v}
def add(x,y):return clean({k:x.get(k,0)+y.get(k,0) for k in x.keys()|y.keys()})
def neg(x):return {k:-v for k,v in x.items()}
def mul(x,y):
    z={}
    for (a,b),c in x.items():
        for (u,v),d in y.items():
            k=(a+u,b+v);z[k]=z.get(k,0)+c*d
    return clean(z)
def val(x):return min(x) if x else (float('inf'),0)
def va(a,b):return (a[0]+b[0],a[1]+b[1])
m=[{(i,j):Q(c)} for i,j,c in product(range(-1,2),range(-1,2),(-1,1))]
m+=[{}, {(0,0):Q(1),(1,-1):Q(1)}]
for x,y in product(m,repeat=2):
    check(val(add(x,y))>=min(val(x),val(y)))
    check(val(mul(x,y))==va(val(x),val(y)) if x and y else not mul(x,y))
    if val(x)!=val(y):check(val(add(x,y))==min(val(x),val(y)))
for n in range(1,151):
    check((0,n)<(1,0))
    check((n,0)>(n-1,2000))
# Rational approximants of sqrt(2), by dyadic lower truncations.
g=[]
for k in range(1,80):
    q=2**k
    a=Q(isqrt(2*q*q),q)
    check(a*a<2)
    if g:check(a>=g[-1])
    g.append(a)
for a,b in product(g[::7],repeat=2):
    # Finite samples for inclusions of lower cuts and translation invariance.
    grid=[Q(j,16) for j in range(-48,49)]
    A={x for x in grid if x<a};B={x for x in grid if x<b}
    check(A&B=={x for x in grid if x<min(a,b)})
    for x in grid:check((x+1<a+1)==(x<a))
# Equivalence bounds for triangular linear changes on the lexicographic value group.
for a,x,y in product(m,repeat=3):
    ax=mul(a,y);z=add(x,ax)
    check(add(z,neg(ax))==x)
    if a and (x or y):
        c=min((0,0),val(a))
        vx=min(val(x),val(y));vz=min(val(z),val(y))
        check(vz>=va(vx,c))
        check(vx>=va(vz,c))
print(f'{count} exact assertions PASS')
