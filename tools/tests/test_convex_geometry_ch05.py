"""Exact geometric regressions for support functions, gauges, and polar sets."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
CHAPTERS=ROOT/"chapters/pl/convex_geometry"

def dot(x,y):return sum(a*b for a,b in zip(x,y))
a,b=Q(3,2),Q(1)
def gauge(x):return max(abs(x[0])/a,abs(x[1])/b)
def support(u):return a*abs(u[0])+b*abs(u[1])

class SupportPolarTests(unittest.TestCase):
    def test_rectangle_and_polar_support(self):
        corners=list(product((-a,a),(-b,b)))
        polar_vertices=[(1/a,0),(-1/a,0),(0,1/b),(0,-1/b)]
        points=[(Q(i,4),Q(j,4)) for i,j in product(range(-10,11),repeat=2)]
        for x in points:
            self.assertEqual(max(dot(x,p) for p in corners),support(x))
            self.assertEqual(max(dot(x,p) for p in polar_vertices),gauge(x))
            self.assertEqual(gauge(x)<=1,abs(x[0])<=a and abs(x[1])<=b)
            self.assertEqual(support(x)<=1,all(dot(x,p)<=1 for p in corners))

    def test_sublinearity_and_dual_inequality(self):
        points=list(product(range(-3,4),repeat=2))
        for x,u in product(points,repeat=2):
            s=(x[0]+u[0],x[1]+u[1])
            self.assertLessEqual(gauge(s),gauge(x)+gauge(u))
            self.assertLessEqual(support(s),support(x)+support(u))
            self.assertLessEqual(abs(dot(x,u)),gauge(x)*support(u))

    def test_ellipsoid_diagonal_and_polar(self):
        # A=diag(4,9), K_A has semiaxes 2 and 3.
        for u,v in [(3,4),(5,12),(8,15),(7,24),(0,1),(1,0)]:
            for sx,sy in product((-1,1),repeat=2):
                w=(Q(sx*u,2),Q(sy*v,3))
                n2=u*u+v*v
                # Pythagorean triples ensure exact maximizing point.
                import math
                n=math.isqrt(n2);self.assertEqual(n*n,n2)
                x=(Q(2*sx*u,n),Q(3*sy*v,n))
                self.assertEqual(x[0]**2/4+x[1]**2/9,1)
                self.assertEqual(dot(w,x),n)
                self.assertEqual(4*w[0]**2+9*w[1]**2,n2)
                # The unit-scaled normal lies on the polar boundary.
                z=(w[0]/n,w[1]/n)
                self.assertEqual(4*z[0]**2+9*z[1]**2,1)

    def test_bipolar_singleton_and_unbounded_gauge(self):
        for i in range(-20,41):
            x=Q(i,10)
            if 0<=x<=2:
                for j in range(-30,6):
                    u=Q(j,10)
                    self.assertLessEqual(u*x,1)
            else:
                u=Q(1,2) if x>2 else 2/x
                self.assertLessEqual(2*u,1)
                self.assertGreater(u*x,1)
            # K=(-infinity,1], x in tK iff x<=t for all t>0.
            for j in range(1,11):
                t=Q(j,3)
                self.assertEqual(x<=t,max(x,0)<=t)

    def test_figure_scale_and_polar_weights(self):
        scale=Q(3,2)
        self.assertEqual(scale/a,1)
        self.assertEqual(scale/b,Q(3,2))
        for i,j in product(range(11),repeat=2):
            if i+j>10:continue
            u,v=Q(i,10)/a,Q(j,10)/b
            for sx,sy in product((-1,1),repeat=2):
                self.assertEqual(support((sx*u,sy*v)),Q(i+j,10))

    def test_source_structure(self):
        paths=sorted(CHAPTERS.glob("0[12345]-*.tex"))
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
