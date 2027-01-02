"""Finite witness checks of the Hajlasz pointwise estimates."""
import unittest
from itertools import product
class AMM09(unittest.TestCase):
    def test_dyadic_level_constant(self):
        for j in range(-10,11):
            for r in (.51,.6,.75,1):
                g=2**j*r
                self.assertLessEqual(2**(j+1),4*g+1e-12)
    def test_mcshane_extension_grid(self):
        E=(-2,0,3);u=lambda x:2*x+1;L=2
        ext=lambda x:min(u(y)+L*abs(x-y) for y in E)
        for x in E:self.assertEqual(ext(x),u(x))
        for x,y in product(range(-6,7),repeat=2):
            self.assertLessEqual(abs(ext(x)-ext(y)),L*abs(x-y))
    def test_snowflake_lower_bound(self):
        for t,a,p in product((.001,.01,.1,.4),(.5,.75),(2,3,4)):
            H=(2*t)**(-a)
            for s in (0,.25,.5,.75,1):
                g1,g2=s*H,(1-s)*H
                self.assertGreaterEqual(g1**p+g2**p+1e-8,2**(1-p-a*p)*t**(-a*p))
if __name__=='__main__':unittest.main()
