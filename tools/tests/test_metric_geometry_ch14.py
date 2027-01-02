"""Finite model checks; geometric limit and angle inequalities proved in text."""
import math
from itertools import product
import unittest

class MetricGeometryCh14(unittest.TestCase):
    def test_scaled_sphere_and_hyperbolic_hinge(self):
        for s,t,theta in product((.5,1.3,2),(1,2.2),(.2,1.4,2.9)):
            exact=math.sqrt(s*s+t*t-2*s*t*math.cos(theta))
            for h in (.05,.01,.002):
                a=h*s;b=h*t
                sphere=math.acos(max(-1,min(1,math.cos(a)*math.cos(b)+math.sin(a)*math.sin(b)*math.cos(theta))))/h
                hyp=math.acosh(max(1,math.cosh(a)*math.cosh(b)-math.sinh(a)*math.sinh(b)*math.cos(theta)))/h
                self.assertLessEqual(sphere,exact+1e-8)
                self.assertGreaterEqual(hyp,exact-1e-8)
                self.assertLess(abs(sphere-exact),3*h*h)
                self.assertLess(abs(hyp-exact),3*h*h)

    def test_chord_intersection(self):
        for alpha,beta in product((0,.2,.6,1.2),(0,.3,.8,1.5)):
            if alpha+beta==0: r=1
            else: r=math.sin(alpha+beta)/(math.sin(alpha)+math.sin(beta))
            a=math.hypot(math.cos(alpha)-r,math.sin(alpha))
            b=math.hypot(math.cos(beta)-r,math.sin(beta))
            self.assertGreater(r,0);self.assertLessEqual(r,1+1e-12)
            self.assertAlmostEqual(a+b,2*math.sin((alpha+beta)/2))

    def test_quotient_angle_triangle(self):
        for n in range(1,8):
            period=2*math.pi/n
            def angle(a,b):return abs((a-b+period/2)%period-period/2)
            points=[period*i/12 for i in range(12)]
            for a,b,c in product(points,repeat=3):
                self.assertLessEqual(angle(a,c),angle(a,b)+angle(b,c)+1e-12)

if __name__=='__main__':unittest.main()
