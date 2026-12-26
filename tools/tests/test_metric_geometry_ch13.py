"""Finite witness checks for CBB(0) comparisons."""
import math
from itertools import product
import unittest

def circle(x,y):
    d=abs(x-y)%24
    return min(d,24-d)

def angle(a,b,c):
    return math.acos(max(-1,min(1,(a*a+b*b-c*c)/(2*a*b))))

class MetricGeometryCh13(unittest.TestCase):
    def test_circle_four_point(self):
        for x,y,z in product(range(1,24),repeat=3):
            edges=(x,y,z)
            total=sum(angle(circle(0,a),circle(0,b),circle(a,b))
                      for a,b in zip(edges,edges[1:]+edges[:1]))
            self.assertLessEqual(total,2*math.pi+1e-10)

    def test_tripod_angles(self):
        for r in (.01,.1,.25,1):
            self.assertAlmostEqual(3*angle(r,r,2*r),3*math.pi)

    def test_circle_vertex_side(self):
        for z,y in product(range(24),range(13)):
            for p in range(y+1):
                if y==0: continue
                t=p/y
                self.assertGreaterEqual(circle(z,p)**2+1e-10,
                   (1-t)*circle(z,0)**2+t*circle(z,y)**2-t*(1-t)*y*y)

    def test_rotation_quotient(self):
        for m,i,j in product(range(1,9),range(16),range(16)):
            x=2*math.pi*i/16;y=2*math.pi*j/16
            period=2*math.pi/m
            theta=abs((x-y+period/2)%period-period/2)
            dist2=1+4-4*math.cos(theta)
            direct=min(5-4*math.cos(x-y+k*period) for k in range(m))
            self.assertAlmostEqual(dist2,direct)

if __name__=='__main__':unittest.main()
