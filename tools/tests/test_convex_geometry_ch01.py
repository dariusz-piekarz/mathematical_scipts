"""Exact regressions of basic convex-geometric constructions (GWY-01)."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "chapters/pl/convex_geometry/01-zbiory-wypukle-i-otoczki.tex"

def combine(points, weights):
    assert len(points) == len(weights) and sum(weights) == 1
    assert all(w >= 0 for w in weights)
    assert all(len(p) == len(points[0]) for p in points)
    return tuple(sum(w*p[j] for w,p in zip(weights,points)) for j in range(len(points[0])))

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

class ConvexGeometry01(unittest.TestCase):
    def test_barycentric_coordinates_and_halfspaces(self):
        points = [(0,0),(2,0),(0,3)]
        for i,j in product(range(-10,26),range(-10,31)):
            x,y = Q(i,10),Q(j,10)
            weights = (1-x/2-y/3,x/2,y/3)
            member = x>=0 and y>=0 and 3*x+2*y<=6
            self.assertEqual(all(w>=0 for w in weights),member)
            if member:
                self.assertEqual(combine(points,weights),(x,y))

    def test_affine_images_and_regrouping(self):
        pts = [(1,-2,3),(0,4,0),(2,0,1),(-1,1,1)]
        def f(p):
            x,y,z=p
            return (2*x+y-z+1,x-3*y+z-2)
        for k,l in product(range(13),repeat=2):
            for m in range(13-k):
                a=(Q(k,12), Q(m,12), Q(12-k-m,12))
                t=Q(l,12)
                r=combine(pts[:3],a)
                direct=combine(pts,tuple((1-t)*w for w in a)+(t,))
                self.assertEqual(combine([r,pts[3]],[1-t,t]),direct)
                self.assertEqual(f(direct),combine(list(map(f,pts)),tuple((1-t)*w for w in a)+(t,)))

    def test_square_bilinear_weights(self):
        pts=[(0,0,1),(1,0,1),(0,1,1),(1,1,1)]
        for i,j in product(range(21),repeat=2):
            x,y=Q(i,20),Q(j,20)
            weights=((1-x)*(1-y),x*(1-y),(1-x)*y,x*y)
            self.assertEqual(combine(pts,weights),(x,y,1))

    def test_nonclosed_hull_and_dyadic_midpoints(self):
        for k in range(1,151):
            x=Q(k)
            p,q=(x,1/x),(-x,1/x)
            self.assertEqual(abs(p[0])*p[1],1)
            self.assertEqual(abs(q[0])*q[1],1)
            mid=combine([p,q],[Q(1,2),Q(1,2)])
            self.assertEqual(mid,(0,1/x))
            self.assertGreater(mid[1],0)
        x,y=(-3,4),(2,-9)
        for k in range(1,9):
            for j in range(1,2**k,2):
                t=Q(j,2**k)
                a,b=(Q(j-1,2**k),Q(j+1,2**k))
                self.assertEqual(combine([combine([x,y],[1-a,a]),combine([x,y],[1-b,b])],[Q(1,2)]*2),
                                 combine([x,y],[1-t,t]))

    def test_figures_geometrically(self):
        # The blue ellipse endpoints have normalized squared radius < 1;
        # the orange annulus radii are .52 and 1.15.
        for x,y in [(Q("-3.35"),Q("-.3")),(Q("-1.65"),Q("-.65"))]:
            self.assertLess(((x+Q("2.5"))/Q("1.3"))**2 + ((y+Q(".4"))/Q(".88"))**2,1)
        self.assertTrue(Q(".52") < Q(".9") < Q("1.15"))
        hull=[(Q(x),Q(y)) for x,y in [('0','0'),('3.4','.2'),('2.9','1.8'),('1.2','2.4'),('-.5','1.15')]]
        inner=[(Q(x),Q(y)) for x,y in [('.5','.8'),('1.6','1.35'),('2.3','.55')]]
        for i in range(len(hull)):
            a,b=hull[i],hull[(i+1)%len(hull)]
            for p in inner+[hull[j] for j in range(len(hull)) if j not in {i,(i+1)%len(hull)}]:
                self.assertGreater(cross(a,b,p),0)

    def test_source_structure(self):
        source=SOURCE.read_text(encoding="utf-8")
        labels=re.findall(r"\\label\{([^{}]+)\}",source)
        self.assertEqual(len(labels),len(set(labels)))
        self.assertTrue(all(label.startswith("gwy:") for label in labels))
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^{}]+)\}",source))-set(labels))
        self.assertEqual(source.count(r"\begin{proof}"), source.count(r"\end{proof}"))
        self.assertEqual(source.count(r"\begin{przyklad}"),source.count(r"\end{przyklad}"))
        self.assertEqual(source.count(r"\begin{tikzpicture}"),2)
        self.assertNotRegex(source,r"\\(?:q?quad)[A-Za-z]")
        self.assertNotIn(r"\int",source)

if __name__ == "__main__":
    unittest.main()
