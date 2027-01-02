"""Finite witness checks for local covers and Cantor separation."""
import math
from fractions import Fraction as Q
from itertools import product
import unittest

class MetricGeometryCh22(unittest.TestCase):
    def test_doubling_iteration(self):
        for K,R,r in product((1,2,3,8),(1,3,4),(.05,.2,.9)):
            self.assertLessEqual(K**math.ceil(math.log2(R/r)),K*(R/r)**math.log2(K)+1e-8)
    def test_cantor_level_separation(self):
        pts=[Q(0)]
        for k in range(1,8):
            pts=pts+[p+Q(2,3**k) for p in pts]
            pts.sort()
            assert len(pts)==2**k
            self.assertGreaterEqual(min(b-a for a,b in zip(pts,pts[1:])),Q(1,3**k))
    def test_snowflake_metric(self):
        for a,b,p in product((0,.1,1,3),(0,.2,2,5),(.25,.5,.75,1)):
            self.assertLessEqual((a+b)**p,a**p+b**p+1e-12)

if __name__=='__main__':unittest.main()
