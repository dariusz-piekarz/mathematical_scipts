"""Finite numeric witnesses, not proofs of CAT comparison."""
import math
import unittest
from itertools import product

class MetricGeometryCh12(unittest.TestCase):
    def test_spherical_model_interpolation(self):
        for h,t,q in product((0.1,0.8,1.8,3.0),(0,.2,.5,.9,1),(-1.1,0,.4,2.4)):
            a=math.sin((1-t)*h)/math.sin(h)
            b=math.sin(t*h)/math.sin(h)
            self.assertAlmostEqual(math.cos(q-t*h),a*math.cos(q)+b*math.cos(q-h))
            self.assertGreaterEqual(a+b,1-1e-12)

    def test_hyperbolic_model_interpolation(self):
        for h,t,q in product((0.1,0.8,1.8,3.0),(0,.2,.5,.9,1),(-1.1,0,.4,2.4)):
            a=math.sinh((1-t)*h)/math.sinh(h)
            b=math.sinh(t*h)/math.sinh(h)
            self.assertAlmostEqual(math.cosh(q-t*h),a*math.cosh(q)+b*math.cosh(q-h))
            self.assertLessEqual(a+b,1+1e-12)

    def test_spherical_boundaries(self):
        for r in (1.7,2,2.5,3):
            self.assertAlmostEqual(math.acos(math.cos(2*r)),2*(math.pi-r))
            self.assertLess(2*(math.pi-r),math.pi)
            self.assertGreater(math.pi,r)

    def test_midpoint_strict_negative_counterexample(self):
        for a,b in product((.25,.5,1,2.5),repeat=2):
            self.assertGreater(math.cosh(a)*math.cosh(b),math.cosh(math.hypot(a,b)))

    def test_circle_short_triangles(self):
        # circumference 2*pi, integer coordinates in units pi/12
        def dist(x,y):
            delta=abs(x-y)%24
            return min(delta,24-delta)
        for x,y,z in product(range(24),repeat=3):
            a,b,c=dist(x,y),dist(y,z),dist(z,x)
            if a+b+c<24:
                self.assertEqual(max(a,b,c)*2,a+b+c)

if __name__=='__main__':unittest.main()
