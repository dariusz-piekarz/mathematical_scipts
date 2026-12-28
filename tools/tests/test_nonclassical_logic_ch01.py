"""Finite regression of the gap-insertion algebra in NCL-01.

These exhaustive small-chain checks are independent of (and do not replace)
the mathematical proof of the embedding and strong standard completeness.
"""
import itertools
import unittest


def finite_tnorms(n):
    cells = [(i, j) for i in range(1, n - 1) for j in range(i, n - 1)]
    for values in itertools.product(*(range(i + 1) for i, j in cells)):
        tab = [[0] * n for _ in range(n)]
        for x in range(n):
            tab[n-1][x] = tab[x][n-1] = x
        for (i, j), v in zip(cells, values):
            tab[i][j] = tab[j][i] = v
        if not all(tab[a][b] <= tab[a][b+1]
                   for a in range(n) for b in range(n-1)):
            continue
        if not all(tab[tab[a][b]][c] == tab[a][tab[b][c]]
                   for a,b,c in itertools.product(range(n),repeat=3)):
            continue
        yield tab


def residuum(tab, a, b):
    return max(c for c, v in enumerate(tab[a]) if v <= b)


class TestNCL01GapInsertion(unittest.TestCase):
    def test_all_small_tnorms_and_gaps(self):
        checked = 0
        for n in range(2, 6):
            for tab in finite_tnorms(n):
                for h in range(1, n):
                    # Insert p immediately before old h, using new indices.
                    p = h
                    old = lambda x: x + (x >= h)
                    collapse = lambda x: h if x == p else x - (x > p)
                    m = n+1
                    new = [[0]*m for _ in range(m)]
                    for a,b in itertools.product(range(m), repeat=2):
                        v = tab[collapse(a)][collapse(b)]
                        new[a][b] = p if p in (a,b) and v == h else old(v)
                    for a,b,c in itertools.product(range(m), repeat=3):
                        self.assertEqual(new[new[a][b]][c],new[a][new[b][c]])
                        self.assertEqual(new[a][b], new[b][a])
                        if b <= c:
                            self.assertLessEqual(new[a][b],new[a][c])
                        self.assertEqual(new[a][b] <= c, b <= residuum(new,a,c))
                    for a in range(m):
                        self.assertEqual(new[a][m-1],a)
                        self.assertEqual(new[a][0],0)
                    for a,b in itertools.product(range(n),repeat=2):
                        self.assertEqual(new[old(a)][old(b)],old(tab[a][b]))
                        self.assertEqual(residuum(new,old(a),old(b)),old(residuum(tab,a,b)))
                    checked += 1
        self.assertGreater(checked, 50)
