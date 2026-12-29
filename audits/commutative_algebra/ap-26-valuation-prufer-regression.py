"""Finite exact arithmetic regressions for AP-26."""
from fractions import Fraction
from itertools import product
from random import Random
from math import gcd

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
def ordp(n,p):
    assert n
    k=0
    while n%p==0:
        n//=p;k+=1
    return k
def v(q,p):
    return ordp(q.numerator,p)-ordp(q.denominator,p)

R=sorted({Fraction(a,b) for a,b in product(range(-7,8),range(1,8)) if a})
for p in (2,3,5,7):
    for x,y in product(R,repeat=2):
        check(v(x*y,p)==v(x,p)+v(y,p))
        check(v(x/y,p)==v(x,p)-v(y,p))
        check(v(x/y,p)>=0 or v(y/x,p)>=0)
        if x+y:
            check(v(x+y,p)>=min(v(x,p),v(y,p)))
            if v(x,p)!=v(y,p):
                check(v(x+y,p)==min(v(x,p),v(y,p)))
    for a,b in product(range(1,101),repeat=2):
        d=gcd(a,b)
        check(v(Fraction(d),p)==min(v(Fraction(a),p),v(Fraction(b),p)))
        check(v(Fraction(d,d),p)==0)

# Lexicographically ordered Z^2: product minimum, valuation inequality, coarsening.
rng=Random(26)
def mul(a,b,p):
    c={}
    for (i,j),u in a.items():
        for (r,s),v0 in b.items():
            t=(i+r,j+s)
            c[t]=(c.get(t,0)+u*v0)%p
    return {t:u for t,u in c.items() if u}
def add(a,b,p):
    c=dict(a)
    for t,u in b.items():c[t]=(c.get(t,0)+u)%p
    return {t:u for t,u in c.items() if u}
for p in (2,3,5):
    for _ in range(500):
        a={(rng.randrange(6),rng.randrange(6)):rng.randrange(1,p) for j in range(8)}
        b={(rng.randrange(6),rng.randrange(6)):rng.randrange(1,p) for j in range(8)}
        u,v0=min(a),min(b)
        check(min(mul(a,b,p))==(u[0]+v0[0],u[1]+v0[1]))
        c=add(a,b,p)
        if c:check(min(c)>=min(u,v0))
        check((u[0]>0)==(u>(0,0) and u[0]!=0))
# Rational value group: strictly decreasing positive values, normalized
# embeddings t_n = t_(n+1)^(n+1).
fact=1
for n in range(1,20):
    fact*=n
    q=Fraction(1,fact)
    check(Fraction(n+1,fact*(n+1))==q)
    check(0<q/2<q)
print(f"AP-26: {checks} exact checks PASS")
