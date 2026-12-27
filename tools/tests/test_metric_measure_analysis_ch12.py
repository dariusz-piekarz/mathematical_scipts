"""Finite witness checks for metric speed and differentiating in coordinates."""
import unittest
from itertools import product
from fractions import Fraction as Q
class AMM12(unittest.TestCase):
    def test_distance_coordinates(self):
        points=list(product(range(-3,4),repeat=2))
        d=lambda x,y:sum(abs(a-b) for a,b in zip(x,y))
        for x,y in product(points,repeat=2):
            self.assertEqual(d(x,y),max(abs(d(x,z)-d(y,z)) for z in points))
    def test_backtracking_speed(self):
        # gamma(t)=|t|, the interval straddles the turning point.
        for a,b in [(Q(-2),Q(3)),(Q(-3),Q(-1)),(Q(1),Q(4))]:
            cuts=[a]+([Q(0)] if a<0<b else [])+[b]
            self.assertEqual(sum(abs(abs(v)-abs(u)) for u,v in zip(cuts,cuts[1:])),b-a)
    def test_metric_differential_semidefinite(self):
        for x,y in product(range(-10,11),repeat=2):
            self.assertEqual(abs(x),abs(-x))
            self.assertLessEqual(abs(x+y),abs(x)+abs(y))
            self.assertEqual(abs(3*x),3*abs(x))
    def test_product_remainder(self):
        for h in (Q(1,2),Q(-1,4),Q(1,8),Q(-1,16)):
            x=Q(3,2); f=lambda z:2*z+1; g=lambda z:3*z-2
            rem=f(x+h)*g(x+h)-f(x)*g(x)-(2*g(x)+3*f(x))*h
            self.assertEqual(rem,6*h*h)
if __name__=='__main__':unittest.main()
