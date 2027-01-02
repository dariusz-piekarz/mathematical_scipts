"""Finite witness checks for Whitney radii and partition."""
import math
from itertools import product
import unittest
def rho(x): return min(1,x,1-x)/20
class AMM03(unittest.TestCase):
    def test_radius_lipschitz(self):
        for x,y in product([i/100 for i in range(1,100)],repeat=2):
            self.assertLessEqual(abs(rho(x)-rho(y)),abs(x-y)/20+1e-14)
            if abs(x-y)<10*(rho(x)+rho(y)):
                self.assertLess(rho(x),3*rho(y)+1e-14)
                self.assertLess(rho(y),3*rho(x)+1e-14)
    def test_dyadic_disjoint(self):
        centers=[2**(-k) for k in range(1,15)]
        for i,x in enumerate(centers):
            for y in centers[i+1:]:
                self.assertGreater(abs(x-y),rho(x)+rho(y))
    def test_local_partition(self):
        r=.02; centers=(.45,.5,.55)
        def weights(x):
            p=[max(0,6-abs(x-c)/r) for c in centers]
            return [z/sum(p) for z in p]
        for x in (.47,.49,.5,.51,.53):
            w=weights(x); self.assertAlmostEqual(sum(w),1)
            self.assertTrue(all(0<=z<=1 for z in w))
        for x,y in product((.47,.49,.5,.51,.53),repeat=2):
            for a,b in zip(weights(x),weights(y)):
                self.assertLessEqual(abs(a-b),(1+36*3)*abs(x-y)/r+1e-12)
if __name__=='__main__':unittest.main()
