"""Finite exact checks for convex calculus operations."""
from fractions import Fraction as Q
from itertools import product
from math import inf
from pathlib import Path
import unittest,re
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
xs=[Q(k,3) for k in range(-6,7)]

class ConvexOperationsTests(unittest.TestCase):
    def assert_convex(self,f,points=xs):
        for x,y,t in product(points,points,(Q(1,3),Q(1,2),Q(2,3))):
            self.assertLessEqual(f((1-t)*x+t*y),(1-t)*f(x)+t*f(y))

    def test_sums_and_supremum(self):
        f=lambda x:x*x if x>=0 else inf
        g=lambda x:(x-2)**2 if x<=1 else inf
        self.assert_convex(lambda x:2*f(x)+3*g(x))
        self.assert_convex(lambda x:max(f(x),g(x)))
        self.assertEqual((2*f(Q(0))+3*g(Q(0))),12)
        self.assertEqual(2*f(Q(-1))+3*g(Q(-1)),inf)
        self.assertEqual(2*f(Q(2))+3*g(Q(2)),inf)
        self.assertGreater(min(0,0),Q(min(-1,1)+min(1,-1),2))

    def test_affine_composition(self):
        for a,b in product(range(-2,3),repeat=2):
            f=lambda x:(a*x+b)**2 if a*x+b>=0 else inf
            self.assert_convex(f)

    def test_monotone_composition(self):
        for p in (1,2,3,4):
            self.assert_convex(lambda x:abs(x)**p)
        self.assert_convex(lambda x:(x*x+1)**2)
        self.assertGreater(0,Q(-1-1,2))

    def test_perspective(self):
        pts=[(x,s) for x,s in product(xs[::3],(Q(1,3),Q(1),Q(3)))]
        for (x,s),(y,r),t in product(pts,pts,(Q(1,3),Q(1,2),Q(2,3))):
            v=(1-t)*x+t*y;w=(1-t)*s+t*r
            self.assertLessEqual(v*v/w,(1-t)*x*x/s+t*y*y/r)
            self.assertEqual((2*x)**2/(2*s),2*x*x/s)

    def test_distance_interval(self):
        d=lambda x:max(Q(0),-x,x-1)
        for x,y in product(xs,repeat=2):
            self.assertLessEqual(abs(d(x)-d(y)),abs(x-y))
        self.assert_convex(d)
        self.assert_convex(lambda x:d(x)**2)

    def test_partial_minimum_and_compact_fibre(self):
        # F(x,y)=(x-y)^2+y^2, minimizer x/2, marginal x²/2.
        for x,y in product(xs,repeat=2):
            self.assertLessEqual(x*x/2,(x-y)**2+y*y)
        self.assert_convex(lambda x:x*x/2)
        # min_{|y|≤1} (x-y)^2 = max(|x|-1,0)².
        h=lambda x:max(abs(x)-1,0)**2
        for x in xs:
            y=max(Q(-1),min(Q(1),x))
            self.assertEqual(h(x),(x-y)**2)
        self.assert_convex(h)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:3];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'03')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
