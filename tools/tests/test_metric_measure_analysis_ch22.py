"""Exact finite witness checks for Harnack oscillation and affine example."""
import unittest
from fractions import Fraction as Q
from itertools import product
class AMM22(unittest.TestCase):
    def test_harnack_contraction(self):
        for H in range(1,7):
            for m,a,b,M in product(range(7),repeat=4):
                if m<=a<=b<=M and b-m<=H*(a-m) and M-a<=H*(M-b):
                    self.assertLessEqual((H+1)*(b-a),(H-1)*(M-m))
                    self.assertLessEqual(Q(b-a),Q(H-1,H+1)*(M-m))
    def test_affine_harnack(self):
        for a,b in product(range(1,50),range(-8,9)):
            if a>=6*abs(b):
                self.assertLessEqual(Q(a+abs(b),a-abs(b)),Q(7,5))
    def test_decay_geometric(self):
        theta=Q(2,3)
        for j in range(1,10):
            self.assertLess(theta**j,theta**(j-1))
    def test_clipping(self):
        for a,b in product(range(-4,5),repeat=2):
            clip=lambda t: max(-1,min(t,2))
            self.assertLessEqual(abs(clip(a)-clip(b)),abs(a-b))
    def test_shortcut_metric_and_disconnected_ball(self):
        def d(x,y):return min(abs(x-y),abs(x)+1+abs(y-100),abs(x-100)+1+abs(y))
        pts=(-20,-12,-2,0,1,2,12,50,89,99,100,101,111,120)
        for x,y,z in product(pts,repeat=3):
            self.assertLessEqual(d(x,y),d(x,z)+d(z,y))
            self.assertLessEqual(Q(abs(x-y),100),d(x,y))
            self.assertLessEqual(d(x,y),abs(x-y))
        self.assertTrue(d(0,0)<2 and d(0,100)<2)
        self.assertFalse(d(0,50)<12)
    def test_level_growth_sum(self):
        for n in range(1,10):
            h=[Q(1,2**j) for j in range(n+1)]
            for i in range(n):self.assertEqual(h[i]-h[i+1],h[i]/2)
    def test_weighted_sup_bounds(self):
        import math
        for gamma in (1,2,4,10,100,1000):
            t=1/(4*(gamma+1));self.assertLess((1-t)**(-gamma),math.e)
        for lam in (1,2,4,10):
            self.assertLess(2+24*lam,32*lam)
    def test_growth_iterations(self):
        import math
        for rho in (.001,.01,.1,.2):
            for kappa in (.01,.1,.4,.5):
                j=math.ceil(math.log2(3/rho));gamma=max(1,-math.log2(kappa))
                self.assertGreaterEqual(2**j*rho,3)
                self.assertLess(2**j*rho,6)
                self.assertGreaterEqual(kappa**j+1e-14,(rho/6)**gamma)
if __name__ == '__main__': unittest.main()
