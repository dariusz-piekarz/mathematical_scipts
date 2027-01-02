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

    def test_stronger_circle_variance_bound(self):
        for k in (1, 2, 5, 10):
            for t in (0.001, 0.1, 1):
                for i in range(25):
                    theta=2*math.pi*i/25
                    b=math.exp(-2*t*k*k)
                    lhs=2*t*k*k*b*math.sin(k*theta)**2
                    variance=(1+b*b*math.cos(2*k*theta))/2-b*math.cos(k*theta)**2
                    self.assertGreaterEqual(variance-lhs,-1e-12)

    def test_compression_gaussian_midpoint_exponent(self):
        for K in (0., .5, 3.):
            for b in (.1, 1., 5.):
                t0=min(.5,b/(2*K)) if K else .5
                def a(t): return .5*(1-t/t0)*(b-K*t*t0)
                for n in range(6):
                    for j in range(2**n):
                        r=j*t0/2**n;s=(j+1)*t0/2**n;t=(r+s)/2
                        self.assertGreaterEqual(a(t),-1e-14)
                        self.assertAlmostEqual(a(t),.5*(a(r)+a(s))-K*(s-r)**2/8,places=13)

    def test_entropy_mass_transfer_decreases(self):
        # Four equally weighted cells; transfer mass from two dense cells to
        # a bounded replacement on the remaining cells. This checks the sign
        # of the finite perturbation, not the general compactness argument.
        # q is the replacement of the initial mass on B, pointwise bounded
        # by C. Scale to preserve total mass in the discrete example.
        rho=[1.6,1.2,.8,.4];q=[.7,.7,.7,.7];C=.8
        self.assertAlmostEqual(sum(q),sum(rho[:2]))
        self.assertLessEqual(max(q),C)
        Ent=lambda vals:sum(v*math.log(v) if v>0 else 0 for v in vals)/4
        for lam in (.0001,.001,.01,.1):
            new=[v+lam*(w-(v if i<2 else 0)) for i,(v,w) in enumerate(zip(rho,q))]
            self.assertAlmostEqual(sum(new),sum(rho))
            self.assertLess(Ent(new),Ent(rho))

    def test_evi_quadratic_on_line(self):
        # F(x)=K*x*x/2, exact gradient flow x(t)=x0*exp(-Kt)
        for K in (-1.,0.,.3,2.):
            for t in (.1,1.):
                for x0,y in ((2.,-3.),(.5,.2),(-2.,-2.)):
                    x=x0*math.exp(-K*t);dx=-K*x
                    lhs=(x-y)*dx+K*(x-y)**2/2
                    rhs=K*(y*y-x*x)/2
                    self.assertAlmostEqual(lhs,rhs,places=9)
if __name__ == '__main__': unittest.main()
