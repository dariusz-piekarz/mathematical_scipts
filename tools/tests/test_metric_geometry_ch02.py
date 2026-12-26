"""Finite models for product, quotient, gluing and cone constructions."""
import math
import unittest
from itertools import product

class MetricGeometryCh02(unittest.TestCase):
    def test_product_metrics(self):
        pts=list(product(range(3),repeat=2))
        for x,y,z in product(pts,repeat=3):
            for p in (1,2,3,float('inf')):
                def d(a,b):
                    terms=[abs(v-w) for v,w in zip(a,b)]
                    return max(terms) if math.isinf(p) else sum(t**p for t in terms)**(1/p)
                self.assertLessEqual(d(x,z),d(x,y)+d(y,z)+1e-12)
                if not math.isinf(p):
                    m=max(abs(a-b) for a,b in zip(x,y))
                    self.assertLessEqual(m,d(x,y)+1e-12)
                    self.assertLessEqual(d(x,y),2**(1/p)*m+1e-12)

    def test_collapse_vs_shortest_chain(self):
        pts=list(range(11)); A={0,10}
        cls=lambda x: -1 if x in A else x
        C=sorted({cls(x) for x in pts})
        D={(i,j):min(abs(x-y) for x,y in product(pts,repeat=2) if cls(x)==i and cls(y)==j) for i,j in product(C,repeat=2)}
        # Floyd–Warshall on the complete quotient graph gives the chain infimum.
        for k in C:
            for i,j in product(C,repeat=2):
                D[i,j]=min(D[i,j],D[i,k]+D[k,j])
        for x,y in product(pts,repeat=2):
            expected=min(abs(x-y),min(abs(x-a) for a in A)+min(abs(y-a) for a in A))
            self.assertEqual(D[cls(x),cls(y)],expected)
        self.assertEqual(D[1,9],2)

    def test_z_orbit_circle(self):
        from fractions import Fraction
        pts=[Fraction(i,10) for i in range(10)]
        d=lambda x,y:min(abs(x-y-k) for k in (-1,0,1))
        self.assertEqual(d(pts[1],pts[9]),Fraction(1,5))
        for x,y,z in product(pts,repeat=3):
            self.assertLessEqual(d(x,z),d(x,y)+d(y,z))
            self.assertEqual(d(x,y),min(abs(x-y),1-abs(x-y)))

    def test_gluing_rays(self):
        pts=[(0,0)]+[(i,r) for i in (0,1) for r in range(1,5)]
        d=lambda x,y: abs(x[1]-y[1]) if x[0]==y[0] else x[1]+y[1]
        F=lambda x: x[1] if x[0]==0 else -x[1]
        for x,y,z in product(pts,repeat=3):
            self.assertEqual(d(x,y),abs(F(x)-F(y)))
            self.assertLessEqual(d(x,z),d(x,y)+d(y,z))

    def test_cone_triangle(self):
        # A non-geodesic discrete base: both angular cases appear.
        radii=(0.,.5,2.,4.)
        for a,b,c in [(0.2,0.3,0.5),(2.0,2.0,3.0),(1.2,2.4,1.3),(math.pi,math.pi,math.pi)]:
            distances={(0,1):a,(1,2):b,(0,2):c}
            theta=lambda x,y:0. if x==y else distances[tuple(sorted((x,y)))]
            d=lambda x,y:math.sqrt(max(0.,x[1]**2+y[1]**2-2*x[1]*y[1]*math.cos(theta(x[0],y[0]))))
            pts=list(product(range(3),radii))
            for x,y,z in product(pts,repeat=3):
                self.assertLessEqual(d(x,z),d(x,y)+d(y,z)+1e-10)

    def test_suspension_triangle(self):
        heights=(0.,.3,math.pi/2,2.9,math.pi)
        for a,b,c in [(0.2,0.3,0.5),(2.0,2.0,3.0),(1.2,2.4,1.3),(math.pi,math.pi,math.pi)]:
            distances={(0,1):a,(1,2):b,(0,2):c}
            theta=lambda x,y:0. if x==y else distances[tuple(sorted((x,y)))]
            def d(x,y):
                r,s=x[1],y[1]
                raw=math.cos(r)*math.cos(s)+math.sin(r)*math.sin(s)*math.cos(theta(x[0],y[0]))
                return math.acos(max(-1.,min(1.,raw)))
            pts=list(product(range(3),heights))
            for x,y,z in product(pts,repeat=3):
                self.assertLessEqual(d(x,z),d(x,y)+d(y,z)+3e-8)
            self.assertAlmostEqual(d((0,0.),(1,math.pi)),math.pi)

if __name__=='__main__':unittest.main()
