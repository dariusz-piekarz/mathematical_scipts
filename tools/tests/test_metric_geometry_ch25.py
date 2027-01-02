"""Finite witness checks for Busemann approximations."""
import math
from itertools import product
import unittest

class MetricGeometryCh25(unittest.TestCase):
    def test_euclidean_busemann_error(self):
        for x,y,s in product((-3,-1,0,2),(-2,0,1.5),(1,4,20,100)):
            u=math.hypot(x-s,y)-s
            b=-x
            self.assertGreaterEqual(u-b,-1e-12)
            self.assertLessEqual(u-b,(x*x+y*y)/(2*s)+1e-12)
    def test_tree_busemann(self):
        for h,a,t in product((0,.5,2),(0,.2,3),(5,10,30)):
            d=a+t-h
            self.assertAlmostEqual(d-t,a-h)
    def test_normalized_distance_injective_on_line(self):
        pts=range(-4,5)
        for a,b in product(pts,repeat=2):
            equal=all(abs(x-a)-abs(a)==abs(x-b)-abs(b) for x in pts)
            self.assertEqual(equal,a==b)

if __name__=='__main__':unittest.main()
