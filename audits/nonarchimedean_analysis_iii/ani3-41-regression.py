"""Finite models for ordered norms over a rational Laurent-polynomial subfield."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
# Laurent polynomials represented by finite maps from integer powers to rationals.
def clean(x):return {i:Q(a) for i,a in x.items() if a}
def add(x,y):return clean({i:x.get(i,0)+y.get(i,0) for i in x.keys()|y.keys()})
def neg(x):return {i:-v for i,v in x.items()}
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    z={}
    for i,a in x.items():
        for j,b in y.items():z[i+j]=z.get(i+j,0)+a*b
    return clean(z)
def c(n):return clean({0:n})
def t(k):return {k:Q(1)}
def val(x):return min(x) if x else float('inf')
def sign(x):return (x[min(x)]>0)-(x[min(x)]<0) if x else 0
def absf(x):return x if sign(x)>=0 else neg(x)
def le(x,y):return sign(sub(y,x))>=0
def maxf(x,y):return y if le(x,y) else x
v=[{},c(1),c(-1),t(1),t(-1),add(c(1),t(1)),sub(c(1),t(1)),neg(t(1))]
def dot(x,y):
    r={}
    for a,b in zip(x,y):r=add(r,mul(a,b))
    return r
def norm1(x):
    r={}
    for a in x:r=add(r,absf(a))
    return r
def normmax(x):
    r={}
    for a in x:r=maxf(r,absf(a))
    return r
X=list(product(v,repeat=2))
for x,y in product(X,repeat=2):
    a,b=dot(x,x),dot(y,y);d=dot(x,y)
    check(le(mul(d,d),mul(a,b)))
    z=tuple(add(a,b) for a,b in zip(x,y))
    check(le(norm1(z),add(norm1(x),norm1(y))))
    check(le(normmax(z),add(normmax(x),normmax(y))))
    check(val(normmax(z))>=min(val(normmax(x)),val(normmax(y))))
for x in X:
    n=normmax(x);m=norm1(x)
    check(le(mul(n,n),dot(x,x)))
    check(le(dot(x,x),mul(m,m)))
    check(le(m,mul(c(2),n)))
    for a in v:
        z=tuple(mul(a,b) for b in x)
        check(normmax(z)==mul(absf(a),n))
        check(norm1(z)==mul(absf(a),m))
for n in range(1,151):
    check(le(t(1), c(Q(1,n))))
    check(le(c(n),t(-1)))
    check(val(t(n+1))>val(t(n)))
# Finite-basis equivalence for triangular changes of coordinates
# with arbitrary infinitesimal/infinite coefficients.
for a in v:
    for x,y in X:
        # M=(1 a; 0 1), inverse=(1 -a; 0 1)
        z=(add(x,mul(a,y)),y)
        check((sub(z[0],mul(a,z[1])),z[1])==(x,y))
        C=add(c(1),absf(a))
        check(le(normmax(z),mul(C,normmax((x,y)))))
        check(le(normmax((x,y)),mul(C,normmax(z))))
print(f'{count} exact assertions PASS')
