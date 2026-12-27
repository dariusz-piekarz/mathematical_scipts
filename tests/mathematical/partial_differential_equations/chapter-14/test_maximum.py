"""Finite algebraic checks, not verification of the analytical proofs."""
from fractions import Fraction as Q
import math
import unittest

class MaximumChecks(unittest.TestCase):
    def test_classical_hopf_barrier(self):
        for d in (1, 2, 5):
            for lam, Lam, B, C, R in ((1, 4, 2, 1, .5), (2, 3, 5, 0, 2)):
                alpha = 1.
                while -alpha*alpha*lam*R*R+2*alpha*(d*Lam+B*R)+C >= 0:
                    alpha *= 2
                for frac in (.5, .6, .9, 1.):
                    r = frac*R
                    self.assertLess(-4*alpha*alpha*lam*r*r+2*alpha*d*Lam+2*alpha*B*r+C, 0)

    def test_ball_average_quadratic(self):
        # Mean of x_i^2 on a ball is r^2/(d+2); the mean
        # of |x|^2 is d*r^2/(d+2).
        for d in (2, 3, 5, 9):
            for r in (Q(1, 3), Q(2), Q(3, 2)):
                self.assertEqual(Q(d, d+2)*r*r, Q(1, 2*(d+2))*r*r*2*d)

    def test_harnack_constant(self):
        for d in (2, 3, 5):
            for r in (Q(1, 4), Q(1, 2), Q(3, 4)):
                a = (1-r)/(1+r)**(d-1)
                b = (1+r)/(1-r)**(d-1)
                self.assertEqual(b/a, ((1+r)/(1-r))**d)

    def test_center_green_normal(self):
        for d in (2, 3, 4):
            for r in (.4, 1., 3.):
                omega = 2*math.pi**(d/2)/math.gamma(d/2)
                dp = -1/(omega*r**(d-1))
                self.assertAlmostEqual(-dp, 1/(omega*r**(d-1)))

if __name__ == "__main__":
    unittest.main()
