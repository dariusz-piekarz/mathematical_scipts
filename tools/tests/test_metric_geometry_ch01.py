"""Finite models supplement the mathematical proofs in GMET-01."""
from itertools import product, permutations
from fractions import Fraction
import unittest

class MetricGeometryCh01(unittest.TestCase):
    def test_triangle_and_reverse(self):
        pts=list(product(range(-1,3),repeat=2))
        d=lambda x,y:sum(abs(a-b) for a,b in zip(x,y))
        for a,b,x,y in product(pts,repeat=4):
            self.assertLessEqual(abs(d(x,a)-d(y,b)),d(x,y)+d(a,b))
    def test_metric_intervals(self):
        for x,y in product(range(-2,5),range(-2,4)):
            self.assertEqual(abs(x)+abs(2-x)+abs(y)+abs(1-y)==3,0<=x<=2 and 0<=y<=1)
    def test_distortion_inverse_composition(self):
        pts=(0,1,3,7)
        def constants(f,xx,yy):
            ratios=[Fraction(abs(yy[f[i]]-yy[f[j]]),abs(xx[i]-xx[j])) for i,j in product(range(4),repeat=2) if i!=j]
            return min(ratios),max(ratios)
        for f,g in product(permutations(range(4)),repeat=2):
            m,M=constants(f,pts,pts);n,N=constants(g,pts,pts)
            u,U=constants(tuple(g[f[i]] for i in range(4)),pts,pts)
            self.assertGreaterEqual(u,m*n);self.assertLessEqual(U,M*N)
            mm,MM=constants(tuple(f.index(i) for i in range(4)),pts,pts)
            self.assertEqual((mm,MM),(1/M,1/m))
    def test_snowflake(self):
        for a,b in product(range(30),repeat=2):
            self.assertLessEqual((a+b)**.5,a**.5+b**.5+1e-12)
    def test_distance_to_set(self):
        for subset in [(0,),(-2,3),(1,4,8)]:
            for x,y in product(range(-10,11),repeat=2):
                distance=lambda p:min(abs(p-a) for a in subset)
                self.assertLessEqual(abs(distance(x)-distance(y)),abs(x-y))

if __name__=='__main__':unittest.main()
