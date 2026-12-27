"""Exact finite witness checks for displacement interpolation."""
import unittest
from fractions import Fraction as Q
from itertools import product
class AMM24(unittest.TestCase):
    def test_dyadic_distance(self):
        for x,y in product(range(-4,5),repeat=2):
            for i,j in product(range(9),repeat=2):
                t,s=Q(i,8),Q(j,8)
                self.assertEqual(abs((1-t)*x+t*y-((1-s)*x+s*y)),abs(t-s)*abs(x-y))
    def test_square_convexity(self):
        for x,y,o in product(range(-2,3),repeat=3):
            for t in (Q(0),Q(1,3),Q(2,3),Q(1)):
                self.assertEqual(((1-t)*x+t*y-o)**2,(1-t)*(x-o)**2+t*(y-o)**2-t*(1-t)*(x-y)**2)
    def test_w1_mixture(self):
        for i,j in product(range(8),repeat=2):
            a,b=Q(i,7),Q(j,7)
            self.assertEqual(abs(a-b),max(a-b,0)+max(b-a,0))
    def test_speed_partition(self):
        for m in (2,4,8,16):
            vals=[Q(9,m) for _ in range(m)]
            self.assertEqual(sum(vals),9)
            self.assertTrue(all(v==vals[0] for v in vals))
if __name__ == '__main__': unittest.main()
