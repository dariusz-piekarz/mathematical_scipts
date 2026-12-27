"""Finite witness checks for entropy and curvature-dimension estimates."""
import unittest
from math import log, sin, sinh
from fractions import Fraction as Q
class AMM25(unittest.TestCase):
    def test_entropy_jensen(self):
        for a,b in ((1,4),(2,9),(.25,2)):
            for t in (0,.25,.5,.75,1):
                self.assertLessEqual(-log((1-t)*a+t*b),(1-t)*-log(a)+t*-log(b)+1e-12)
    def test_renyi_convexity(self):
        for a,b in ((1,4),(2,9),(.25,2)):
            for N in (2,3,7):
                for t in (0,.25,.5,.75,1):
                    self.assertLessEqual(-((1-t)*a+t*b)**(1/N),-(1-t)*a**(1/N)-t*b**(1/N)+1e-12)
    def test_distortion_asymptotic(self):
        for K in (-2,2):
            t=.3;theta=1;N=10000
            z=theta*(abs(K)/(N-1))**.5
            s=sin if K>0 else sinh
            tau=t**(1/N)*(s(t*z)/s(z))**(1-1/N)
            self.assertAlmostEqual(N*(tau-t), t*K*(1-t*t)*theta**2/6,places=4)
    def test_bishop_gromov_zero(self):
        for n in range(1,5):
            for r in range(1,5):
                R=r+4
                self.assertEqual(Q(r**n,R**n),Q(r,R)**n)
if __name__ == '__main__': unittest.main()
