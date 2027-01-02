"""Finite counterexample checks for the NCL-02 detailed proofs."""
from itertools import product, combinations
import unittest


class NCL02Regression(unittest.TestCase):
    def test_nonaffine_boolean_binary_slice(self):
        # Exhaustively verify the constructive part of Post's criterion for
        # all ternary Boolean functions. Constants and negation are available.
        points = list(product((0,1), repeat=3))
        checked = 0
        for bits in product((0,1), repeat=8):
            f = dict(zip(points,bits))
            c = f[(0,0,0)]
            slopes = [f[tuple(int(j==i) for j in range(3))]^c for i in range(3)]
            if all(f[x] == c ^ (slopes[0]*x[0]) ^ (slopes[1]*x[1]) ^ (slopes[2]*x[2])
                   for x in points):
                continue
            checked += 1
            found = False
            for i,j in combinations(range(3),2):
                k = next(x for x in range(3) if x not in (i,j))
                for fix in (0,1):
                    def g(x,y):
                        args = [0]*3
                        args[i],args[j],args[k] = x,y,fix
                        return f[tuple(args)]
                    if g(0,0)^g(0,1)^g(1,0)^g(1,1) != 1:
                        continue
                    a = g(1,0)^g(0,0)
                    b = g(0,1)^g(0,0)
                    offset = g(b,a)
                    self.assertTrue(all(g(x^b,y^a)^offset == x*y
                                        for x,y in product((0,1),repeat=2)))
                    found = True
            self.assertTrue(found)
        self.assertEqual(checked, 240)

    def test_signed_and_constraint_rule_duality(self):
        # All binary truth tables on two values, both independent and repeated
        # arguments, and all allowed output sets; verify complementary rules.
        A = (0,1)
        tuples = list(product(A,repeat=2))
        for table in product(A,repeat=4):
            f = dict(zip(tuples,table))
            for u,context,mask in product(tuples,(False,True),range(4)):
                allowed = {x for x in A if mask & (1<<x)}
                tableau = any(u==b for b in tuples if f[b] in allowed)
                self.assertEqual(tableau,f[u] in allowed)
                for a in A:
                    sequent = all(context or any(x!=y for x,y in zip(u,b))
                                  for b in tuples if f[b]!=a)
                    self.assertEqual(sequent,context or f[u]==a)
