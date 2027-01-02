"""Finite exact regressions for Hahn substitution; not proofs."""
from fractions import Fraction as Q
from itertools import product
from math import comb

checks=0
def check(ok):
    global checks
    assert ok
    checks += 1

# Finite Hahn polynomials over F_3, lexicographic Z^2.
p=3
z=(0,0)
one={z:1}
def add(a,b,sgn=1):
    return {k:c for k in a.keys()|b.keys()
            if (c:=(a.get(k,0)+sgn*b.get(k,0)) % p)}
def mul(a,b):
    c={}
    for x,u in a.items():
        for y,v in b.items():
            r=(x[0]+y[0],x[1]+y[1])
            c[r]=(c.get(r,0)+u*v)%p
    return {k:v for k,v in c.items() if v}
def power(a,n):
    b=one
    for _ in range(n): b=mul(b,a)
    return b
def scale(a,c):
    return {k:d for k,v in a.items() if (d:=c*v%p)}
def val(a): return min(a) if a else None
def plus(a,b): return (a[0]+b[0],a[1]+b[1])
def times(n,a): return (n*a[0],n*a[1])
def polyadd(f,g):
    return [add(f[i] if i<len(f) else {},g[i] if i<len(g) else {})
            for i in range(max(len(f),len(g)))]
def polymul(f,g):
    out=[{} for _ in range(len(f)+len(g)-1)]
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            out[i+j]=add(out[i+j],mul(a,b))
    return out
def evalp(f,h):
    s={}
    for a in reversed(f): s=add(a,mul(s,h))
    return s
def w(f,beta):
    values=[plus(val(a),times(n,beta)) for n,a in enumerate(f) if a]
    return min(values) if values else None
def shift(f,c):
    out=[{} for _ in f]
    for n,a in enumerate(f):
        for j in range(n+1):
            out[j]=add(out[j],mul(scale(a,comb(n,j)),power(c,n-j)))
    return out
def compose(f,g):
    s=[{}]
    for a in reversed(f):
        s=polyadd([a],polymul(s,g))
    return s
def ge(x,y): return x is None or (y is not None and x>=y)

coeff=[{},one,{(0,1):1},{(-1,0):2},{z:2,(1,0):1}]
ps=list(product(coeff,repeat=2))
pts=[{},one,{(0,1):1},{(1,0):1},{(-1,1):1}]
for f,g in product(ps,repeat=2):
    prod=polymul(f,g)
    for beta in [(-1,0),z,(0,1),(1,0)]:
        a,b=w(f,beta),w(g,beta)
        check(w(prod,beta)==(plus(a,b) if a is not None and b is not None else None))
        finite=[x for x in [a,b] if x is not None]
        check(ge(w(polyadd(f,g),beta),min(finite) if finite else None))
    for h in pts:
        check(evalp(prod,h)==mul(evalp(f,h),evalp(g,h)))
        check(evalp(polyadd(f,g),h)==add(evalp(f,h),evalp(g,h)))
for f in product(coeff,repeat=3):
    for c in pts:
        shifted=shift(f,c)
        check(shift(shifted,scale(c,-1))==list(f))
        for y in pts:
            check(evalp(shifted,y)==evalp(f,add(c,y)))
        for beta in [(-1,0),z,(0,1)]:
            if ge(val(c),beta):
                check(w(shifted,beta)==w(f,beta))
                check(ge(val(evalp(f,c)),w(f,beta)))
# Exact Gauss reduction and a small monomial detecting each
# nonzero polynomial over the finite coefficient field.
for f in product(coeff,repeat=3):
    if not any(f):continue
    for beta in [(-1,0),z,(0,1),(1,0)]:
        c=w(f,beta)
        red=[a.get(plus(c,times(-n,beta)),0) for n,a in enumerate(f)]
        check(any(red))
        for y in [{},one,{z:2},{(0,1):1},{z:2,(0,1):1}]:
            x=mul({beta:1},y)
            check((val(evalp(f,x))==c)==(sum(a*y.get(z,0)**n for n,a in enumerate(red))%p!=0))
        m=next(n for n,a in enumerate(f) if a)
        gamma=(beta[0]+10,beta[1])
        check(val(evalp(f,{gamma:1}))==plus(val(f[m]),times(m,gamma)))
for f,g in product(ps,repeat=2):
    fg=compose(f,g)
    for x in pts:
        check(evalp(fg,x)==evalp(f,evalp(g,x)))

# Rational binomial identity, truncated at a fixed degree,
# and rational parameter deformation f(t) -> f(t(1+t)).
def binom(c,n):
    a=Q(1)
    for j in range(n): a*=Q(c-j,j+1)
    return a
alphas=[Q(-2),Q(-1,2),Q(0),Q(1,2),Q(2,3),Q(3)]
for c,d in product(alphas,repeat=2):
    for n in range(12):
        check(sum((binom(c,j)*binom(d,n-j) for j in range(n+1)),Q(0))
              ==binom(c+d,n))
def qadd(a,b,sgn=1):
    return {q:d for q in a.keys()|b.keys()
            if (d:=a.get(q,0)+sgn*b.get(q,0))}
def qmul(a,b,cut):
    c={}
    for x,u in a.items():
        for y,v in b.items():
            if x+y<=cut: c[x+y]=c.get(x+y,Q(0))+u*v
    return {k:v for k,v in c.items() if v}
def twist(a,cut):
    out={}
    for q,c in a.items():
        n=0
        while q+n<=cut:
            out[q+n]=out.get(q+n,Q(0))+c*binom(q,n)
            n+=1
    return {k:v for k,v in out.items() if v}
qsample=[{q:Q(1),q+Q(1,3):Q(-2)} for q in alphas]
for a,b in product(qsample,repeat=2):
    # For exact truncated product, evaluate each twisting at a cutoff
    # compensating the possibly negative minimum of the other series.
    cut=Q(7)
    lhs=twist(qmul(a,b,cut),cut)
    rhs=qmul(twist(a,cut-min(b)),twist(b,cut-min(a)),cut)
    check(lhs==rhs)
for f in qsample:
    cut=Q(6)
    d=f.copy(); inv=f.copy()
    # D=T-id raises exponents by at least 1; iterate finite inverse
    # modulo the chosen cutoff.
    for n in range(1,20):
        d=qadd(twist(d,cut),d,-1)
        if not d: break
        check(min(d)>=min(f)+n)
        inv=qadd(inv,d,(-1)**n)
    check(twist(inv,cut)==f)

print(f"{checks} exact checks PASS")
