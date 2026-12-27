"""Finite witness checks for norm comparison ingredients and pairing."""
import unittest
from fractions import Fraction as Q
from itertools import product
class AMM14(unittest.TestCase):
    def test_pairing_dual_norm(self):
        for a,b,v,w in product(range(-3,4),repeat=4):
            self.assertLessEqual(abs(a*v+b*w),(abs(a)+abs(b))*max(abs(v),abs(w)))
    def test_summable_tails(self):
        for j in range(1,12):
            self.assertLess(sum(Q(1,2**m) for m in range(j,60)),Q(1,2**(j-1)))
    def test_interval_minimal_gradient_average(self):
        for a,b in product([Q(i,10) for i in range(11)],repeat=2):
            if a<b:
                self.assertEqual((b*b-a*a)/(b-a),a+b)
                self.assertGreaterEqual(a+b,2*a)
                self.assertLessEqual(a+b,2*b)
    def test_quadratic_integral(self):
        for n in (10,40,120):
            lower=sum(Q(4*i*i,n**3) for i in range(n))
            upper=sum(Q(4*i*i,n**3) for i in range(1,n+1))
            self.assertLess(lower,Q(4,3))
            self.assertGreater(upper,Q(4,3))
if __name__=='__main__':unittest.main()
