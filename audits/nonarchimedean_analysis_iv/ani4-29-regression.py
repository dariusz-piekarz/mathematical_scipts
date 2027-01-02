"""Finite models for relative tensor relations, split point, and Laurent gluing."""
from random import Random
r=Random(29)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Tensor of split finite étale algebras over a split base is the
# algebra of functions on the compatible pairs.
for _ in range(12000):
    m=r.randrange(1,8)
    n=r.randrange(1,12)
    l=r.randrange(1,12)
    f=[r.randrange(m) for i in range(n)]
    g=[r.randrange(m) for j in range(l)]
    pairs={(i,j) for i in range(n) for j in range(l) if f[i]==g[j]}
    bybase=set()
    for c in range(m):
        I=[i for i in range(n) if f[i]==c]
        J=[j for j in range(l) if g[j]==c]
        bybase.update((i,j) for i in I for j in J)
    eq(pairs,bybase)
    eq(len(pairs),sum(f.count(c)*g.count(c) for c in range(m)))
    # Products of idempotents vanish on inconsistent pairs.
    p=17
    a=[r.randrange(p) for i in range(n)]
    b=[r.randrange(p) for j in range(l)]
    c=[r.randrange(p) for k in range(m)]
    for i,j in pairs:
        eq((a[i]*c[f[i]]*b[j])%p,(a[i]*c[g[j]]*b[j])%p)
# Finite split polynomial: evaluating at distinct roots gives
# the inverse to the Lagrange-basis map.
p=29
for _ in range(4000):
    roots=r.sample(range(p),r.randrange(1,10))
    for i,a in enumerate(roots):
        for j,b in enumerate(roots):
            v=1
            for q,c in enumerate(roots):
                if q!=i:v=v*(b-c)*pow((a-c)%p,-1,p)%p
            eq(v,int(i==j))
# Weighted sup on a finite Laurent polynomial glues two contiguous annuli.
for _ in range(8000):
    a,b,c=sorted([r.randrange(-10,11) for i in range(3)])
    vals={k:r.randrange(-20,21) for k in range(-10,11)}
    def norm(lo,hi):
        return min(v+k*(lo if k>=0 else hi) for k,v in vals.items())
    # valuation exponents: weight p^-lo at outer end, p^-hi inner
    eq(norm(a,c),min(norm(a,b),norm(b,c)))
# Compatibility of finite-cover local fiber products and scalar extensions.
for _ in range(5000):
    base=set(range(r.randrange(1,7)))
    Y=list(range(r.randrange(1,11))); Z=list(range(r.randrange(1,11)))
    f={y:r.choice(tuple(base)) for y in Y}; g={z:r.choice(tuple(base)) for z in Z}
    cuts=[{x for x in base if r.randrange(2)} for i in range(3)]
    cuts.append(base-set.union(*cuts))
    YC=[{y for y in Y if r.randrange(2)} for i in range(3)]
    ZC=[{z for z in Z if r.randrange(2)} for i in range(3)]
    YC.append(set(Y)-set.union(*YC)); ZC.append(set(Z)-set.union(*ZC))
    P=lambda C,D,E:{(y,z) for y in D for z in E if f[y]==g[z] and f[y] in C}
    local=[(C,D,E) for C in cuts for D in YC for E in ZC]
    eq(set.union(*(P(*q) for q in local)),P(base,Y,Z))
    C,D,E=r.choice(local); C1,D1,E1=r.choice(local)
    eq(P(C,D,E)&P(C1,D1,E1),P(C&C1,D&D1,E&E1))
print(f'{checks} exact assertions PASS')
