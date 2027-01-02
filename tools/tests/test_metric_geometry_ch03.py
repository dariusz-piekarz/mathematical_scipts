"""Finite models for GMET-03 length and midpoint estimates."""
from fractions import Fraction
import math
import unittest
from itertools import combinations

class MetricGeometryCh03(unittest.TestCase):
    def test_refinements_and_additivity(self):
        def gamma(t):
            return abs(3-t)
        pts=list(range(7))
        def length(P):
            return sum(abs(gamma(t)-gamma(s)) for s,t in zip(P,P[1:]))
        for n in range(6):
            for inner in combinations(pts[1:-1],n):
                P=(0,*inner,6)
                Q=sorted(set(P)|{3})
                self.assertLessEqual(length(P),length(Q))
                i=Q.index(3)
                self.assertEqual(length(Q),length(Q[:i+1])+length(Q[i:]))
        self.assertEqual(length(pts),6)

    def test_radial_cone_path(self):
        def point(t):
            return (0,3-t) if t<=3 else (1,t-3)
        def d(x,y):
            return abs(x[1]-y[1]) if x[0]==y[0] else math.hypot(x[1],y[1])
        seq=[point(t) for t in range(8)]
        self.assertEqual(sum(d(a,b) for a,b in zip(seq,seq[1:])),7)
        self.assertEqual(d(seq[0],seq[-1]),5)

    def test_snowflake_partition_grows(self):
        sums=[n*(1/n)**.5 for n in [1,4,16,64,256]]
        self.assertEqual(sums,[1.,2.,4.,8.,16.])

    def test_dyadic_midpoint_budget(self):
        D,eps=Fraction(7,3),Fraction(1,9)
        m=D
        for n in range(1,18):
            m=m/2+eps/Fraction(2**(2*n))
            self.assertLessEqual(2**n*m,D+eps)
            self.assertEqual(2**n*m,D+eps*(1-Fraction(1,2**n)))

    def test_punctured_plane_lengths(self):
        lengths=[2*math.hypot(1,1/n) for n in (1,2,4,8,16,32)]
        self.assertTrue(all(a>b>2 for a,b in zip(lengths,lengths[1:])))

if __name__=='__main__':unittest.main()
