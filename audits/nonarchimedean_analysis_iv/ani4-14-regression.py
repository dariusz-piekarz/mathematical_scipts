"""Finite models: equivalence relations, gluing and pullbacks, and Laurent match."""
from itertools import product
from random import Random
r=Random(14);n=0
def check(x):
    global n
    assert x
    n+=1
for _ in range(1200):
    X=set(range(r.randrange(1,10)))
    cover=[{x for x in X if r.randrange(2)} for i in range(r.randrange(1,7))]
    cover.append(X-set.union(set(),*cover))
    nodes={(i,x) for i,U in enumerate(cover) for x in U}
    eq=lambda a,b:a[1]==b[1]
    check(all(eq(a,a) for a in nodes))
    for a,b in product(nodes,repeat=2):
        check(eq(a,b)==eq(b,a))
    for a in nodes:
        cls={b for b in nodes if eq(a,b)}
        check(all({c for c in nodes if eq(b,c)}==cls for b in cls))
    for i,U in enumerate(cover):
        for j,V in enumerate(cover):
            check({x for k,x in nodes if k==i and any(eq((k,x),(j,y)) for y in V)}==U&V)
    vals={x:r.randrange(7) for x in X}
    sections=[{x:vals[x] for x in U} for U in cover]
    check(dict(kv for s in sections for kv in s.items())==vals)
    S=range(3);Y=range(r.randrange(1,8))
    f={x:r.choice(S) for x in X};g={y:r.choice(S) for y in Y}
    P={(x,y) for x,y in product(X,Y) if f[x]==g[y]}
    VV=[{y for y in Y if r.randrange(2)} for _ in range(3)];VV.append(set(Y)-set.union(set(),*VV))
    pieces=[P&set(product(U,V)) for U,V in product(cover,VV)]
    check(set.union(set(),*pieces)==P)
    for (U,V),(U2,V2) in product(product(cover,VV),repeat=2):
        check((P&set(product(U,V)))&(P&set(product(U2,V2)))==P&set(product(U&U2,V&V2)))
for p in (2,3,5,7):
    for _ in range(1000):
        a=[r.randrange(p) for _ in range(6)]
        b=[r.randrange(p) for _ in range(6)]
        fa={i:v for i,v in enumerate(a) if v}
        gb={-i:v for i,v in enumerate(b) if v}
        check((fa==gb)==(a[0]==b[0] and not any(a[1:]) and not any(b[1:])))
# Explicit split quadratic algebra over F_3: t^2-1 with roots 1 and -1.
for a,b in product(range(3),repeat=2):
    for c,d in product(range(3),repeat=2):
        ev=lambda u,v:((u+v)%3,(u-v)%3)
        check(ev(a*c+b*d,a*d+b*c)==tuple(x*y%3 for x,y in zip(ev(a,b),ev(c,d))))
check(len({ev(a,b) for a,b in product(range(3),repeat=2)})==9)
# In characteristic p, a purely inseparable polynomial after adjoining
# its root produces a single local factor F_p[e]/(e^p).
for p in (2,3,5,7):
    def mul(a,b):
        c=[0]*p
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                if i+j<p:c[i+j]=(c[i+j]+x*y)%p
        return c
    one=[1]+[0]*(p-1)
    for _ in range(500):
        a=[r.randrange(p) for j in range(p)]
        power=one
        for j in range(p):power=mul(power,a)
        check(power==[a[0]]+[0]*(p-1))
        if a[0]:
            inv=one
            for j in range(p-1):inv=mul(inv,a)
            inv=[z*pow(a[0],-1,p)%p for z in inv]
            check(mul(a,inv)==one)
        else:check(power==[0]*p)
print(f"{n} exact finite assertions PASS")
