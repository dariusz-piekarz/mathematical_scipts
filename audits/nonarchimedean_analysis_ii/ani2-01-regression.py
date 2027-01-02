"""Finite exact regressions for ANI2-01.
These are checks of arithmetic and structural identities, not general proofs.
"""
from fractions import Fraction as Q
from itertools import combinations
from random import Random

checks = 0

def check(test):
    global checks
    assert test
    checks += 1

def vp(x, p):
    x = Q(x)
    if x == 0:
        return None
    n, d = abs(x.numerator), x.denominator
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    while d % p == 0:
        d //= p
        e -= 1
    return e

def norm(x, p):
    v = vp(x, p)
    return Q(0) if v is None else Q(p) ** (-v)

def subsets(E):
    E = tuple(E)
    for k in range(len(E) + 1):
        for A in combinations(E, k):
            yield frozenset(A)

# Finite atom models: measure, envelope, exact max, disjoint additivity.
rng = Random(260231)
for p in (2, 3, 5, 7):
    N = frozenset(range(5))
    all_sets = list(subsets(N))
    for k in range(12):
        w = [Q(rng.randrange(-12, 13), p ** rng.randrange(0, 4))
             for _ in N]
        nus = {A: sum((w[i] for i in A), Q(0)) for A in all_sets}
        env = {A: max((norm(nus[B], p) for B in all_sets if B <= A), default=Q(0))
               for A in all_sets}
        for A in all_sets:
            check(env[A] == max((norm(w[i], p) for i in A), default=Q(0)))
            check(norm(nus[A], p) <= env[A])
            for B in all_sets:
                if A <= B:
                    check(env[A] <= env[B])
                if not A & B:
                    check(nus[A | B] == nus[A] + nus[B])
                    check(env[A | B] == max(env[A], env[B]))
        # Exact uniform difference on nested measurable sets.
        for B in all_sets:
            for C in all_sets:
                if C <= B:
                    check(max(norm(nus[A & B]-nus[A & C],p) for A in all_sets) == env[B-C])
        # Disjoint successive increments and tails.
        seq = list(N)
        rng.shuffle(seq)
        for j in range(len(seq)+1):
            A = frozenset(seq[:j])
            tail = N - A
            check(nus[N] - nus[A] == nus[tail])
        check(nus[N] == sum(w, Q(0)))

# Complex comparison and ultrametric envelope of two oppositely signed atoms.
for p in (2, 3, 5, 7, 11):
    check(max(norm(1,p),norm(-1,p),norm(0,p)) == 1)
    check(abs(1) + abs(-1) == 2)

# Atomic block example: each block has identical real mass, ultrametric
# convergence of exact partial sums to -1/(p+1).
for p in (2, 3, 5, 7, 11):
    for J in range(18):
        term = Q((p-1)*p**J)
        count = p**(J+1)-p**J
        check(count * norm(p**J,p) == p-1)
        check(Q(count)*p**J == Q((p-1)*p**(2*J)))
        partial = sum((Q((p-1)*p**(2*j)) for j in range(J+1)), Q(0))
        check(partial == Q(p-1)*Q(1-p**(2*(J+1)),1-p**2))
        limit = Q(-1,p+1)
        check(vp(partial-limit,p) == 2*(J+1))
        check(norm(limit,p) == 1)

# Uniform cylinder contents: exact refinement and translations on finite
# quotients. The upper-level cardinality is preserved exactly.
for p in (2, 3, 5, 7):
    for n in range(3):
        q = p**n
        for extra in range(3):
            N = p**(n+extra)
            for _ in range(16):
                A = {a for a in range(q) if rng.random() < 0.4}
                lifted = {b for b in range(N) if b % q in A}
                check(len(lifted) == len(A)*p**extra)
                check(Q(len(A),q) == Q(len(lifted),N))
                s = rng.randrange(N)
                translated = {(b+s)%N for b in lifted}
                base_translated = {(a+s)%q for a in A}
                check(translated == {b for b in range(N) if b%q in base_translated})
                check(Q(len(translated),N) == Q(len(lifted),N))
    # Shell values in p-adic and ell-adic coefficient fields.
    for n in range(24):
        check(norm(Q(1,p**n),p) == p**n)
        shell = Q(1,p**n)-Q(1,p**(n+1))
        check(shell == Q(p-1,p**(n+1)))
        check(norm(shell,p) == p**(n+1))
        for ell in (2,3,5,7,11):
            if ell != p:
                check(norm(Q(1,p**n),ell) == 1)
                check(norm(shell,ell) == norm(p-1,ell) > 0)

# Finite cyclic-group analog of the Haar converse intersection step:
# if U contains two translates of C and |U|<2|C|, they intersect.
for n in range(1,9):
    G = frozenset(range(n))
    all_sets = list(subsets(G))
    for C in all_sets:
        if not C:
            continue
        diff = {(a-b)%n for a in C for b in C}
        for U in all_sets:
            if not C <= U or len(U) >= 2*len(C):
                continue
            V = {v for v in G if {(v+c)%n for c in C} <= U}
            check(V <= diff)
            for v in V:
                check(bool(C & {(v+c)%n for c in C}))

# Distinct monomial valuations in lexicographic Z^2 and infinitely
# many values in the fixed interval [0,(1,0)] (finite witnesses).
for m in range(1,120):
    pts = [(0,j) for j in range(m+1)]
    check(len(set(pts)) == m+1)
    check(all((0,0) <= gamma <= (1,0) for gamma in pts))
    for aa,bb in zip(pts,pts[1:]):
        check(min(aa,bb) <= (1,0))

print(f"ANI2-01: {checks} exact checks PASS")
