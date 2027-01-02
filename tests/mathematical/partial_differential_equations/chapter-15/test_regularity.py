"""Finite algebraic checks; the analytical proof is reviewed separately."""
import math
import unittest
from fractions import Fraction as Q


class RegularityChecks(unittest.TestCase):
    def test_tangential_difference_product(self):
        for x in (Q(1, 5), Q(3, 7)):
            for h in (Q(1, 9), Q(-1, 11)):
                a = lambda t: 2 + t*t
                z = lambda t: 3*t*t - t
                diff = lambda g: (g(x+h)-g(x))/h
                self.assertEqual(diff(lambda t: a(t)*z(t)),
                                 a(x)*diff(z)+diff(a)*z(x+h))

    def test_neumann_polynomial_flux(self):
        # u=x^2/2-x^4/4 on (-1,1); u'=0 at both endpoints.
        g = lambda x: x-x**3
        self.assertEqual(g(Q(-1)), 0)
        self.assertEqual(g(Q(1)), 0)
        # f=-1+3x^2, hence integral f=0.
        primitive = lambda x: -x+x**3
        self.assertEqual(primitive(Q(1))-primitive(Q(-1)), 0)

    def test_normal_flux_recovery(self):
        # constant B=[[2,1],[1,3]], v=x^2+xy+2y^2.
        # q_1=5x+6y, q_2=5x+13y; div q=18.
        # f=-18; recover v_yy from q_2 and tangential derivative.
        dx_q1, f, dxdy_v, b21, b22 = 5, -18, 1, 1, 3
        self.assertEqual(Q(-f-dx_q1-b21*dxdy_v, b22), 4)

    def test_concave_corner_exponents(self):
        beta = Q(2, 3)
        self.assertGreater(2*beta-1, -1)  # energy
        self.assertLess(2*beta-3, -1)     # second derivatives
        self.assertEqual(beta*(beta-1), Q(-2, 9))


if __name__ == '__main__':
    unittest.main()
