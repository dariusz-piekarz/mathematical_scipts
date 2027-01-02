"""Exact finite checks of ANI3-02 identities; not a proof over infinite fields."""
from fractions import Fraction as Q
from itertools import product

count = 0

def check(cond):
    global count
    assert cond
    count += 1

def abs3(x):
    x = Q(x)
    if not x:
        return Q(0)
    n, d = abs(x.numerator), x.denominator
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    while d % 3 == 0:
        d //= 3
        e -= 1
    return Q(3) ** (-e)

def q(x):
    return max(abs3(x[0]), 3 * abs3(x[1]))

def sm(a, x):
    return tuple(a * u for u in x)

def add(x, y):
    return tuple(a + b for a,b in zip(x,y))

scalars = sorted({Q(a,b) for a in range(-4,5) for b in (1,3,9)})
coords = [Q(0), Q(1), Q(-1), Q(3), Q(1,3), Q(2,3), Q(9), Q(-1,9)]
xs = list(product(coords, repeat=2))
# L = {q <= 1}, norm has values 3^Z (or zero).
for x in xs:
    s = q(x)
    for a in scalars:
        check(q(sm(a,x)) == abs3(a)*s)
        if a:
            check((q(sm(1/a,x)) <= 1) == (s <= abs3(a)))
            check((q(sm(1/a,x)) < 1) == (s < abs3(a)))
    for y in xs:
        t = q(y)
        check(q(add(x,y)) <= max(s,t))
        check(abs(s-t) <= q(add(x,sm(-1,y))))
        if s != t:
            check(q(add(x,y)) == max(s,t))
    if s:
        vals = [Q(3)**j for j in range(-9,10)]
        check(min(v for v in vals if s <= v) == s)
        check(min(v for v in vals if s < v) == 3*s)

# Discrete value rounding: fractional weights, all comparisons exact.
vals = [Q(3)**j for j in range(-14,15)]
for w, x in product((Q(1,2),Q(1),Q(3,2),Q(5),Q(11)),xs):
    s = w*q(x)
    if s:
        closed = min(v for v in vals if s <= v)
        strict = min(v for v in vals if s < v)
        check(s <= closed <= 3*s)
        check(s <= strict <= 3*s)
        check(strict == closed or strict == 3*closed)
        if s in vals:
            check(strict == 3*s and closed == s)
        else:
            check(strict == closed)

# Finite algebraic model for O-convex combinations in Z/27Z.
mod = 27
M = set(range(0,mod,3))
for base in range(mod):
    A = {(base+x)%mod for x in M}
    for x,y in product(A,repeat=2):
        for a in range(mod):
            check((a*x+(1-a)*y)%mod in A)
        check((x+y-base)%mod in A)
    for a,b in product(range(mod),repeat=2):
        # x=base+3, y=base+6, z=base+12.
        check((a*(base+3)+b*(base+6)+(1-a-b)*(base+12))%mod in A)

# Dominance using powers of a fixed uniformizer, even when weights not in group.
for r, x in product((Q(1,7),Q(1),Q(5,2),Q(7)),xs):
    P = q(x)
    if not P:
        continue
    n = min(j for j in range(-20,21) if Q(1,3)**j*P < r)
    check(r/3 <= Q(1,3)**n*P < r)
    qnew = max(2*abs3(x[0]), Q(1,2)*abs3(x[1]))
    check(qnew <= 2*P)

# Product topology: an unused coordinate can escape each proposed bound.
for k in range(1,9):
    F = set(range(k))
    for j in range(k,k+4):
        for n in range(1,9):
            vector = [Q(0)]*(k+4)
            vector[j] = Q(1,3)**n
            check(max(abs3(vector[i]) for i in F) == 0)
            check(abs3(vector[j]) == 3**n)
# Coordinate lattices L=prod 3^n O, M=prod 3^m O.
for n,m,x in product(product(range(-1,2),repeat=2),product(range(-1,2),repeat=2),xs):
    def gauge(a,y):return max(Q(3)**j*abs3(t) for j,t in zip(a,y))
    meet=tuple(max(a,b) for a,b in zip(n,m))
    join=tuple(min(a,b) for a,b in zip(n,m))
    check(gauge(meet,x)==max(gauge(n,x),gauge(m,x)))
    # An explicit decomposition attaining the infimum in the coordinate case.
    u=tuple(t if a<=b else Q(0) for a,b,t in zip(n,m,x))
    v=tuple(t if a>b else Q(0) for a,b,t in zip(n,m,x))
    check(add(u,v)==x)
    check(gauge(join,x)==max(gauge(n,u),gauge(m,v)))
print(f"ANI3-02: {count} exact assertions PASS")
