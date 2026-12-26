"""Finite models for CAT(0) quadratic comparison, projection, barycenters."""
from itertools import product
from fractions import Fraction as Q
import unittest

def d2(x,y):return sum((a-b)**2 for a,b in zip(x,y))
def mix(x,y,t):return tuple((1-t)*a+t*b for a,b in zip(x,y))
PTS=[(-1,0),(0,0),(1,0),(1,2),(-2,1)]

class MetricGeometryCh10(unittest.TestCase):
    def test_euclidean_cn_identity(self):
        for x,y,z in product(PTS,repeat=3):
            for t in (Q(0),Q(1,3),Q(1,2),Q(3,4),Q(1)):
                self.assertEqual(d2(z,mix(x,y,t)),(1-t)*d2(z,x)+t*d2(z,y)-t*(1-t)*d2(x,y))

    def test_quadrilateral(self):
        for a,b,c,e in product(PTS,repeat=4):
            self.assertLessEqual(d2(a,c)+d2(b,e),d2(a,b)+d2(b,c)+d2(c,e)+d2(e,a))

    def test_projection_pythagoras_and_nonexpansiveness(self):
        def projection(x):return (max(-1,min(1,x[0])),0)
        for x,y in product(PTS,repeat=2):
            p,q=projection(x),projection(y)
            self.assertGreaterEqual(d2(x,q),d2(x,p)+d2(p,q))
            self.assertLessEqual(d2(p,q),d2(x,y))

    def test_variance_identity(self):
        pts=[(-1,2),(3,0),(0,3)];weights=[Q(1,3),Q(1,6),Q(1,2)]
        b=tuple(sum(w*p[j] for w,p in zip(weights,pts)) for j in range(2))
        F=lambda x:sum(w*d2(x,p) for w,p in zip(weights,pts))
        for x in PTS:self.assertEqual(F(x),F(b)+d2(x,b))

    def test_circumradius_quadratic_bound(self):
        # two opposite unit points; unique circumcenter is the origin
        for x in product(range(-4,5),repeat=2):
            R2=max(d2(x,(1,0)),d2(x,(-1,0)))
            self.assertGreaterEqual(R2,1+d2(x,(0,0)))

    def test_l4_not_parallelogram(self):
        n2=lambda x:(sum(a**4 for a in x))**.5
        a,b=(1,1),(1,-1)
        self.assertAlmostEqual(n2((2,0))+n2((0,2)),8)
        self.assertLess(2*n2(a)+2*n2(b),8)

if __name__=='__main__':unittest.main()
