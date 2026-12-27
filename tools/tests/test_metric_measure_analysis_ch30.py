"""Finite witness checks of the tangent normalization and scaling models."""
from fractions import Fraction as Q
import math
import unittest

class AMM30(unittest.TestCase):
    def test_ray_normalization(self):
        for N in (2,3,4,7):
            for r in (Q(1,2),Q(1,3),Q(2)):
                a=r**N/N-r**N/(N+1)
                self.assertEqual(a,r**N/(N*(N+1)))
                self.assertEqual(r**N/a,N*(N+1))
    def test_euclidean_normalization(self):
        for k in range(1,8):
            w=math.pi**(k/2)/math.gamma(k/2+1)
            c=(k+1)/w
            self.assertAlmostEqual(c*w/(k+1),1)
    def test_busemann_model(self):
        for z,s in ((3,2),(4,-3),(0,5)):
            for t in (10,100,10000):
                b=t-math.hypot(z,s-t)
                bn=t-math.hypot(z,s+t)
                self.assertLessEqual(b+bn,1e-10)
            self.assertAlmostEqual(b,s,delta=.01)
    def test_energy_rescale(self):
        for b in (Q(2),Q(1,3)):
            for c in (Q(1,2),Q(3)):
                for slope in (Q(0),Q(3,4),Q(5)):
                    self.assertEqual(c*(slope/b)**2/2,c/b**2*slope**2/2)
if __name__ == '__main__': unittest.main()
