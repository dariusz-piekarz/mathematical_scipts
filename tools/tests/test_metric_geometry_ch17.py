"""Finite witness checks for cone and orbit metrics."""
import math
from itertools import product
import unittest

def dcone(a,b,L):
    r,x=a;s,y=b
    angle=min(math.pi,abs((x-y+L/2)%L-L/2))
    return math.sqrt((r-s)**2+4*r*s*math.sin(angle/2)**2)

class MetricGeometryCh17(unittest.TestCase):
    def test_cone_triangle_inequality(self):
        for L in (1,math.pi,2*math.pi,3*math.pi,7*math.pi):
            points=[(r,L*j/8) for r in (0,.5,2) for j in range(8)]
            for a,b,c in product(points,repeat=3):
                self.assertLessEqual(dcone(a,c,L),dcone(a,b,L)+dcone(b,c,L)+1e-10)
    def test_three_angle_obstruction(self):
        for L in (2*math.pi+.01,3*math.pi,8*math.pi):
            A=min(math.pi,L/3)
            self.assertGreater(3*A,2*math.pi)
            self.assertAlmostEqual(dcone((1,0),(1,L/3),L),2*math.sin(A/2))
    def test_radial_circle_lengths(self):
        for L in (1,2*math.pi,3*math.pi):
            for r in (.5,1,3):
                n=2000
                actual=sum(dcone((r,L*j/n),(r,L*(j+1)/n),L) for j in range(n))
                self.assertLess(abs(actual-r*L),r*L*.00001)
    def test_reflection_quotient(self):
        for u,v,t,s in product((-2,-1,0,1,3),repeat=4):
            actual=min((u-v)**2+(t-s)**2,(u-v)**2+(t+s)**2)
            self.assertEqual(actual,(u-v)**2+(abs(t)-abs(s))**2)

if __name__=='__main__':unittest.main()
