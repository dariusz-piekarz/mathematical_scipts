"""Exact finite witness checks of resolvent and heat-flow identities."""
import unittest
from fractions import Fraction as Q
from math import exp,e
class AMM27(unittest.TestCase):
    def test_resolvent_identity(self):
        for k in range(10):
            for h in (Q(1,2),Q(1,3),Q(2)):
                f=Q(3);u=f/(1+h*k*k)
                self.assertEqual(u+h*k*k*u,f)
                self.assertLessEqual(abs(u),abs(f))
    def test_heat_semigroup(self):
        for k in range(8):
            for t,s in ((.1,.2),(.2,.3),(1,2)):
                self.assertAlmostEqual(exp(-t*k*k)*exp(-s*k*k),exp(-(t+s)*k*k))
    def test_euler(self):
        for k in (0,1,2):
            t=.2;n=20000
            self.assertAlmostEqual((1+t*k*k/n)**(-n),exp(-t*k*k),places=4)
    def test_energy_decay(self):
        for k in range(12):
            for t in (.1,.4,1):
                self.assertLessEqual(k*k*exp(-2*t*k*k),1/(2*e*t))
if __name__ == '__main__': unittest.main()
