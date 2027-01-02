"""Exact geometric regressions for projections and separation (GWY-04)."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
CHAPTERS=ROOT/"chapters/pl/convex_geometry"

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def n2(x):return dot(x,x)

def halfspace_projection(x,a,b):
    lam=Q(max(dot(a,x)-b,0),n2(a))
    return tuple(xx-lam*aa for xx,aa in zip(x,a))

class ProjectionSeparationTests(unittest.TestCase):
    def test_halfspace_formula_and_characterization(self):
        for a,b in product([(1,0),(0,1),(1,2),(-2,1)],[-1,0,2]):
            for x in product(range(-3,4),repeat=2):
                p=halfspace_projection(x,a,b)
                self.assertLessEqual(dot(a,p),b)
                r=sub(x,p)
                self.assertEqual(n2(r),Q(max(dot(a,x)-b,0)**2,n2(a)))
                # z=p plus a negative normal displacement and tangent displacement.
                for t,s in ((-1,-1),(0,2),(-2,1)):
                    z=(p[0]+t*a[0]-s*a[1],p[1]+t*a[1]+s*a[0])
                    self.assertLessEqual(dot(a,z),b)
                    self.assertLessEqual(dot(r,sub(z,p)),0)
                    self.assertGreaterEqual(n2(sub(x,z)),n2(r)+n2(sub(z,p)))

    def test_firm_nonexpansiveness(self):
        grid=list(product(range(-2,3),repeat=2))
        for x,y in product(grid,repeat=2):
            for proj in (lambda p:tuple(max(0,t) for t in p),
                         lambda p:halfspace_projection(p,(2,-1),1)):
                p,q=proj(x),proj(y)
                v=sub(p,q);w=sub(x,y)
                self.assertLessEqual(n2(v),dot(v,w))
                self.assertLessEqual(n2(v),n2(w))

    def test_cone_projection_and_separation(self):
        for x in product(range(-5,6),repeat=2):
            p=tuple(max(0,t) for t in x)
            a=sub(x,p)
            self.assertTrue(all(v<=0 for v in a))
            self.assertEqual(dot(a,p),0)
            for z in [(0,0),(2,3),(10,0),(0,20)]:
                self.assertLessEqual(dot(a,sub(z,p)),0)
                if a!=(0,0):
                    self.assertLess(dot(a,p),dot(a,x))
                    self.assertEqual(dot(a,x)-dot(a,p),n2(a))

    def test_distance_convex_interval(self):
        def dist(x):return max(-x,0,x-1)
        vals=[Q(i,3) for i in range(-9,13)]
        for x,y in product(vals,repeat=2):
            for k in range(5):
                t=Q(k,4)
                self.assertLessEqual(dist((1-t)*x+t*y),(1-t)*dist(x)+t*dist(y))

    def test_no_positive_gap_and_ellipse_figure(self):
        for k in range(2,101):
            c,d=(Q(k),Q(1,k)),(Q(k),Q(0))
            self.assertEqual(c[0]*c[1],1)
            self.assertEqual(n2(sub(c,d)),Q(1,k*k))
            self.assertEqual((1+Q(1,k))-(1-Q(1,k)),Q(2,k))
        center=(Q("-.7"),Q(0));p=(Q(".75"),Q(0));x=(Q("2.42"),Q(0));z=(Q("-1.05"),Q(".65"))
        def ell(u):return ((u[0]-center[0])/Q("1.45"))**2+(u[1]/Q("1.05"))**2
        self.assertEqual(ell(p),1)
        self.assertLess(ell(z),1)
        self.assertGreater(ell(x),1)
        self.assertLessEqual(dot(sub(x,p),sub(z,p)),0)

    def test_source_structure(self):
        files=sorted(CHAPTERS.glob("0[1234]-*.tex"))
        s=files[-1].read_text(encoding="utf-8")
        labels=re.findall(r"\\label\{([^{}]+)\}","\n".join(p.read_text(encoding="utf-8") for p in files))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^{}]+)\}",s))-set(labels))
        self.assertEqual(s.count(r"\begin{proof}"),s.count(r"\end{proof}"))
        self.assertEqual(s.count(r"\begin{przyklad}"),s.count(r"\end{przyklad}"))
        self.assertEqual(s.count(r"\begin{tikzpicture}"),1)
        self.assertNotRegex(s,r"\\(?:q?quad)[A-Za-z]")
        self.assertNotIn(r"\int",s)

if __name__=="__main__":
    unittest.main()
