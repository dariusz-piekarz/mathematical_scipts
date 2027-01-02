"""Finite exact regressions; no finite enumeration proves cofinality claims."""
from itertools import product
from fractions import Fraction
checks=0
def check(c):
    global checks
    assert c
    checks+=1
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def scale(n,a):return tuple(n*x for x in a)
# Finite-rank lexicographic value groups.  Explicit cofinal multiples
# of the first generator, and obstruction for the second generator.
for a,b in product(range(-40,41),repeat=2):
    target=(a,b)
    n=max(1,a+1)
    check((n,0)>target)
    check((0,n)<(1,0))
    check((n,-n*n)>target)
    check((0,n)<(1,0) and (n,0)>target)
# Convex subgroup of infinitesimals in Z²_lex and quotient order:
for a,b,c,d in product(range(-7,8),repeat=4):
    x,y=(a,b),(c,d)
    eta=(1,0)
    if a==0 and c==0:
        m=1+abs(b)+abs(d)
        check(scale(m,(0,abs(b)))<eta and scale(m,(0,abs(d)))<eta)
        check(add(x,y)[0]==0)
    if a<c:
        check(x<y)
    check(add(x,y)[0]==a+c)
# Products and ordering on finite support with highest index priority.
for d in range(1,6):
    for v in product(range(-2,3),repeat=d):
        # e_d dominates n*gamma by construction, for any n sampled.
        gamma=v+(0,)
        e=(0,)*d+(1,)
        for n in (1,2,10,100,10000):
            check(tuple(reversed(scale(n,gamma)))<tuple(reversed(e)))
# Nonhenselian example: odd order 1 cannot be twice integer.
for n in range(-100,101):
    check(2*n!=1)
# Hardy rational coefficient and u-power valuation lexicographic rules:
# first nonzero term of product determined by lexicographically
# smallest support; coefficients rational, exact.
terms=list(product(range(-2,3),repeat=2))
from random import Random
rnd=Random(56)
def mul(f,g):
    r={}
    for x,a in f.items():
        for y,b in g.items():
            z=add(x,y);r[z]=r.get(z,0)+a*b
    return {z:a for z,a in r.items() if a}
for i in range(4000):
    f={x:Fraction(rnd.choice((-2,-1,1,2))) for x in rnd.sample(terms,5)}
    g={x:Fraction(rnd.choice((-3,-1,1,3))) for x in rnd.sample(terms,3)}
    h=mul(f,g)
    check(min(h)==add(min(f),min(g)))
    check(h[min(h)]==f[min(f)]*g[min(g)])
# Completion distinction: first exponent determines u-adic convergence,
# even if the second coefficient exponent tends in the opposite direction.
for n in range(1,1000):
    check((0,n)<(1,0))
    check((n,-n*n)>(n-1,n*n))
# Exact order on finite truncations of lexicographic value groups:
# convex subgroups are tails; rational conditions are tests of membership.
for d in range(1,8):
    for k,j in product(range(1,d+1),repeat=2):
        inc=(k>=j)
        for i in range(d):
            if inc and i>=k:check(i>=j)
    for i in range(d):
        opens=[k for k in range(1,d+1) if i>=k]
        check(all(j in opens for k in opens for j in range(1,k+1)))
# Hardy differential of finite Laurent polynomials in x and u,
# D(x^a u^b)=a x^(a-1)u^b - b x^a u^b.
def deriv(f):
    r={}
    for (b,a),c in f.items():
        if a:r[(b,a-1)]=r.get((b,a-1),0)+a*c
        if b:r[(b,a)]=r.get((b,a),0)-b*c
    return {k:v for k,v in r.items() if v}
def plus(f,g):
    r=f.copy()
    for k,v in g.items():r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}
for _ in range(4000):
    f={x:Fraction(rnd.choice((-2,-1,1,2))) for x in rnd.sample(terms,5)}
    g={x:Fraction(rnd.choice((-3,-1,1,3))) for x in rnd.sample(terms,3)}
    df=deriv(f)
    if df:check(min(b for b,a in df)>=min(b for b,a in f))
    check(deriv(mul(f,g))==plus(mul(df,g),mul(f,deriv(g))))
print(checks,"exact assertions PASS")
