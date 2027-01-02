"""Finite exact checks for comparisons of ordered valuation groups.

The unbounded cofinality, completeness and Baire claims are proved in
the chapter. These finite checks test the group arithmetic, scaling,
and lifting identities, not the general topological claims.
"""
from itertools import product

checks = 0


def ck(condition):
    global checks
    assert condition
    checks += 1


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def neg(a):
    return tuple(-x for x in a)


def mul(n,a):
    return tuple(n*x for x in a)


def sub(a,b):
    return add(a,neg(b))


def val_abs(a):
    return max(a,neg(a))


# Lexicographic Z^2, quotient onto first coordinate.
gamma = (1,0)
vals = list(product(range(-4,5), repeat=2))
for a,b in product(vals, repeat=2):
    ck(not (a > b) or a[0] >= b[0])
    ck(not (a[0] > b[0]) or a > b)
    ck((add(a,b)[0]) == a[0]+b[0])
    if a[0] == b[0] == 0:
        ck(add(a,b)[0] == 0)
    if a[0] == 0 and neg(val_abs(a)) <= b <= val_abs(a):
        ck(b[0] == 0)
for a in vals:
    if a[0] == 0:
        for n in range(1,33):
            ck(mul(n,val_abs(a)) < gamma)
    elif a != (0,0):
        ck(mul(2,val_abs(a)) >= gamma)
    if a > (0,0):
        for b in vals:
            if a[0] > 0:
                n = abs(b[0])+2
                ck(mul(n,a)>b)
            else:
                ck(mul(1000,a)<gamma)

# Scaling used by the uniform-boundedness theorem.
for alpha,x,b in product(vals[::5], repeat=3):
    a = sub(alpha,x)
    ck(add(a,x)==alpha)
    y = sub(b,a)
    ck(add(a,y)==b)
    ck(y==add(x,sub(b,alpha)))

# Finite truncated model of the group with no cofinal positive element.
# Largest supported index has priority; each e_(m+1) dominates all finite
# multiples of vectors supported in the first m positions.
for m in range(1,6):
    next_basis = (1,) + (0,)*m
    for v in product(range(-2,3), repeat=m):
        if v > (0,)*m:
            for n in (1,2,7,100):
                ck((0,)+mul(n,v)<next_basis)

# Check exact surjective lifting on a finite-dimensional diagonal
# monomial model: x_j = t^(-d_j)y_j; valuation of each coordinate
# is shifted exactly by d_j, and min gives the vector valuation.
for d1,d2,y1,y2 in product(vals[::10],repeat=4):
    x1,x2=sub(y1,d1),sub(y2,d2)
    ck(add(x1,d1)==y1 and add(x2,d2)==y2)
    ck(min(x1,x2)>=sub(min(y1,y2),max(d1,d2)))

# Higher-rank lex interval contains arbitrarily many distinct values.
for n in range(1,151):
    v=[(0,j) for j in range(n)]
    ck(len(set(v))==n and all((0,0)<=a<=(1,0) for a in v))
    for a,b in zip(v,v[1:]):
        ck(min(a,b)<=(1,0) and a!=b)
print(f"ANI3-48: {checks} exact assertions PASS")
