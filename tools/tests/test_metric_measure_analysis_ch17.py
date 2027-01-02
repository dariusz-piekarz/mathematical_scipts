"""Finite witness checks for capacity estimates and truncation/supremum."""
import unittest
from fractions import Fraction as Q
from itertools import product
class AMM17(unittest.TestCase):
    def test_capacity_sup_bound(self):
        for a,b,c,d in product((Q(0),Q(1,2),Q(1)),repeat=4):
            self.assertLessEqual(abs(max(a,b)-max(c,d)),max(abs(a-c),abs(b-d)))
            self.assertLessEqual(max(a,b)**2,a*a+b*b)
    def test_cap_point_scaling(self):
        for n in range(2,7):
            for p in range(1,n):
                vals=[Q(1,2**k)**n+Q(1,2**k)**(n-p) for k in range(1,15)]
                self.assertTrue(all(x>y for x,y in zip(vals,vals[1:])))
                self.assertLess(vals[-1],Q(1,100))
    def test_critical_log_energy(self):
        for n in range(2,7):
            self.assertTrue(all(Q(1,j**(n-1))>Q(1,(j+1)**(n-1)) for j in range(1,20)))
    def test_positive_capacity_interval(self):
        for p in range(1,7):
            for a in range(11):
                x=Q(a,10);y=1-x
                self.assertGreaterEqual(x**p+y**p,Q(1,2**(p-1)))
if __name__ == '__main__': unittest.main()
