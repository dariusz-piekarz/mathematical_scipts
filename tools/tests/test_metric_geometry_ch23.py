"""Finite witness checks for ultrametric trees."""
from itertools import product
from fractions import Fraction as Q
import unittest

class MetricGeometryCh23(unittest.TestCase):
    def test_ultrametric_tree(self):
        names=['00','01','10','11']
        def du(x,y):
            if x==y:return Q(0)
            return Q(1) if x[0]!=y[0] else Q(1,2)
        def h(x,y):return Q(1)-du(x,y)/2
        points=[(x,Q(j,4)) for x in names for j in range(5)]
        def d(x,y):
            u,s=x;v,t=y
            return s+t-2*min(s,t,h(u,v))
        for x,y,z in product(points,repeat=3):
            self.assertLessEqual(d(x,z),d(x,y)+d(y,z))
        for x,y,z,w in product(points[::2],repeat=4):
            self.assertLessEqual(d(x,y)+d(z,w),max(d(x,z)+d(y,w),d(x,w)+d(y,z)))
        for x,y in product(names,repeat=2):
            self.assertEqual(d((x,Q(1)),(y,Q(1))),du(x,y))
    def test_prefix_ultrametric(self):
        names=[''.join(p) for p in product('01',repeat=3)]
        def d(x,y):
            return 0 if x==y else Q(1,2)**next(j for j,(a,b) in enumerate(zip(x,y)) if a!=b)
        for x,y,z in product(names,repeat=3):
            self.assertLessEqual(d(x,z),max(d(x,y),d(y,z)))

if __name__=='__main__':unittest.main()
