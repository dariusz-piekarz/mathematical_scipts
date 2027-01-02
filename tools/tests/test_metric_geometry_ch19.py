"""Finite witness checks for pointed compactness constructions."""
from itertools import product
from fractions import Fraction as Q
import unittest

class MetricGeometryCh19(unittest.TestCase):
    def test_ball_restriction_distortion(self):
        for c,r in product((Q(1,2),Q(1),Q(3,2)),(Q(1),Q(2))):
            points=[Q(i,4) for i in range(-16,17)]
            delta=max(abs(abs(x-y)-abs(c*x-c*y)) for x,y in product(points,repeat=2))
            def trim(x):return max(-r,min(r,x))
            R=[]
            for x in points:
                if abs(x)<=r:R.append((x,trim(c*x)))
                if abs(c*x)<=r:R.append((trim(x),c*x))
            self.assertLessEqual(max(abs(abs(a-c1)-abs(b-d)) for (a,b),(c1,d) in product(R,repeat=2)),3*delta)
    def test_pointed_interval_limits(self):
        for n,R in product(range(1,12),range(1,12)):
            if n>=R:self.assertEqual((max(-n,-R),min(n,R)),(-R,R))
    def test_finite_grid_correspondence(self):
        p=[Q(0),Q(1),Q(3)];q=[Q(0),Q(11,10),Q(29,10)]
        R=list(zip(p,q))+[(Q(1),Q(11,10))]
        dis=max(abs(abs(a-c)-abs(b-d)) for (a,b),(c,d) in product(R,repeat=2))
        self.assertEqual(dis,Q(1,5))

if __name__=='__main__':unittest.main()
