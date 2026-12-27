"""Finite algebraic checks; the complete analytical arguments are in the chapter."""
from fractions import Fraction as Q
import unittest


class RegularityChecks(unittest.TestCase):
    def test_sobolev_exponents_reach_target(self):
        for d in (2, 3, 5, 11, 40):
            for target in (Q(3), Q(17), Q(101)):
                p = Q(2)
                for _ in range(d):
                    if p >= target:
                        break
                    p = target if p >= d else min(target, d*p/(d-p))
                self.assertEqual(p, target)

    def test_contraction_geometric_sum(self):
        for k in (Q(1, 2), Q(-1, 3), Q(1, 5)):
            g = Q(3, 7)
            h = sum(k**i*g for i in range(20))
            self.assertEqual(g+k*h-h, k**20*g)
            self.assertLessEqual(abs(h), 2*abs(g))

    def test_shear_preserves_plane_and_frozen_matrix(self):
        # T = [[3,2],[0,2]], T T^T=[[13,4],[4,4]]
        a, b, c = Q(13), Q(4), Q(4)
        schur = a-b*b/c
        self.assertEqual(schur, 9)
        self.assertEqual(Q(3)**2+Q(2)**2, a)
        self.assertEqual(Q(2)*Q(2), b)
        self.assertEqual(Q(2)**2, c)

    def test_odd_reflection_contraction(self):
        # H(D²w) for w=x t + t³: H=[[0,1],[1,6t]]
        # H of -w(x,-t) has the sign pattern -R H R.
        H = [[Q(3), Q(5)], [Q(5), Q(7)]]
        D = [[Q(4), Q(2)], [Q(2), Q(6)]]
        r = (1, -1)
        refH = [[-r[i]*r[j]*H[i][j] for j in range(2)] for i in range(2)]
        refD = [[r[i]*r[j]*D[i][j] for j in range(2)] for i in range(2)]
        self.assertEqual(sum(refD[i][j]*refH[i][j] for i in range(2) for j in range(2)),
                         -sum(D[i][j]*H[i][j] for i in range(2) for j in range(2)))

    def test_diagonal_cancellation(self):
        for d in (2, 3, 5):
            self.assertEqual(sum(d*Q(1,d)-1 for _ in range(d)), 0)

    def test_low_p_adjoint_exponent(self):
        for p in (Q(6, 5), Q(3, 2), Q(9, 5)):
            adjoint = p/(p-1)
            self.assertGreater(adjoint, 2)
            self.assertEqual(1/p+1/adjoint, 1)

    def test_dirichlet_one_dimensional_flux(self):
        # A=1 and f=2 on (0,1), hence F=2x and c=1.
        u = lambda x: x-x*x
        self.assertEqual(u(Q(0)), 0)
        self.assertEqual(u(Q(1)), 0)
        h = Q(1, 8)
        self.assertEqual(-(u(Q(1, 2)+h)-2*u(Q(1, 2))+u(Q(1, 2)-h))/h**2, 2)

    def test_boundary_hessian_lift_constant(self):
        # Q(x,t)=t²h/2 when boundary datum h is constant.
        h = Q(9, 7)
        for t in (Q(1, 2), Q(1, 5)):
            q = lambda t: t*t*h/2
            step = Q(1, 13)
            self.assertEqual((q(t+step)-2*q(t)+q(t-step))/step**2, h)
        self.assertEqual(q(0), 0)


if __name__ == '__main__':
    unittest.main()
