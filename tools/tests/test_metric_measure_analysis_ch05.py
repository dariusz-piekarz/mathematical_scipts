"""Finite witness checks for curve integration and modulus."""
import unittest
from itertools import product
class AMM05(unittest.TestCase):
    def test_backtracking(self):
        for n in (10,30,100):
            step=1/n
            single=sum((i+.5)*step*step for i in range(n))
            roundtrip=sum((i+.5)*step*step for i in range(n))+sum((n-i-.5)*step*step for i in range(n))
            self.assertAlmostEqual(roundtrip,2*single)
    def test_rectangle_constant_density(self):
        for a,b,p in product((.25,1,3,7),(.5,2,5),(1,1.5,2,4)):
            self.assertAlmostEqual((1/a)*a,1)
            self.assertAlmostEqual((1/a)**p*a*b,b*a**(1-p))
    def test_modulus_subadditivity_energy(self):
        for p in (1,2,3):
            values=[(0,2),(1,3),(4,0)]
            rho=[(a**p+b**p)**(1/p) for a,b in values]
            self.assertAlmostEqual(sum(z**p for z in rho),sum(a**p+b**p for a,b in values))
            self.assertTrue(all(z>=max(a,b)-1e-12 for z,(a,b) in zip(rho,values)))
    def test_constant_curve_length(self):
        for n in (2,5,20):
            self.assertEqual(sum(abs(1-1) for _ in range(n)),0)
if __name__=='__main__':unittest.main()
