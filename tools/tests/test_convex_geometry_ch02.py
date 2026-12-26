"""Exact checks for relative interiors (GWY-02)."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[2]
CHAPTERS=ROOT/"chapters/pl/convex_geometry"

def triangle(point,strict=False):
    x,y=point
    return (x>0 and y>0 and x+y<1) if strict else (x>=0 and y>=0 and x+y<=1)

def mix(p,q,t):
    return tuple((1-t)*a+t*b for a,b in zip(p,q))

class RelativeInteriorTests(unittest.TestCase):
    def test_segment_from_interior_to_closed_triangle(self):
        for i,j in product(range(13),repeat=2):
            if i+j>12:continue
            y=(Q(i,12),Q(j,12))
            for a,b in ((1,1),(3,2),(2,5)):
                x=(Q(a,12),Q(b,12))
                for k in range(12):
                    t=Q(k,12)
                    self.assertTrue(triangle(mix(x,y,t),strict=True))

    def test_ball_construction_for_boundary_approximation(self):
        # z+h=(1-t)x'+ty', choose nearby y' strictly interior.
        x=(Q(1,3),Q(1,3))
        y=(Q(1),Q(0))
        for k in range(1,21):
            t=Q(k,21)
            r=Q(1,6)
            d=(1-t)*r/4
            y1=mix(y,x,d/(t+1))
            for h in ((d,0),(-d,0),(0,d),(0,-d)):
                xp=tuple(a+(hh+t*(b-c))/(1-t) for a,b,c,hh in zip(x,y,y1,h))
                self.assertTrue(triangle(xp,strict=True))
                z=mix(x,y,t)
                self.assertEqual(mix(xp,y1,t),tuple(a+b for a,b in zip(z,h)))
                self.assertTrue(triangle(tuple(a+b for a,b in zip(z,h)),strict=True))

    def test_extension_and_ri_intersection(self):
        # overlapping two rational intervals; intersection ri exactly (1,2).
        for i in range(-10,41):
            s=Q(i,10)
            self.assertEqual(0<s<2 and 1<s<3,1<s<2)
        # Intersect two squares with a common interior point.
        for i,j in product(range(-5,31),repeat=2):
            x,y=Q(i,10),Q(j,10)
            self.assertEqual(0<x<2 and 0<y<2 and 1<x<3 and 1<y<3,
                             1<x<2 and 1<y<2)
        y0=(Q(1,3),Q(1,3))
        for i,j in product(range(1,12),repeat=2):
            if i+j>=12:continue
            w=(Q(i,12),Q(j,12))
            # Directly choose a small rational epsilon preserving all inequalities.
            e=min(w[0],w[1],1-w[0]-w[1])/2
            z=tuple(a+e*(a-b) for a,b in zip(w,y0))
            self.assertTrue(triangle(z,strict=True))
            self.assertEqual(mix(y0,z,1/(1+e)),w)

    def test_projection_example(self):
        for i in range(1,200):
            x=Q(i,100)
            y=Q(3,2)*(1-x/2)
            self.assertTrue(x>0 and y>0 and x/2+y/3<1)
            self.assertEqual(x/2+y/3,Q(1,2)+x/4)

    def test_source_structure(self):
        s=(CHAPTERS/"02-wnetrze-wzgledne-domkniecie-i-brzeg.tex").read_text(encoding="utf-8")
        p=(CHAPTERS/"01-zbiory-wypukle-i-otoczki.tex").read_text(encoding="utf-8")
        labels=re.findall(r"\\label\{([^{}]+)\}",s+p)
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^{}]+)\}",s))-set(labels))
        self.assertEqual(s.count(r"\begin{proof}"),s.count(r"\end{proof}"))
        self.assertEqual(s.count(r"\begin{przyklad}"),s.count(r"\end{przyklad}"))
        self.assertEqual(s.count(r"\begin{tikzpicture}"),1)
        self.assertNotRegex(s,r"\\(?:q?quad)[A-Za-z]")
        self.assertNotIn(r"\int",s)

if __name__=="__main__":
    unittest.main()
