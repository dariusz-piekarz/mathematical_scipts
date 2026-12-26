"""Finite models for lifted lengths on the circle, not a proof of globalization."""
from fractions import Fraction as Q
from itertools import product
import unittest

def circle(x,y,L):
    delta=abs(x-y)%L
    return min(delta,L-delta)

class MetricGeometryCh11(unittest.TestCase):
    def test_circle_triangle_and_invariance(self):
        L=Q(5)
        points=[Q(i,4) for i in range(-10,22)]
        for x,y,z in product(points[::3],repeat=3):
            self.assertLessEqual(circle(x,z,L),circle(x,y,L)+circle(y,z,L))
            self.assertEqual(circle(x+2*L,y-3*L,L),circle(x,y,L))

    def test_evenly_covered_cat_balls(self):
        L=Q(5);r=L/5
        xs=[Q(i,10) for i in range(-9,10)]
        for x,y in product(xs,repeat=2):
            self.assertLess(abs(x),r);self.assertLess(abs(y),r)
            self.assertEqual(circle(x,y,L),abs(x-y))

    def test_lifted_antipodal_geodesics(self):
        L=Q(2)
        for s,t in product([Q(i,20) for i in range(21)],repeat=2):
            for sign in (-1,1):
                self.assertEqual(circle(sign*s,sign*t,L),abs(s-t))
        self.assertEqual(circle(-L/2,L/2,L),0)
        self.assertEqual(abs(-L/2-L/2),L)

    def test_refined_lift_length(self):
        L=Q(2)
        for turns in range(-3,4):
            end=Q(1,3)+turns*L
            steps=64
            xs=[end*Q(i,steps) for i in range(steps+1)]
            self.assertLess(abs(end)/steps,L/2)
            self.assertEqual(sum(circle(a,b,L) for a,b in zip(xs,xs[1:])),abs(end))

if __name__=='__main__':unittest.main()
