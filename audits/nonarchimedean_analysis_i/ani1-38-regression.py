"""Finite exact regressions; no test establishes completeness or general zero bounds."""
from random import Random
from fractions import Fraction
rng=Random(381226)
count=0
def check(ok):
    global count
    assert ok
    count+=1
def ce(a,p):
    return {e:c%p if p else c for e,c in a.items() if (c%p if p else c)}
def ae(e,f): return tuple(x+y for x,y in zip(e,f))
def se(n,e): return tuple(n*x for x in e)
def add(a,b,p):
    c=dict(a)
    for e,x in b.items(): c[e]=c.get(e,0)+x
    return ce(c,p)
def neg(a,p):return ce({e:-c for e,c in a.items()},p)
def mul(a,b,p):
    c={}
    for e,x in a.items():
        for f,y in b.items():
            k=ae(e,f);c[k]=c.get(k,0)+x*y
    return ce(c,p)
def v(a):return min(a) if a else None
def check_min(P,beta):
    values=[(ae(v(a),se(i,beta)),i) for i,a in enumerate(P) if a]
    b=min(x for x,i in values)
    return b,max(i for x,i in values if x==b)
one={(0,0):1}
def poly_mul(A,B,p):
    C=[{} for _ in range(len(A)+len(B)-1)]
    for i,a in enumerate(A):
        for j,b in enumerate(B): C[i+j]=add(C[i+j],mul(a,b,p),p)
    return C
def poly_eval(A,x,p):
    z={}
    for c in reversed(A):z=add(mul(z,x,p),c,p)
    return z
def divroot(P,x,p):
    assert len(P)>1
    Q=[{} for _ in range(len(P)-1)]
    Q[-1]=P[-1]
    for j in range(len(Q)-2,-1,-1):Q[j]=add(P[j+1],mul(x,Q[j+1],p),p)
    rem=add(P[0],mul(x,Q[0],p),p)
    return Q,rem
def randh(base,p):
    return ce({base:rng.randrange(1,7),ae(base,(0,1)):rng.randrange(-2,3)},p)
# Weighted division, multiple roots, repeated roots, and exact largest minimum index.
for p in (0,2,3,5,7):
    for beta in ((0,-2),(0,0),(1,-1)):
        for _ in range(90):
            H=[randh((rng.randint(-1,1),rng.randint(-2,2)),p) for i in range(4)]
            if not any(H):H=[one]
            # force some roots at threshold, some strict interior; all factors monic
            roots=[randh(ae(beta,(0,rng.randrange(3))),p) for i in range(3)]
            roots.append(roots[0])
            P=H
            for x in roots:P=poly_mul(P,[neg(x,p),one],p)
            for x in reversed(roots):
                b,N=check_min(P,beta)
                check(not poly_eval(P,x,p))
                Q,rem=divroot(P,x,p)
                check(not rem)
                check(poly_mul(Q,[neg(x,p),one],p)==P)
                vq,Nq=check_min(Q,beta)
                check(vq==ae(b,se(-1,beta)))
                check(Nq==N-1)
                P=Q
            check(P==H)

# Lowest-degree term dominates for sufficiently large valuation of argument.
for p in (0,2,3,5):
    for _ in range(240):
        r=rng.randrange(5)
        coeff=[{} for j in range(r)]+[randh((rng.randrange(-2,3),rng.randrange(-2,3)),p) for j in range(6)]
        if not coeff[r]:coeff[r]=one
        b=min(v(c) for c in coeff if c)
        eta=max((0,1),ae(ae(v(coeff[r]),se(-1,b)),(0,1)))
        if not eta>(0,0):eta=(0,1)
        x={eta:1}
        expected=ae(v(coeff[r]),se(r,eta))
        check(v(poly_eval(coeff,x,p))==expected)

# Factorial valuation formula without floating arithmetic, and critical subsequence.
for p in (2,3,5,7,11,13):
    factorial_v=0
    for n in range(1,1200):
        m=n; digits=0
        while m:
            digits+=m%p;m//=p
        m=n
        while m%p==0:
            factorial_v+=1;m//=p
        check((p-1)*factorial_v==n-digits)
    for j in range(1,7):
        n=p**j;quotient=n;fv=0
        while quotient:
            quotient//=p;fv+=quotient
        check(Fraction(n,p-1)-fv==Fraction(1,p-1))

# Characteristic p derivative kernel and Hasse derivatives at zero.
for p in (2,3,5,7):
    for _ in range(200):
        a=[rng.randrange(p) for i in range(18)]
        d=[i*a[i]%p for i in range(1,len(a))]
        check((not any(d))==all(a[i]==0 for i in range(1,len(a)) if i%p))
        sparse=[a[i] if i%p==0 else 0 for i in range(len(a))]
        check(not any(i*sparse[i]%p for i in range(1,len(a))))

# Explicit Puiseux/L-C chains: strictly increasing unbounded vs bounded exponents.
primes=(2,3,5,7,11,13,17,19,23,29,31)
for n,p in enumerate(primes,1):
    r=n+Fraction(1,p)
    check(r.denominator==p and r>n)
    if n>1:check(r>prev)
    prev=r
for n in range(1,100):
    u=1-Fraction(1,n+1)
    check(0<u<1 and u<1-Fraction(1,n+2))

# Bounded increasing sequences in noncyclic value groups.
for n in range(1,100):
    check((0,n)<(0,n+1)<(1,0))
    check(Fraction(n,n+1)<Fraction(n+1,n+2)<1)
print(f"{count} exact checks PASS")
