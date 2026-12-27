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
if __name__ == '__main__': unittest.main()
