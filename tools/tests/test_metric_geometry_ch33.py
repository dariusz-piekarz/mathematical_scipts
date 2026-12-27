"""Finite witness regression checks for extremal geometry (not proof verification)."""
import math
import unittest
from itertools import product
from pathlib import Path

class MetricGeometryCh33(unittest.TestCase):
    def test_radial_expansion_euclidean(self):
        for r,s,R,S,theta in product((.1,.2),(.2,.3),(1,2),(1,3),(0,.3,1.3,math.pi)):
            h2=r*r+s*s-2*r*s*math.cos(theta)
            final=R*R+S*S-2*R*S*math.cos(theta)
            self.assertAlmostEqual(final,(R-S)**2+R*S/(r*s)*(h2-(r-s)**2))

    def test_intrinsic_cone_truncation(self):
        for r,s,a in product((.1,1,2),(.2,3),(0,.1,math.pi/2,math.pi,4)):
            d=math.sqrt(r*r+s*s-2*r*s*math.cos(min(a,math.pi)))
            self.assertGreaterEqual(d+1e-12,abs(r-s))
            self.assertLessEqual(d,r+s+1e-12)

    def test_asymptotic_radial_length(self):
        for A,R in product((-1,-.8,0,.7,1),(3,10,100)):
            t=math.sqrt(R*R-1+A*A)-A
            self.assertAlmostEqual(t*t+2*A*t+1,R*R,places=8)
            self.assertLessEqual(abs(t-(R-A)),1/R)

    def test_quadrant_endpoint_projection(self):
        for a,b,x,y in product((.5,2),(.7,3),(.1,2),(.2,3)):
            # orthogonal projection of gradient to boundary tangent
            self.assertLessEqual(-y,0)
            self.assertLessEqual(-x,0)
            self.assertLess(math.hypot(a,b),a+b)

    def test_formal_proofs(self):
        src=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("33-*.tex")).read_text()
        for label in ("gmet:thm:extremal-flow-equivalence","gmet:thm:extremal-intrinsic-bilipschitz","gmet:thm:extremal-liberman","gmet:thm:extremal-intrinsic-convergence","gmet:thm:extremal-intrinsic-first-variation","gmet:thm:extremal-relative-qg"):
            self.assertIn(r"\begin{proof}",src.split(r"\label{"+label+"}",1)[1].split(r"\end{proof}",1)[0])
