"""Exact finite analogues of coarea, perimeter submodularity and clipping."""
import unittest
from itertools import product
from fractions import Fraction as Q
def tv(v):
    return sum(abs(a-b) for a,b in zip(v,v[1:]))
class AMM19(unittest.TestCase):
    def test_coarea_discrete(self):
        for v in product(range(-2,3),repeat=4):
            self.assertEqual(tv(v),sum(tv(tuple(int(x>t) for x in v)) for t in range(-2,3)))
    def test_perimeter_submodular(self):
        for a,b in product(product(range(2),repeat=5),repeat=2):
            self.assertLessEqual(tv(tuple(max(x,y) for x,y in zip(a,b)))+tv(tuple(min(x,y) for x,y in zip(a,b))),tv(a)+tv(b))
    def test_layer_discretization(self):
        for a in range(-30,31):
            x=Q(a,10); h=Q(1,4); M=2
            levels=[-M+h*(Q(1,2)+i) for i in range(16)]
            approx=-M+h*sum(x>t for t in levels)
            self.assertLessEqual(abs(approx-max(-M,min(M,x))),h)
    def test_complement_perimeter(self):
        for a in product(range(2),repeat=6):
            self.assertEqual(tv(a),tv(tuple(1-x for x in a)))
if __name__ == '__main__': unittest.main()
