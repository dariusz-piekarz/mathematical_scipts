"""Finite exact Laurent-polynomial fixtures for standard-part measure and subgraphs."""
from fractions import Fraction as Q
import itertools,random
# indices -4..6; enough to retain coefficients of products used in fixtures.
def mono(k,c=1):return {k:Q(c)} if c else {}
def norm(p):return {k:x for k,x in p.items() if x}
def add(p,q):return norm({k:p.get(k,0)+q.get(k,0) for k in p.keys()|q.keys()})
def neg(p):return {k:-v for k,v in p.items()}
def sub(p,q):return add(p,neg(q))
def mul(p,q):
    r={}
    for i,x in p.items():
        for j,y in q.items():r[i+j]=r.get(i+j,0)+x*y
    return norm(r)
def order(p):
    for k in sorted(p):
        if p[k]:return 1 if p[k]>0 else -1
    return 0
def le(p,q):return order(sub(q,p))>=0
def st(p):
    if any(k<0 for k in p):return float('inf') if order(p)>0 else float('-inf')
    return p.get(0,Q(0))
def sm(ps):
    s={}
    for p in ps:s=add(s,p)
    return s
rng=random.Random(3601)
count=0
def check(x):
    global count
    assert x
    count+=1
# Exact finite lengths; additivity, translation, scale by a finite unit.
for _ in range(1500):
    a=add(mono(0,Q(rng.randrange(-10,11),3)),mono(1,rng.randrange(-10,11)))
    x=add(mono(0,Q(rng.randrange(1,10),3)),mono(2,rng.randrange(-10,11)))
    y=add(mono(0,Q(rng.randrange(1,10),5)),mono(1,rng.randrange(-10,11)))
    b=add(a,x);c=add(b,y)
    check(st(sub(c,a))==st(x)+st(y))
    u=mono(-1,rng.randrange(-9,10))
    check(st(sub(add(c,u),add(a,u)))==st(sub(c,a)))
    scale=add(mono(0,Q(rng.randrange(1,10),7)),mono(1,2))
    check(st(mul(scale,x))==st(scale)*st(x))
    check(st(add(x,mono(2,3)))==st(x))
    check(st(mul(x,y))==st(x)*st(y))
    check(st(sm([x,y,mono(3),mono(4)]))==st(x)+st(y))
# Infinite vs infinitesimal factors: standard part must be taken after product.
for k in range(1,40):
    check(st(mono(k))==0)
    check(st(mono(-k))==float('inf'))
    check(st(mul(mono(k),mono(-k)))==1)
    check(st(mul(mono(k,Q(3,2)),mono(-k,Q(2,3))))==1)
    check(st(mul(mono(k+1),mono(-k)))==0)
    check(st(mul(mono(k),mono(-k-1)))==float('inf'))
# Finite piecewise lower/upper standard-part integrals for a continuous affine phi.
for n in range(1,80):
    eps=Q(1,n)
    lo=sm(mono(0,Q(j,n*n)) for j in range(n))
    hi=sm(mono(0,Q(j+1,n*n)) for j in range(n))
    check(st(lo)<=Q(1,2)<=st(hi))
    check(st(sub(hi,lo))==eps)
    check(st(add(lo,mono(1,n)))==st(lo))
# Distinct galaxies and real-section vs fibre saturation witnesses.
for r,s in itertools.combinations(range(-20,21),2):
    check(st(sub(mono(-1,r),mono(-1,s)))==float('-inf'))
    check(st(add(mono(0,r),mono(1)))==r)
# Finite model of galaxy decomposition and translation to standard parts.
for _ in range(300):
    labels=[rng.randrange(-5,6) for i in range(20)]
    lengths=[Q(rng.randrange(1,10),3) for i in labels]
    groups={g:sum(x for k,x in zip(labels,lengths) if k==g) for g in set(labels)}
    check(sum(groups.values())==sum(lengths))
    for label in groups:
        a=add(mono(-1,label),mono(0,Q(2,3)))
        b=add(a,mono(0,groups[label]))
        check(st(sub(b,a))==groups[label])
print(f"{count} exact assertions PASS")
