"""Exact and numeric regression checks for Hausdorff convex geometry."""
from fractions import Fraction as Q
from itertools import product
from math import cos,pi,sqrt
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'
def distance_interval(x,a,b):return max(a-x,Q(0),x-b)
def hd_interval(a,b,c,e):
    return max(distance_interval(a,c,e),distance_interval(b,c,e),distance_interval(c,a,b),distance_interval(e,a,b))

class HausdorffTests(unittest.TestCase):
    def test_interval_formula_and_neighborhoods(self):
        ints=[(Q(a,2),Q(b,2)) for a in range(-4,5) for b in range(a,5)]
        for (a,b),(c,e) in product(ints,repeat=2):
            eps=max(abs(a-c),abs(b-e))
            self.assertEqual(hd_interval(a,b,c,e),eps)
            self.assertTrue(c-eps<=a<=b<=e+eps and a-eps<=c<=e<=b+eps)

    def test_offset_support_rectangles(self):
        for a,b in product(range(1,11),repeat=2):
            for i,j in product((-3,-1,0,1,3),repeat=2):
                c,d=a+abs(i),b+abs(j)
                eps=sqrt((c-a)**2+(d-b)**2)
                if eps==0:continue
                u=((c-a)/eps,(d-b)/eps)
                support_diff=(c-a)*u[0]+(d-b)*u[1]
                self.assertAlmostEqual(support_diff,eps,places=12)

    def test_regular_polygon_bounds(self):
        old_inner=1;old_outer=2
        for m in range(3,201):
            inner=1-cos(pi/m);outer=1/cos(pi/m)-1
            self.assertLess(inner,old_inner);self.assertLess(outer,old_outer)
            self.assertGreaterEqual(outer,inner)
            self.assertGreater(inner,0)
            old_inner,old_outer=inner,outer

    def test_collapse_and_volume(self):
        for n in range(1,201):
            self.assertEqual(Q(2,n)/2,Q(1,n))  # height/2
            self.assertEqual(2*Q(2,n),Q(4,n))  # rectangle area
            self.assertEqual(Q(1,2*n),Q(1,n)/2)  # grid to interval

    def test_volume_lower_homothety(self):
        for r in range(1,6):
            for i in range(1,10):
                eps=Q(r*i,10);s=1-eps/r
                self.assertGreater(s,0)
                # For support r||u|| plus nonnegative additional support, inequality holds.
                for h in range(r,r+5):self.assertGreaterEqual(h-eps,s*h)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:14];source=paths[-1].read_text(encoding='utf-8');self.assertEqual(paths[-1].name[:2],'14')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',source))-set(labels))
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(source.count('\\begin{'+env+'}'),source.count('\\end{'+env+'}'))
        self.assertNotRegex(source,r'\\(?:q?quad|sqcup)[A-Za-z]')
        self.assertNotIn(r'\int',source)

if __name__=='__main__':unittest.main()
