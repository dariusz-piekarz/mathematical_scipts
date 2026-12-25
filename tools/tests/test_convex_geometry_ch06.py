"""Exact regressions of faces, extreme points and exposed points (GWY-06)."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
CHAPTERS=ROOT/"chapters/pl/convex_geometry"

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def n2(x):return dot(x,x)

class FacesTests(unittest.TestCase):
    def test_square_exposed_vertices(self):
        points=list((Q(i,4),Q(j,4)) for i,j in product(range(-4,5),repeat=2))
        for p in product((-1,1),repeat=2):
            for x in points:
                if x==p:self.assertEqual(dot(p,x),2)
                else:self.assertLess(dot(p,x),2)

    def test_tangent_nonexposed_and_approximation(self):
        q=(Q(3,5),Q(4,5)); p=(Q(5,3),0)
        self.assertEqual(n2(q),1)
        self.assertEqual(dot(q,p),1)
        self.assertNotEqual(p,q)
        for k in range(1,151):
            t=Q(1,2)+Q(1,k)
            u=((1-t*t)/(1+t*t),2*t/(1+t*t))
            self.assertEqual(n2(u),1)
            self.assertLess(dot(u,p),1)
            self.assertEqual(dot(u,u),1)
            # Directly verify formula for the tangent endpoint and arc.
            self.assertLess(dot(u,q),1)

    def test_extreme_set_not_closed(self):
        for k in range(1,41):
            t=Q(1,k); p=(0,t,t*t); u=(0,2*t,-1)
            self.assertEqual(dot(u,p),t*t)
            for i,j in product(range(11),repeat=2):
                y,z=Q(i,10),Q(j,10)
                if y*y<=z<=y:
                    self.assertLessEqual(dot(u,(0,y,z)),t*t)
                    if (y,z)!=(t,t*t):
                        self.assertLess(dot(u,(0,y,z)),t*t)
            self.assertEqual(dot(u,(1,0,0)),0)
            self.assertGreater(t*t,0)
        self.assertEqual(tuple((a+b)/Q(2) for a,b in zip((-1,0,0),(1,0,0))),(0,0,0))

    def test_farthest_points_expose(self):
        corners=list(product((-1,1),repeat=2))
        pts=list((Q(i,4),Q(j,4)) for i,j in product(range(-4,5),repeat=2))
        for c in product(range(-3,4),repeat=2):
            p=max(corners,key=lambda x:n2(sub(x,c)))
            a=sub(p,c)
            self.assertNotEqual(a,(0,0))
            for z in pts:
                d=sub(z,p)
                self.assertLessEqual(dot(a,d),-n2(d)/2)
                if z!=p:self.assertLess(dot(a,d),0)

    def test_cube_minkowski_representation(self):
        vertices=list(product((0,1),repeat=3))
        for i,j,k in product(range(9),repeat=3):
            p=(Q(i,8),Q(j,8),Q(k,8))
            weights=[]
            for v in vertices:
                w=Q(1)
                for c,d in zip(p,v):w*=c if d else 1-c
                weights.append(w)
            self.assertEqual(sum(weights),1)
            self.assertTrue(all(w>=0 for w in weights))
            self.assertEqual(tuple(sum(w*v[j] for w,v in zip(weights,vertices)) for j in range(3)),p)

    def test_source_structure(self):
        paths=sorted(CHAPTERS.glob("0[123456]-*.tex"))
        source=paths[-1].read_text(encoding="utf-8")
        labels=re.findall(r"\\label\{([^{}]+)\}","\n".join(p.read_text(encoding="utf-8") for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^{}]+)\}",source))-set(labels))
        self.assertEqual(source.count(r"\begin{proof}"),source.count(r"\end{proof}"))
        self.assertEqual(source.count(r"\begin{przyklad}"),source.count(r"\end{przyklad}"))
        self.assertEqual(source.count(r"\begin{tikzpicture}"),1)
        self.assertNotRegex(source,r"\\(?:q?quad)[A-Za-z]")
        self.assertNotIn(r"\int",source)

if __name__=="__main__":
    unittest.main()
