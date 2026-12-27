"""Finite witness checks for upper gradient calculus."""
import math
import unittest
from itertools import product
class AMM06(unittest.TestCase):
    def test_linear_upper_gradient(self):
        for a,b,x,y in product((-3,-1,0,2),(1,3),(-2,0,1),(-1,1,4)):
            self.assertAlmostEqual(abs((a*x+b)-(a*y+b)),abs(a)*abs(x-y))
    def test_chain_lipschitz(self):
        for x,y in product(range(-4,5),repeat=2):
            phi=lambda t:max(-1,min(1,t))
            self.assertLessEqual(abs(phi(x)-phi(y)),abs(x-y))
    def test_point_change(self):
        self.assertEqual(abs(int(0==0)-int(1==0)),1)
        for p in (1,1.5,2,4): self.assertEqual(1**p,1)
    def test_slope_quadratic_local(self):
        for x in (-2,-1,0,1,3):
            for h in (.1,.01,.001):
                slope=abs((x+h)**2-x*x)/h
                self.assertLessEqual(abs(slope-2*abs(x)),h+1e-10)
if __name__=='__main__':unittest.main()
