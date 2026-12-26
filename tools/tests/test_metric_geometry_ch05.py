"""Finite models for normed geodesics; not a substitute for the proofs."""
from fractions import Fraction as Q
from itertools import product
import math
import unittest

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def norm1(v): return sum(map(abs,v))
def norminf(v): return max(map(abs,v))
def mix(a,b,t): return tuple((1-t)*x+t*y for x,y in zip(a,b))

class MetricGeometryCh05(unittest.TestCase):
    def test_l1_broken_geodesic(self):
        ts=[Q(k,12) for k in range(25)]
        def gamma(t): return (min(t,1), max(t-1,0))
        for s,t in product(ts,repeat=2):
            self.assertEqual(norm1(sub(gamma(s),gamma(t))),abs(s-t))
        self.assertNotEqual(gamma(1), (Q(1,2),Q(1,2)))

    def test_linf_nonlinear_geodesics(self):
        ts=[Q(k,12) for k in range(25)]
        for a in [Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)]:
            def gamma(t): return (t,a*min(t,2-t))
            for s,t in product(ts,repeat=2):
                self.assertEqual(norminf(sub(gamma(s),gamma(t))),abs(s-t))

    def test_metric_interval_norming_cone(self):
        x=(0,0);y=(2,1)
        for z in product([Q(i,4) for i in range(-4,13)],repeat=2):
            u,v=sub(z,x),sub(y,z)
            self.assertEqual(norm1(u)+norm1(v)==norm1(y),
                             sum(u)==norm1(u) and sum(v)==norm1(v))
            self.assertEqual(norm1(u)+norm1(v)==3,0<=z[0]<=2 and 0<=z[1]<=1)

    def test_affine_geodesic_busemann(self):
        pts=[(-1,0),(0,0),(1,2),(2,-1)]
        for x0,x1,y0,y1 in product(pts,repeat=4):
            for t in (Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)):
                for norm in (norm1,norminf):
                    self.assertLessEqual(norm(sub(mix(x0,x1,t),mix(y0,y1,t))),
                                         (1-t)*norm(sub(x0,y0))+t*norm(sub(x1,y1)))

    def test_euclidean_midpoint_stability(self):
        for n in range(1,101):
            eps=Q(1,n)
            # intersection of circles around (-1,0) and (1,0)
            h=math.sqrt(float((1+eps)**2-1))
            self.assertAlmostEqual(math.hypot(1,h),float(1+eps))
            self.assertLessEqual(h,math.sqrt(3/n)+1e-12)

    def test_non_surjective_embedding(self):
        pts=range(-12,13)
        for x,y in product(pts,repeat=2):
            self.assertEqual(norminf(sub((x,abs(x)),(y,abs(y)))), abs(x-y))
        self.assertNotEqual((0,0),mix((-1,1),(1,1),Q(1,2)))

if __name__=='__main__': unittest.main()
