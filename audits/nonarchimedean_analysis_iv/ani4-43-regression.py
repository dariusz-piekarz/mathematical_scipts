"""Finite exact regressions; not substitutes for the analytic proofs."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from random import Random

checks = 0


def check(condition):
    global checks
    assert condition
    checks += 1


def dist(n, edges):
    d = [[None] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = Q(0)
    for u, v, w in edges:
        if d[u][v] is None or w < d[u][v]:
            d[u][v] = d[v][u] = w
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] is not None and d[k][j] is not None:
                    z = d[i][k] + d[k][j]
                    if d[i][j] is None or z < d[i][j]:
                        d[i][j] = z
    return d


def incidence_rank(n, e):
    rows = [[Q(int(v == i) - int(u == i)) for u, v, _ in e]
            for i in range(n)]
    r = 0
    for j in range(len(e)):
        p = next((p for p in range(r, n) if rows[p][j]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        c = rows[r][j]
        rows[r] = [x / c for x in rows[r]]
        for k in range(r + 1, n):
            c = rows[k][j]
            rows[k] = [x - c*y for x, y in zip(rows[k], rows[r])]
        r += 1
    return r


rng = Random(4301)
for n in range(1, 8):
    pairs = list(combinations_with_replacement(range(n), 2))
    for _ in range(100):
        e = [(i, rng.randrange(i), Q(rng.randrange(1, 20), rng.randrange(1, 8)))
             for i in range(1, n)]
        e += [(u, v, Q(rng.randrange(1, 20), rng.randrange(1, 8)))
              for u, v in (rng.choice(pairs) for _ in range(rng.randrange(0, 9)))]
        d = dist(n, e)
        r = incidence_rank(n, e)
        check(r == n-1)
        betti = len(e) - r
        g = [rng.randrange(0, 5) for _ in range(n)]
        check(1 - sum(1-x for x in g) + len(e) == betti + sum(g))
        for i, j, k in product(range(n), repeat=3):
            check(d[i][j] <= d[i][k] + d[k][j])
        for i, j in product(range(n), repeat=2):
            check(d[i][j] == d[j][i])
            check((d[i][j] == 0) == (i == j))
        # Attach a tree at one point; subdivide one edge, including loops.
        e2 = list(e)
        if e2:
            index = rng.randrange(len(e2))
            u, v, w = e2.pop(index)
            h = w * Q(rng.randrange(1, 10), 10)
            e2.extend([(u, n, h), (n, v, w-h)])
        else:
            e2.append((0,n,Q(1)))
        parent = rng.randrange(n+1)
        e2.extend([(parent,n+1,Q(2,3)),(n+1,n+2,Q(5,7))])
        d2 = dist(n+3, e2)
        for i,j in product(range(n),repeat=2):
            check(d2[i][j] == d[i][j])
        check(len(e2)-incidence_rank(n+3,e2) == betti)

# Value-group coordinates, length and ramification normalization.
for r, s, t in product(range(-7,8), repeat=3):
    if r < s < t:
        for sign in (-1,1):
            for translation in range(-4,5):
                f = lambda x: sign*x+translation
                check(abs(f(t)-f(r)) == abs(f(s)-f(r))+abs(f(t)-f(s)))
for e, n, v in product(range(1,15), range(1,25), range(1,10)):
    check(n*Q(v) == e*n*Q(v,e))

# Alternating sum for multiplication by uniformizer on finitely generated
# DVR modules: free ranks a_i, torsion counts b_i, b_0=b_{d+1}=0.
for d in range(1,6):
    for _ in range(2000):
        a = [rng.randrange(11) for _ in range(d+1)]
        b = [0] + [rng.randrange(11) for _ in range(d)] + [0]
        check(sum((-1)**i*(a[i]+b[i]+b[i+1]) for i in range(d+1))
              == sum((-1)**i*a[i] for i in range(d+1)))
# Finite graph models of nested connected outer portions, with
# arbitrary branching in the interior, and ends glued into a loop.
for _ in range(5000):
    n=rng.randrange(3,25)
    end_left=0;end_right=n if rng.randrange(2) else 0
    axis=[end_left]+list(range(1,n))+[end_right]
    for j in range(1,n):
        left=set(axis[:j+1])
        right=set(axis[j:])
        check(end_left in left and end_right in right)
        if j>1:check(set(axis[:j])<=left)
        if j<n-1:check(set(axis[j+1:])<=right)
    check(set(axis[:1])=={end_left})
    check(set(axis[-1:])=={end_right})
print(f"{checks} exact assertions PASS")
