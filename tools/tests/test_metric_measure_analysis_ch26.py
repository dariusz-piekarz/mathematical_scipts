"""Exact finite witness checks of the Cheeger quadratic criterion."""
import unittest
from fractions import Fraction as Q
from itertools import product
class AMM26(unittest.TestCase):
    def test_quadratic_euclidean(self):
        for a,b,c,d in product(range(-3,4),repeat=4):
            self.assertEqual((a+c)**2+(b+d)**2+(a-c)**2+(b-d)**2,2*(a*a+b*b+c*c+d*d))
    def test_nonquadratic_dual_l1(self):
        for a,b in product(range(-5,6),repeat=2):
            self.assertEqual((abs(a)+abs(b))**2+(abs(a)+abs(b))**2-2*a*a-2*b*b,4*abs(a*b))
    def test_energy_convex(self):
        for a,b in product(range(-3,4),repeat=2):
            for t in (Q(1,3),Q(1,2),Q(2,3)):
                self.assertLessEqual((t*a+(1-t)*b)**2,t*a*a+(1-t)*b*b)
    def test_parallelogram_polarization(self):
        for a,b,c,d in product(range(-3,4),repeat=4):
            self.assertEqual(Q((a+c)**2+(b+d)**2-(a-c)**2-(b-d)**2,4),a*c+b*d)
if __name__ == '__main__': unittest.main()
