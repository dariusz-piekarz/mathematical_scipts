"""Finite witness checks for point-gluing and link cycle thresholds."""
from fractions import Fraction as Q
from itertools import product
import math
import unittest

def d(a,b):
    if a[0]==b[0]:return abs(a[1]-b[1])
    return a[1]+b[1]

class MetricGeometryCh16(unittest.TestCase):
    def test_tripod_metric(self):
        points=[(i,Q(j,4)) for i in range(3) for j in range(5)]
        for a,b,c in product(points,repeat=3):
            self.assertLessEqual(d(a,b),d(a,c)+d(c,b))

    def test_tripod_cn(self):
        points=[(i,Q(j,4)) for i in range(3) for j in range(5)]
        for a,b,z,t in product(points,points,points,(Q(0),Q(1,4),Q(1,2),Q(1))):
            L=d(a,b)
            if a[0]==b[0]: p=(a[0],(1-t)*a[1]+t*b[1])
            elif t*L<=a[1]:p=(a[0],a[1]-t*L)
            else:p=(b[0],t*L-a[1])
            self.assertLessEqual(d(z,p)**2,(1-t)*d(z,a)**2+t*d(z,b)**2-t*(1-t)*L*L)

    def test_link_equiangular_threshold(self):
        for m in range(3,10):
            self.assertEqual(m*math.pi/3>=2*math.pi-1e-12,m>=6)

if __name__=='__main__':unittest.main()
