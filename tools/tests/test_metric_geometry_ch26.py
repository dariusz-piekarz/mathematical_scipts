"""Regression witnesses for regular and singular tangent models."""
import math
import unittest
from itertools import product

class MetricGeometryCh26(unittest.TestCase):
    def test_strainer_euclidean_axes(self):
        for n in range(2, 9):
            axes = [tuple(sign if j == i else 0 for j in range(n))
                    for i in range(n) for sign in (-1, 1)]
            for i, j in product(range(2*n), repeat=2):
                dp = sum(a*b for a,b in zip(axes[i],axes[j]))
                expected = 1 if i == j else -1 if i//2 == j//2 else 0
                self.assertEqual(dp, expected)
    def test_angular_metric_recovery(self):
        for j in range(101):
            angle = math.pi*j/100
            chord = math.sqrt(max(0, 2-2*math.cos(angle)))
            self.assertAlmostEqual(2*math.asin(min(1,chord/2)), angle, places=12)
    def test_flat_cone_scaling_and_singularity(self):
        for m,r,s,t,k in product((2,3,7),(.1,1,3),(.2,2),(0.5,2,7),range(11)):
            length=2*math.pi/m
            theta=length*k/10
            a=min(theta,length-theta)
            d=lambda x,y: math.sqrt(max(0,x*x+y*y-2*x*y*math.cos(a)))
            self.assertAlmostEqual(d(r/t,s/t),d(r,s)/t,places=10)
            self.assertLess(length/2, math.pi)
    def test_rectangular_collapse_volume(self):
        for k in range(1,21):
            width=1/k
            self.assertAlmostEqual(math.hypot(0,width)-0,width)
            # Projection onto the long side distorts distances by at most width.
            for x,y,z in product((0,.25,1), (0,.5,1), (0,width/2,width)):
                self.assertLessEqual(math.hypot(x-y,z)-abs(x-y),width+1e-12)

if __name__=='__main__':unittest.main()
