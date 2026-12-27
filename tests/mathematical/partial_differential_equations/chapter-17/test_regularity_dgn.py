"""Finite algebraic checks, not verification of the analytical proof."""
import unittest
from fractions import Fraction as Q


class IterationChecks(unittest.TestCase):
    def test_superlinear_threshold(self):
        for a in (Q(1, 4), Q(3)):
            # delta=1, b=2: threshold 1/(2a)
            y = 1/(2*a)
            for n in range(10):
                self.assertEqual(y, 1/(a*2**(n+1)))
                y = a*2**n*y*y

    def test_negative_exponents_sign(self):
        for beta in (Q(-1, 5), Q(-2), Q(-8)):
            self.assertLess(beta-1, 0)
            self.assertLess(beta**2/(beta-1)**2, 1)

    def test_forced_superlinear_exponent(self):
        for d in (3, 5, 15):
            q = Q(d, 2)+Q(1, 10)
            s = Q(2*d, d-2)
            self.assertGreater(s/(q/(q-1))-2, 0)

    def test_forced_oscillation_iteration(self):
        theta = Q(1, 3)
        gamma, alpha = Q(1, 2), Q(1, 4)
        scale = 4**float(alpha)
        self.assertLess(float(theta)*scale, 1)
        y = 1.
        for j in range(30):
            y = float(theta)*y+4**(-j*float(gamma))
            self.assertLess(y*scale**(j+1), 4.)


if __name__ == '__main__':
    unittest.main()
