"""Finite models: lex-weighted coordinates, nested-ball obstructions and HB constraints."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
# Model Laurent polynomial value in Q at the smallest exponent.
def clean(x):return {k:Q(v) for k,v in x.items() if v}
def add(x,y):return clean({k:x.get(k,0)+y.get(k,0) for k in x.keys()|y.keys()})
def neg(x):return {k:-v for k,v in x.items()}
def sub(x,y):return add(x,neg(y))
def val(x):return min(x) if x else float('inf')
def mul(x,y):
    z={}
    for i,a in x.items():
        for j,b in y.items():z[i+j]=z.get(i+j,0)+a*b
    return clean(z)
M=[{}, {Q(0):Q(1)}, {Q(1):Q(1)}, {Q(-1):Q(1)}, {Q(0):Q(-1)}]
weights=(Q(1,2),Q(-1,3))
def w(x):return min(val(a)+b for a,b in zip(x,weights))
V=list(product(M,repeat=2))
for x,y in product(V,repeat=2):
    check(w(tuple(add(a,b) for a,b in zip(x,y)))>=min(w(x),w(y)))
    for a in M:
        if a:check(w(tuple(mul(a,b) for b in x))==val(a)+w(x))
    check(w((x[0],{}))>=w(x))
# Descending c0 nests: x_n first n entries with valuations gamma_i=-1/i.
for n in range(1,70):
    for m in range(n+1,75):
        gam=[-Q(1,i) for i in range(n+1,m+1)]
        check(min(gam)==-Q(1,n+1))
        check(-Q(1,m+1)>-Q(1,n+1))
# One-dimensional HB ball compatibility in finite vector model, f(x,0)=x.
def w2(x,y):return min(val(x),val(y))
for x,y,z in product(M,repeat=3):
    th1=w2(sub(z,x),{0:1});th2=w2(sub(z,y),{0:1})
    check(val(sub(x,y))>=min(th1,th2))
# Ordered-group thresholds just below a convex subgroup; all finite shifts
# in H_n are absorbed by a later threshold.
def e(n,v,rank=7):
    return tuple(v if i==n else 0 for i in range(rank))
def va(x,y):return tuple(a+b for a,b in zip(x,y))
def lt(x,y):return tuple(reversed(x))<tuple(reversed(y))
for n in range(1,6):
    for j in range(1,21):
        gamma=va(e(n+1,-1),e(n,j))
        check(lt(gamma, e(0,0)))
        check(lt(gamma,va(e(n+1,-1),e(n,j+1))))
        for a,b in product(range(-4,5),repeat=2):
            c=va(e(n,a),e(0,b))
            l=j+abs(a)+2
            check(lt(gamma,va(va(e(n+1,-1),e(n,l)),c)))
print(f'{count} exact assertions PASS')
