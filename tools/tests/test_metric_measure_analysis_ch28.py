"""Finite witness checks of the curvature heat estimates (not proofs)."""
import math
import unittest

class AMM28(unittest.TestCase):
    def test_circle_gradient_estimate(self):
        for k in (1, 2, 5, 10):
            for t in (0.001, 0.1, 1):
                for i in range(25):
                    theta=2*math.pi*i/25
                    b=math.exp(-2*t*k*k)
                    lhs=k*k*b*math.sin(k*theta)**2
                    rhs=k*k/2*(1-b*b*math.cos(2*k*theta))
                    self.assertGreaterEqual(rhs-lhs,-1e-12)

    def test_regularization_bound(self):
        for k in (1, 2, 3, 10):
            for t in (.001,.1,1):
                self.assertLessEqual(k*math.exp(-t*k*k),1/math.sqrt(2*t))

    def test_I_coefficient(self):
        for a in (-2.,-.1,0.,.1,2.):
            for t in (.01,.2,1.):
                x=t if a==0 else math.expm1(a*t)/a
                self.assertGreater(x,0.)
                y=(math.exp(a*t)-1)/a if a else t
                self.assertAlmostEqual(x,y,places=12)

    def test_energy_decay_mode(self):
        for K in (.01,1.,2.):
            for lam in (K,2*K,10*K):
                for t in (.01,1.,2.):
                    self.assertLessEqual(math.exp(-2*lam*t),math.exp(-2*K*t))
                    self.assertLessEqual(1/lam,1/K)
if __name__ == '__main__': unittest.main()
