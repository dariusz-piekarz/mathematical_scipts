"""Finite witness checks for rescaling and the integer-lattice cone."""
from fractions import Fraction as Q
import math
from itertools import product
import unittest

class MetricGeometryCh20(unittest.TestCase):
    def test_lattice_rounding(self):
        for r,t in product((1,2,5,20,100),(Q(-7,3),Q(-1,5),Q(0),Q(2,7),Q(13,2))):
            x=math.floor(r*t)
            self.assertLess(abs(Q(x,r)-t),Q(1,r))
    def test_rescaled_lattice_distance(self):
        for r,s,t in product((2,10,100),(Q(-2,3),Q(0),Q(4,3)),(Q(-5,7),Q(1,2),Q(9,4))):
            x=math.floor(r*s);y=math.floor(r*t)
            self.assertLessEqual(abs(Q(abs(x-y),r)-abs(s-t)),Q(2,r))
    def test_cone_homothety(self):
        for r,s,theta,k in product((.5,2),(1,3),(0,math.pi/3,math.pi),(2,5)):
            def dist(a,b):return math.sqrt((a-b)**2+4*a*b*math.sin(theta/2)**2)
            self.assertAlmostEqual(dist(k*r,k*s),k*dist(r,s))

if __name__=='__main__':unittest.main()
