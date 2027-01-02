"""Finite arithmetic checks of formulas, not substitutes for capacity proofs."""
import math
import unittest


def shell_cap(d, r, R):
    if d == 1:
        return 2 / (R-r)
    if d == 2:
        return 2*math.pi/math.log(R/r)
    area = 2*math.pi**(d/2)/math.gamma(d/2)
    return (d-2)*area/(r**(2-d)-R**(2-d))


class CapacityChecks(unittest.TestCase):
    def test_scaling(self):
        for d in range(1, 8):
            self.assertAlmostEqual(shell_cap(d, 1, 2)*3**(d-2), shell_cap(d, 3, 6))

    def test_sphere_expansion(self):
        for d in range(1, 8):
            self.assertLess(shell_cap(d, 1, 4), shell_cap(d, 1, 2))
            self.assertGreater(shell_cap(d, 1.1, 4), shell_cap(d, 1, 4))

    def test_point_limit(self):
        self.assertAlmostEqual(shell_cap(1, 1e-8, 1), 2, places=6)
        for d in range(2, 8):
            self.assertLess(shell_cap(d, 1e-7, 1), shell_cap(d, 1e-3, 1))

    def test_green_radial_bounds(self):
        for d in range(3, 7):
            for k in range(1, 8):
                r = 2**(-k)
                for t in (0.51, 0.75, 1):
                    value = ((t*r)**(2-d)-(2*r)**(2-d))*r**(d-2)
                    self.assertGreaterEqual(value, 1-2**(2-d)-1e-12)
                    self.assertLessEqual(value, 2**(d-2))

    def test_wiener_product(self):
        c = [0.2, 0.3, 0.1, 0.07]
        self.assertLessEqual(math.prod(1-x for x in c), math.exp(-sum(c)))

    def test_annular_summation(self):
        for a in range(1, 6):
            caps = [2**(-j*(a+1)) for j in range(1, 11)]
            weighted_balls = sum(2**(k*a)*sum(caps[k-1:]) for k in range(1, 11))
            weighted_annuli = sum(2**(j*a)*x for j, x in enumerate(caps, 1))
            self.assertLessEqual(weighted_annuli, weighted_balls)
            self.assertLessEqual(weighted_balls, weighted_annuli/(1-2**(-a)))


if __name__ == '__main__':
    unittest.main()
