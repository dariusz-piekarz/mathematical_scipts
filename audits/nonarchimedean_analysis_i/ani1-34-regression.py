"""Finite exact regressions over F_3; the full proof is in ANI1-34."""
from itertools import product, permutations

P = 3
zero = (0, 0)
one = {zero: 1}
checks = 0

def check(ok):
    global checks
    assert ok
    checks += 1

def add(a,b,sgn=1):
    return {k:c for k in a.keys()|b.keys()
            if (c:=(a.get(k,0)+sgn*b.get(k,0)) % P)}

def mul(a,b):
    c={}
    for x,u in a.items():
        for y,v in b.items():
            z=(x[0]+y[0],x[1]+y[1])
            c[z]=(c.get(z,0)+u*v)%P
    return {k:v for k,v in c.items() if v}

def sum_polys(seq):
    s={}
    for a in seq: s=add(s,a)
    return s

def prod_polys(seq):
    s=one
    for a in seq: s=mul(s,a)
    return s

def val(a):
    return min(a) if a else None

def above(a,q):
    return not a or val(a)>q

def subsets(n):
    return [frozenset(i for i in range(n) if bits>>i&1)
            for bits in range(1<<n)]

# Exact lexicographic value computations, cancellation, partitions of
# finite families, and threshold-dependent finite approximants.
sample=[
    {},
    {(-1,0):1}, {(-1,0):2, (0,1):1},
    {zero:2}, {(0,1):1,(1,0):2}, {(1,1):1}
]
for seq in product(sample, repeat=3):
    s=sum_polys(seq)
    for perm in permutations(range(3)):
        check(sum_polys(seq[i] for i in perm)==s)
    for F in subsets(3):
        check(add(sum_polys(seq[i] for i in F),
                  sum_polys(seq[i] for i in range(3) if i not in F))==s)
    for q in [(-1,0),zero,(0,1),(1,0),(1,1)]:
        E={i for i,f in enumerate(seq) if f and val(f)<=q}
        for F in subsets(3):
            if E<=F:
                check(above(add(s,sum_polys(seq[i] for i in F),-1),q))
for a,b,c,d in product(sample,repeat=4):
    left=mul(add(a,b),add(c,d))
    right=sum_polys(mul(f,g) for f,g in product([a,b],[c,d]))
    check(left==right)

# Products over finite subsets, compared with expansion into sums of
# products over subfamilies. Positive support ensures v(1+h)=0.
pos=[{}, {(0,1):1}, {(0,1):2,(1,0):1}, {(1,0):1}]
for seq in product(pos,repeat=4):
    sub=subsets(4)
    finite={F:prod_polys(add(one,seq[i]) for i in F) for F in sub}
    for G in sub:
        brute=sum_polys(prod_polys(seq[i] for i in F) for F in sub if F<=G)
        check(brute==finite[G])
        check(val(finite[G])==zero)
    for q in [(-1,0),zero,(0,1),(1,0)]:
        E={i for i,h in enumerate(seq) if h and val(h)<=q}
        for F in sub:
            if E<=F:
                check(above(add(finite[frozenset(range(4))],finite[F],-1),q))
    for F in sub:
        remaining=[seq[i] for i in range(4) if i not in F and seq[i]]
        if remaining:
            a=min(val(h) for h in remaining)
            tail=add(finite[frozenset(range(4))],finite[F],-1)
            check(not tail or val(tail)>=a)
            check(tail.get(a,0)==sum(h.get(a,0) for h in remaining)%P)
        for i in range(4):
            if i not in F:
                check(add(finite[F|{i}],finite[F],-1)==mul(finite[F],seq[i]))

# Geometric identity and valuations of the finite residual.
for h in pos[1:]:
    a=val(h)
    for N in range(1,15):
        terms=[prod_polys([h]*n) for n in range(N+1)]
        residual=add(one,mul(add(one,h,-1),sum_polys(terms)),-1)
        check(residual==prod_polys([h]*(N+1)))
        check(val(residual)==((N+1)*a[0],(N+1)*a[1]))

# Finite truncations of the formal infinite-product examples:
# the first omitted monomial occurs once, at (N+1)*a.
for a in [(0,1),(1,0)]:
    for M in range(2,20):
        factors=[{zero:1, (n*a[0],n*a[1]):1} for n in range(1,M+1)]
        total=prod_polys(factors)
        for N in range(M):
            residual=add(total,prod_polys(factors[:N]),-1)
            key=((N+1)*a[0],(N+1)*a[1])
            check(val(residual)==key)
            check(residual[key]==1)

print(f"{checks} exact checks PASS")
