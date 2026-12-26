"""Finite witness checks for tangent metrics and first variation."""
import math
import unittest
from itertools import product

class MetricGeometryCh15(unittest.TestCase):
    def test_cone_distance_on_plane(self):
        for r,s,angle in product((0,.2,1,3),(0,.5,2),(0,.4,math.pi/2,math.pi)):
            formula=math.sqrt((r-s)**2+4*r*s*math.sin(angle/2)**2)
            direct=math.hypot(r-s*math.cos(angle),s*math.sin(angle))
            self.assertAlmostEqual(formula,direct)

    def test_first_variation_fixed_euclidean_point(self):
        for a,theta in product((.5,1.3,2),(0,.5,1.5,2.4,math.pi)):
            for t in (1e-3,1e-4):
                b=math.hypot(a*math.cos(theta)-t,a*math.sin(theta))
                self.assertLessEqual(abs((b-a)/t+math.cos(theta)),2*t/a)

    def test_first_variation_model_small_side(self):
        for a,theta in product((.3,.8,1.3),(.2,1.2,2.9)):
            t=1e-4
            sphere=math.acos(math.cos(a)*math.cos(t)+math.sin(a)*math.sin(t)*math.cos(theta))
            hyp=math.acosh(math.cosh(a)*math.cosh(t)-math.sinh(a)*math.sinh(t)*math.cos(theta))
            for b in (sphere,hyp):
                self.assertLess(abs((b-a)/t+math.cos(theta)),.001)

    def test_circle_cut_locus(self):
        for t in (.1,.2,.4):
            q=.5
            self.assertAlmostEqual(min(abs(q-t),1-abs(q-t)),q-t)
            self.assertAlmostEqual(min(abs(q+t),1-abs(q+t)),q-t)

if __name__=='__main__':unittest.main()
