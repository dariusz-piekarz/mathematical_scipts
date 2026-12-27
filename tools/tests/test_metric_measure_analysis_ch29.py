"""Finite witness checks of the metric and variational model examples."""
import unittest
from fractions import Fraction as Q
import math
class AMM29(unittest.TestCase):
    def test_disappearing_mass(self):
        for n in (2,4,10,100):
            mu0,mu1=1-Q(1,n),Q(1,n)
            self.assertEqual(mu0+mu1,1)
            self.assertEqual((mu0+mu1)/mu1,n)
    def test_rectangle_distortion(self):
        for n in (2,5,20):
            for i in range(11):
                a=i/10
                self.assertLessEqual(math.hypot(a,1/n)-a,1/n+1e-14)
    def test_transverse_oscillations(self):
        for n in (2,5,100):
            y=[(j+.5)/(64*n) for j in range(64)]
            u=[math.cos(2*math.pi*n*t) for t in y]
            self.assertAlmostEqual(sum(u)/64,0.)
            self.assertAlmostEqual(sum(x*x for x in u)/64,.5)
    def test_uniform_euler_approximation_samples(self):
        for s in (0,.1,1,5,20,100):
            errs=[abs((1+s/k)**(-k)-math.exp(-s)) for k in (8,64,512,4096)]
            self.assertTrue(all(b<=a+1e-13 for a,b in zip(errs,errs[1:])))
            self.assertLess(errs[-1],1e-4)
    def test_quadratic_slope_proximal_bound(self):
        for k in (-2., -.5, 0., 1., 3.):
            for tau in (.01,.05,.1):
                for x in (-2.,.25,4.):
                    y=x/(1+tau*k)
                    slope_x=abs(k*x)
                    self.assertAlmostEqual(abs(y-x)/tau,slope_x/(1+tau*k),places=11)

    def test_entropy_midpoint_hellinger(self):
        ent=lambda x: x*math.log(x) if x>0 else 0.
        for r in (0.,.01,.5,1.,5.,100.):
            for s in (0.,.02,.7,1.,7.,100.):
                gap=(ent(r)+ent(s))/2-ent((r+s)/2)
                self.assertGreaterEqual(gap+2e-12,(math.sqrt(r)-math.sqrt(s))**2/4)

    def test_second_moment_defect(self):
        for n in (10,100,1000,10000):
            w=1/n**2
            for y in (-2.,0.,3.):
                cost=(1-w)*y*y+w*(n-y)**2
                self.assertAlmostEqual(cost-y*y,1-2*y/n,places=10)

    def test_growth_penalty(self):
        for a in (.5,1.,2.):
            tau=1/(16*a)
            for x in (-100.,-1.,0.,3.,100.):
                for y in (-50.,0.,5.):
                    c=(x-y)**2/(2*tau)-a*x*x+2*a*y*y
                    self.assertGreaterEqual(c+1e-10,(1/(2*tau)-2*a)*(x-y)**2)

    def test_pmgh_outer_mass_must_be_cut_off(self):
        # Uncontrolled maps outside the metric approximation may bring mass
        # artificially back to the base point.
        for n in (3,10,100):
            xs=[0,n*n]
            masses=[Q(1),Q(1)]
            F=lambda _: 0
            self.assertEqual(sum(m for x,m in zip(xs,masses) if abs(x)<n and F(x)==0),1)
            self.assertEqual(sum(m for x,m in zip(xs,masses) if F(x)==0),2)
if __name__ == '__main__': unittest.main()
