"""Finite models for radius estimates, paths and geodesic limits in GMET-04."""
from fractions import Fraction
from itertools import product
import math
import unittest

class MetricGeometryCh04(unittest.TestCase):
    def test_radial_approximation_on_line(self):
        pts=[Fraction(i,8) for i in range(-32,33)]
        for R,r in product(range(5),repeat=2):
            if r>R:
                continue
            A=[z for z in pts if abs(z)<=r]
            for y in pts:
                if abs(y)<=R:
                    self.assertLessEqual(min(abs(y-z) for z in A),R-r)

    def test_infinite_parallel_edges_finite_truncations(self):
        # Subdivide each edge at the tested point, shortest path p→q
        # on the graph of finitely many distinct parallel edges.
        for n in range(1,16):
            lengths=[Fraction(1)+Fraction(1,i) for i in range(1,n+1)]
            pq=min(lengths)
            self.assertEqual(pq,Fraction(1)+Fraction(1,n))
            for L in lengths:
                for k in range(1,10):
                    t=L*Fraction(k,10)
                    dp=min(t,pq+L-t)
                    dq=min(L-t,pq+t)
                    self.assertGreaterEqual(dp+dq,pq)
                    self.assertFalse(dp<=Fraction(1,2) and dq<=Fraction(1,2))

    def test_separation_of_distinct_edges_near_vertex(self):
        # Exact closed formula for the shortest finite paths between interior
        # points on distinct edges. Minimum distances are bounded by h(x)
        # from below, including in the limit pq=1.
        for L,M,sdiv,tdiv in product([Fraction(3,2),Fraction(4,3),Fraction(2)],repeat=4):
            s=L/(2*sdiv);t=M/(2*tdiv)
            d=min(s+t,L-s+M-t,s+1+M-t,L-s+1+t)
            self.assertGreaterEqual(d,min(s,L-s))
            self.assertGreaterEqual(d,min(t,M-t))

    def test_hilbert_separated_points(self):
        for r in (0.25,1.0,2.0):
            pts=[tuple(r if j==i else 0 for j in range(8)) for i in range(8)]
            for i,j in product(range(8),repeat=2):
                if i!=j:
                    self.assertAlmostEqual(math.dist(pts[i],pts[j]),r*math.sqrt(2))

    def test_geodesic_limit_on_real_line(self):
        # Normalized straight segments depend uniformly on their endpoints.
        for n in (1,2,4,8,16):
            a=Fraction(1,n);b=Fraction(3)-Fraction(1,2*n)
            for k in range(21):
                t=Fraction(k,20)
                sigma=(1-t)*a+t*b
                self.assertLessEqual(abs(sigma-3*t),max(abs(a),abs(b-3)))

if __name__=='__main__':unittest.main()
