"""Finite witness checks of the dyadic Sobolev and Morrey estimates."""
import unittest
from fractions import Fraction
from math import ceil, log2

class AMM15(unittest.TestCase):
    def test_lower_volume(self):
        for d in (1, 2, 3, 5):
            for r in (1, .9, .5, .15, .001):
                k = ceil(log2(2/r))
                self.assertGreaterEqual(2**(-d*k),2**(-2*d)*r**d)
    def test_dyadic_split(self):
        for p,Q in ((1,2),(2,3),(3,5),(4,5)):
            for H,L in ((1,2),(2,3),(.25,10),(10,1000)):
                a = Q/p-1
                s = sum(2**(-j)*min(L,2**(j*Q/p)*H) for j in range(100))
                self.assertLessEqual(s,(1/(1-2**(-a))+2)*H**(p/Q)*L**(1-p/Q))
    def test_distribution_exponents(self):
        for p,Q in ((1,2),(2,3),(3,7),(4,5)):
            star=Fraction(p*Q,Q-p)
            self.assertEqual(p+Fraction(p,Q)*star,star)
            self.assertEqual(Fraction(1,p)-Fraction(1,Q),1/star)
    def test_truncation_layers(self):
        for a in range(-10,11):
            v=max(0,Fraction(a,3))
            for j in range(-4,5):
                h=Fraction(2)**j
                w=min(max(v-h,0),h)
                self.assertTrue(0<=w<=h)
                if v>=2*h: self.assertEqual(w,h)
            if v>0: self.assertEqual(sum(Fraction(2)**(j+1)<v<=Fraction(2)**(j+2) for j in range(-12,10)),1)

if __name__ == '__main__': unittest.main()
