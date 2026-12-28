"""Finite models supplement, not replace, the mathematical proof audit."""
import itertools
import unittest


def subsets(n):
    return [frozenset(i for i in range(n) if mask >> i & 1)
            for mask in range(1 << n)]


def posets(n):
    edges = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(edges)):
        le = {(i, i) for i in range(n)}
        le.update(e for k, e in enumerate(edges) if mask >> k & 1)
        if all((a, c) in le for a,b in le for b2,c in le if b == b2):
            yield le


def upsets(n, le):
    return [u for u in subsets(n)
            if all(b in u for a,b in le if a in u)]


def implication(n, le, u, v):
    return frozenset(a for a in range(n)
                     if all(b not in u or b in v for aa,b in le if aa == a))


class HeytingAudit(unittest.TestCase):
    def test_open_nuclei_and_all_finite_nuclei(self):
        for n in range(1, 4):
            for le in posets(n):
                h = upsets(n, le)
                one = frozenset(range(n))
                imp = lambda a,b: implication(n,le,a,b)
                js = [tuple(imp(u,a) for a in h) for u in h]
                for u in h:
                    j = lambda a: imp(u,a)
                    for a in h:
                        self.assertTrue(a <= j(a))
                        self.assertEqual(j(j(a)),j(a))
                        self.assertEqual(u & j(a),u & a)
                        for b in h:
                            self.assertEqual(j(a&b),j(a)&j(b))
                            self.assertEqual(j(imp(a,b)),imp(j(a),j(b)))
                for values in itertools.product(*(tuple(b for b in h if a <= b) for a in h)):
                    j = dict(zip(h, values)).__getitem__
                    if any(j(j(a)) != j(a) for a in h):
                        continue
                    if any(j(a&b) != j(a)&j(b) for a in h for b in h):
                        continue
                    preserves = all(j(imp(a,b)) == imp(j(a),j(b)) for a in h for b in h)
                    self.assertEqual(preserves, values in js)
                    if preserves:
                        u = frozenset.intersection(*(a for a in h if j(a)==one))
                        self.assertEqual(tuple(j(a) for a in h),tuple(imp(u,a) for a in h))

    def test_filter_closed_upset_correspondence(self):
        for n in range(1, 5):
            for le in posets(n):
                h = upsets(n, le)
                one = frozenset(range(n))
                for u in h:
                    f = [a for a in h if u <= a]
                    self.assertEqual(frozenset.intersection(*f),u)
                    # Principal filters of upsets containing each point are prime;
                    # check the spectrum description in the representation.
                    primes = [frozenset(i for i,a in enumerate(h) if x in a) for x in range(n)]
                    inds = frozenset(h.index(a) for a in f)
                    self.assertEqual({x for x,p in enumerate(primes) if inds<=p},set(u))

    def test_rieger_nishimura_finite_lifting_bound(self):
        for n in range(1, 6):
            for le in posets(n):
                for val in upsets(n,le):
                    f = {}
                    for x in reversed(range(n)):
                        s = {f[y] for a,y in le if a==x and y!=x}
                        if x in val:
                            k = 1
                        elif not s:
                            k = 2
                        elif s=={1}:
                            k = 3
                        else:
                            k = max(s)
                            if k-1 in s:
                                k += 2
                        f[x] = k
                        self.assertEqual(k==1,x in val)
                        self.assertLessEqual(k, 2*(n-x))
                        self.assertEqual({k}|s, {k}|set(range(1,k-1)))
