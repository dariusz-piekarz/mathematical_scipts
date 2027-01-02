"""Cubic model certificates, negative curvature, and convex majorization."""
from fractions import Fraction as F
import itertools, math, unittest

class NonconvexMethods(unittest.TestCase):
    def test_taylor_remainders(self):
        # x^3 with Hessian Lipschitz constant 6.
        for x,s in itertools.product((F(-2),F(0),F(3,2)),(F(-1,4),F(0),F(1,2))):
            self.assertEqual(3*(x+s)**2-3*x*x-6*x*s,3*s*s)
            self.assertEqual((x+s)**3-x**3-3*x*x*s-3*x*s*s,s**3)

    def test_negative_curvature_step(self):
        # f=-gamma*x^2/2 + L*x^3/6, gradient 0 at 0.
        for gamma,L in itertools.product((F(1,3),F(2)),(F(1),F(3))):
            t=2*gamma/L
            self.assertEqual(-gamma*t*t/2+L*t**3/6,-2*gamma**3/(3*L*L))

    def test_cubic_model_identity(self):
        # In R, choose global optimizer via certificate.
        for r,sigma,w in itertools.product((F(0),F(1,2),F(2)),(F(1),F(3)),(F(0),F(1),F(4))):
            H=w-sigma*r;g=-w*r
            m=lambda s:g*s+H*s*s/2+sigma*abs(s)**3/3
            self.assertLessEqual(m(r),-sigma*r**3/6)
            for s in (F(-3),F(-1,4),F(0),F(1),F(2),r):
                t=abs(s)
                rhs=w*(s-r)**2/2+sigma*(t-r)**2*(2*t+r)/6
                self.assertEqual(m(s)-m(r),rhs)
                self.assertGreaterEqual(rhs,0)

    def test_cubic_step_quadratic(self):
        # f=x^2/2, L2 upper bound 1, sigma=1.
        for x in (-5.,-1.,0.,.1,3.):
            r=(math.sqrt(1+4*abs(x))-1)/2
            s=-math.copysign(r,x);y=x+s
            self.assertAlmostEqual(x+s+r*s,0)
            self.assertGreaterEqual(x*x/2-y*y/2+1e-12,r**3/6)
            self.assertLessEqual(abs(y),1.5*r*r+1e-12)

    def test_dc_descent(self):
        f=lambda x:(x*x-1)**2
        for x in (-2.,-.3,0.,.2,1.5):
            lo,hi=-5.,5.
            for _ in range(90):
                z=(lo+hi)/2
                if 4*z**3+2*z<6*x:lo=z
                else:hi=z
            z=(lo+hi)/2
            self.assertAlmostEqual(4*z**3+2*z,6*x)
            self.assertGreaterEqual(f(x)-f(z)+1e-12,(z-x)**2)

    def test_nonminimum_and_other_local_minimum(self):
        self.assertLess(F(-1,10)**3+F(-1,10)**4,0)
        f=lambda x:(x*x-1)**2+x**3/F(3)-x
        self.assertGreater(8-2,0)
        self.assertGreater(f(F(-1)),f(F(1)))

if __name__=="__main__":
    unittest.main()
