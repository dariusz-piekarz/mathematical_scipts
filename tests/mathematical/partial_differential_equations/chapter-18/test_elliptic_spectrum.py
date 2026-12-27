"""Finite models, not verification of the analytical proofs."""
import itertools
import math
import unittest
from fractions import Fraction as Q


class SpectralChecks(unittest.TestCase):
    def test_cube_mod_counts(self):
        for d in (1, 2, 3):
            for r in (3, 5, 8):
                nd = sum(sum(i*i for i in n) <= r*r for n in itertools.product(range(1,r+1),repeat=d))
                nn = sum(sum(i*i for i in n) <= r*r for n in itertools.product(range(r+1),repeat=d))
                self.assertLessEqual(nd, nn)
                self.assertLessEqual(nn-nd, d*(r+1)**(d-1))

    def test_riesz_sum_difference_bounds(self):
        vals = [1, 2, 2, 5, 8, 8, 12]
        R = lambda x: sum(max(Q(0),x-v) for v in vals)
        for t in (Q(2), Q(5), Q(8)):
            h = Q(1,2)
            n = sum(v<=t for v in vals)
            self.assertLessEqual((R(t)-R(t-h))/h,n)
            self.assertLessEqual(n,(R(t+h)-R(t))/h)

    def test_berezin_radial_coefficient(self):
        for d in range(1,10):
            self.assertEqual(Q(1)-Q(d,d+2),Q(1,1+Q(d,2)))

    def test_ims_energy_identity(self):
        # chi=(3/5,4/5), chi'=(4/5,-3/5); chi⋅chi'=0.
        chi = (Q(3,5),Q(4,5))
        dchi = (Q(4,5),Q(-3,5))
        for u,du in ((Q(7,3),Q(-1,4)),(Q(0),Q(2))):
            A=Q(5,2)
            self.assertEqual(sum(A*(c*du+dc*u)**2 for c,dc in zip(chi,dchi)),
                             A*du*du+A*u*u*sum(dc*dc for dc in dchi))

    def test_constant_matrix_volume_scale(self):
        # The determinant factor for diag(4,9) is 1/6.
        self.assertEqual(Q(1,math.isqrt(4*9)),Q(1,6))

    def test_ball_eigenvalue_scaling(self):
        for d in (1,2,4):
            a=2
            volume_ratio=a**d
            self.assertAlmostEqual(volume_ratio**(-2/d),a**-2)

    def test_simple_hf_branch(self):
        # Diagonal and isolated first value with slope 3.
        for t in (Q(-1,10), Q(0), Q(1,10)):
            vals = (Q(1)+3*t,Q(4)-t)
            self.assertLess(vals[0],vals[1])
            h=Q(1,100)
            self.assertEqual(((1+3*(t+h))-(1+3*t))/h,3)


if __name__ == '__main__':
    unittest.main()
