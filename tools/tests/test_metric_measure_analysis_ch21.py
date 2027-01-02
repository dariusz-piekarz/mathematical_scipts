"""Exact and finite witness checks for hole filling and De Giorgi iteration."""
import unittest
from fractions import Fraction as Q
class AMM21(unittest.TestCase):
    def test_hole_filling_geometric(self):
        for p in (1,2,3):
            theta=Q(1,2**(p+1)); tau=Q(3,4)
            a=theta*tau**(-p)
            self.assertLess(a,1)
            self.assertLess(sum(a**i for i in range(20)),1/(1-a))
    def test_iteration_threshold(self):
        A,b,alpha=Q(2),Q(4),Q(1)
        z=A**-1*b**-1
        for j in range(8):
            self.assertEqual(z,A**-1*b**(-j-1))
            z=A*b**j*z**2
    def test_level_measure_bound(self):
        vals=[Q(i,4) for i in range(12)]
        for k in (Q(0),Q(1),Q(2)):
            for gap in (Q(1,4),Q(1,2),Q(1)):
                self.assertLessEqual(sum(x>k+gap for x in vals)*gap**2,sum(max(0,x-k)**2 for x in vals))
    def test_linear_scaling(self):
        for i in range(1,100):
            t=Q(i,100)
            self.assertLessEqual(3*t*(1-t)**2,Q(4,9))
if __name__ == '__main__': unittest.main()
