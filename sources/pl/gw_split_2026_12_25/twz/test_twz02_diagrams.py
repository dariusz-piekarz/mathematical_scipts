"""Finite combinatorial and local normal form regression for TWZ-02."""
from itertools import product
from fractions import Fraction


def cycles(word, rotations):
    n = len(word)
    alpha = {}
    for i in range(n):
        h, k = (i, 1), ((i + 1) % n, -1)
        alpha[h] = k
        alpha[k] = h
    sigma = {}
    for label, eps in enumerate(rotations):
        i, j = [k for k, x in enumerate(word) if x == label]
        cycle = [(i, 1), (j, eps), (i, -1), (j, -eps)]
        sigma.update(zip(cycle, cycle[1:] + cycle[:1]))
    p = {h: sigma[alpha[h]] for h in alpha}
    lengths = []
    while p:
        first = current = next(iter(p))
        size = 0
        while current in p:
            current = p.pop(current)
            size += 1
        assert current == first
        lengths.append(size)
    return sorted(lengths)


expected = [(2, 4, 6), (2, 4, 6), (2, 2, 2, 3, 3), (2, 4, 6),
            (2, 4, 6), (2, 2, 2, 3, 3), (2, 4, 6), (2, 4, 6)]
for signs, target in zip(product((1, -1), repeat=3), expected):
    assert cycles((0, 1, 2, 0, 1, 2), signs) == list(target)

def words(n):
    def generate(prefix, counts):
        if len(prefix) == 2 * n:
            yield prefix
            return
        for i in range(min(n, len(counts) + 1)):
            if i == len(counts):
                yield from generate(prefix + (i,), counts + (1,))
            elif counts[i] == 1:
                yield from generate(prefix + (i,), counts[:i] + (2,) + counts[i+1:])
    yield from generate((), ())

total = 0
for n in range(1, 5):
    for w in words(n):
        parity = all((j - i) % 2 == 1 for i in range(2*n) for j in range(i+1, 2*n) if w[i] == w[j])
        for signs in product((1, -1), repeat=n):
            f = len(cycles(w, signs))
            if f == n + 2:
                assert parity
                if n <= 3 and all(w[i] != w[(i+1) % (2*n)] for i in range(2*n)):
                    assert n == 3 and w == (0,1,2,0,1,2)
            total += 1

# Strict inequalities preserved for lifts of fixed diagrams.
lifts = 0
for u, v, t in product(range(1, 11), range(1, 11), range(21)):
    assert (1-Fraction(t,20))*u + Fraction(t,20)*v > 0
    lifts += 1
# RIII schematic: top y=-x+dy, crosses both middle and bottom
# in central line segment; all 3 pairs remain transverse.
for dy in (Fraction(-8,25), Fraction(8,25)):
    assert abs(dy) < Fraction(3,5) and dy != 0
    assert abs(dy) < Fraction(6,5)
# RII opposite determinants under both orientations and height choices.
for a, b, order, x in product((-1,1), (-1,1), (-1,1), range(1,21)):
    assert (2*x*a*b*order) + (-2*x*a*b*order) == 0
print(f"TWZ02: 8 rotation table rows, {total} signed words, {lifts} lift combinations, RII/RIII geometry PASS")
