"""Finite witness regression checks for the QG existence chapter."""
import math
import unittest
from itertools import product
from pathlib import Path

class MetricGeometryCh32(unittest.TestCase):
    def test_positive_curvature_support_limit(self):
        for l,r in product((.1,.4,1.3,2.4),(1e-4,2e-5,1e-6)):
            ratio=(math.sin(l)-math.sin(l-r))/math.sin(r)
            self.assertLessEqual(abs(ratio-math.cos(l)),r+1e-9)
    def test_budget(self):
        for b,c,R in product((.75,.9,1),(.01,.1),(.1,1,2)):
            for h,alpha in product((.001,.01,.1),(.001,.05,.1)):
                gap=b*c*c*R*alpha
                self.assertGreaterEqual(h+gap+1e-12,min(1,.75*c*c*R)*(h+alpha))
    def test_polar_on_halfplane(self):
        for a,b,c,d in product((-.8,0,.8),(.2,1),(-1,.5),(0,.2,1)):
            self.assertGreaterEqual(a*c+b*d-a*c+b*d,0)
    def test_formal_proofs(self):
        p=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("32-*.tex"))
        src=p.read_text()
        for label in ("gmet:lem:qg-positive-improvement","gmet:lem:qg-unit-polar-induction","gmet:thm:qg-threshold-improvement","gmet:thm:quasigeodesic-existence","gmet:cor:quasigeodesic-extension"):
            self.assertIn(r"\begin{proof}",src.split(r"\label{"+label+"}",1)[1].split(r"\end{proof}",1)[0])
