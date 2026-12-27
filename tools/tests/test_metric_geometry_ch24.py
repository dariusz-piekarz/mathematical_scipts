"""Finite witness checks for Gromov products."""
from fractions import Fraction as Q
from itertools import product
import unittest

class MetricGeometryCh24(unittest.TestCase):
    def test_fourpoint_product_equivalence(self):
        points=list(range(4))
        for x,y,z,o in product(points,repeat=4):
            P=lambda x,y:Q(abs(x-o)+abs(y-o)-abs(x-y),2)
            prod_error=min(P(x,y),P(y,z))-P(x,z)
            four_error=abs(x-z)+abs(y-o)-max(abs(x-y)+abs(z-o),abs(x-o)+abs(y-z))
            self.assertEqual(2*prod_error,four_error)
            self.assertLessEqual(prod_error,0)
    def test_basepoint_change(self):
        for x,y,o,p in product(range(-3,4),repeat=4):
            P=lambda o:Q(abs(x-o)+abs(y-o)-abs(x-y),2)
            self.assertLessEqual(abs(P(o)-P(p)),abs(o-p))
    def test_ray_products(self):
        for n,m in product(range(20),repeat=2):
            self.assertEqual(Q(n+m-abs(n-m),2),min(n,m))

if __name__=='__main__':unittest.main()
