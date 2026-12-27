"""Finite witness checks of the variation algebra and approximation examples."""
import unittest
from fractions import Fraction as Q
from itertools import product
def variation(v):
    return sum(abs(x-y) for x,y in zip(v,v[1:]))
class AMM18(unittest.TestCase):
    def test_triangle_and_homogeneity(self):
        for a,b in product(product(range(-1,2),repeat=4),repeat=2):
            self.assertLessEqual(variation(tuple(x+y for x,y in zip(a,b))),variation(a)+variation(b))
            self.assertEqual(variation(tuple(-2*x for x in a)),2*variation(a))
    def test_disjoint_intervals(self):
        for v in product(range(3),repeat=5):
            self.assertGreaterEqual(variation(v),variation(v[:2])+variation(v[2:]))
    def test_ramp_step_variation(self):
        for n in range(1,16):
            vals=[max(0,min(1,Q(x+n,2*n))) for x in range(-2*n,2*n+1)]
            self.assertEqual(variation(vals),1)
    def test_product_increment(self):
        for a,b,c,d in product((Q(0),Q(1,3),Q(1)),repeat=4):
            self.assertLessEqual(abs(a*b-c*d),abs(a)*abs(b-d)+abs(d)*abs(a-c))
if __name__ == '__main__': unittest.main()
