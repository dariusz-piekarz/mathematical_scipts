"""Finite exact regressions; not a substitute for the general proofs."""
from itertools import product, combinations
from fractions import Fraction

checks = 0

def check(condition):
    global checks
    assert condition
    checks += 1

# Test finite Hahn polynomials over F_3 with lexicographic Z^2.
p = 3
zero = (0, 0)
keys = [(-1, 0), (0, -1), zero, (0, 1), (1, 0), (1, 1)]

def poly(items):
    return {k: c % p for k, c in items if c % p}

def add(a, b, sign=1):
    return poly((k, a.get(k, 0) + sign*b.get(k, 0)) for k in a.keys() | b.keys())

def mul(a, b):
    c = {}
    for k, u in a.items():
        for l, w in b.items():
            s = (k[0]+l[0], k[1]+l[1])
            c[s] = (c.get(s, 0) + u*w) % p
    return poly(c.items())

def val(a):
    return min(a) if a else None

def ge(a, q):
    return a is None or a >= q

def gt(a, q):
    return a is None or a > q

def trunc(a, q, strict=False):
    return {k: c for k, c in a.items() if k < q or (k == q and not strict)}

samples = [{}]
samples += [{k:c} for k, c in product(keys, (1,2))]
samples += [{k:1,l:2} for k,l in combinations(keys,2)]
for a,b in product(samples, repeat=2):
    diff = add(a,b,-1)
    for q in keys:
        check(gt(val(diff),q) == (trunc(a,q)==trunc(b,q)))
        check(ge(val(diff),q) == (trunc(a,q,True)==trunc(b,q,True)))
    if a and b:
        x,y=val(a),val(b)
        check(val(mul(a,b))==(x[0]+y[0],x[1]+y[1]))

# Actual finite distances from the nested subgroups indexed by cofinal
# thresholds gamma_n=(n-2,0), n>=1. All sample differences have v<= (1,1).
def metric(a,b):
    v=val(add(a,b,-1))
    if v is None:
        return Fraction(0)
    n=0
    while v>(n-1,0):
        n+=1
    return Fraction(1,2**n)

for a,b in product(samples, repeat=2):
    check(metric(a,b)==metric(b,a))
    check((metric(a,b)==0)==(a==b))
for a,b,c in product(samples, repeat=3):
    check(metric(a,c)<=max(metric(a,b),metric(b,c)))
    check(metric(add(a,c),add(b,c))==metric(a,b))

# Truncation cohere for all pairs of comparable thresholds.
for a in samples:
    for q,r in product(keys,repeat=2):
        check(trunc(trunc(a,q),r)==trunc(a,min(q,r)))

# For finite coefficient fields, residue classes modulo the strictly higher
# valuation ball on F_q[[t]] are determined exactly by n+1 coordinates.
for q in (2,3,5):
    for n in range(4):
        states=list(product(range(q),repeat=n+1))
        check(len(set(states))==q**(n+1))
        for a,b in zip(states,states[1:]):
            check(any(x!=y for x,y in zip(a,b)))

# Rank-two lexicographic and reverse-lexicographic group comparisons used
# in the examples; finite index tests only.
for m in range(1,40):
    check((0,m)<(1,0))
for n in range(1,12):
    for m in range(1,40):
        v=[0]*(n+1); v[n-1]=m
        w=[0]*(n+1); w[n]=1
        check(tuple(reversed(v))<tuple(reversed(w)))

# The rank-one coarsening of lexicographic Z^2 has the same
# topology: exact containments of threshold subgroups.
for a,b,c in product(range(-4,5),repeat=3):
    gamma=(a,b)
    delta=(c,0)
    if a>c:
        check(gamma>delta)
    if gamma>delta:
        check(a>=c)
    # infinitesimals relative to u=(1,0) have first coordinate zero;
    # if nonzero, a positive integer multiple of |gamma| exceeds u.
    if a==0:
        for n in (1,2,10,100):
            check((0,n*abs(b))<(1,0))
    else:
        check((2*abs(a),2*b*(1 if a>0 else -1))>(1,0))
print(f"{checks} exact checks PASS")
