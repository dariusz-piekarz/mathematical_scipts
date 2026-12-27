"""Finite witnesses for topological stability and boundary distinctions."""
import math
import unittest
from itertools import product
from pathlib import Path

class MetricGeometryCh36(unittest.TestCase):
    def test_rectangles_three_limits(self):
        for eps,dx,dy in product((.01,.2,1),(.2,.6,1),(0,.5,1)):
            dy*=eps
            self.assertLessEqual(math.hypot(dx,dy)-dx,eps+1e-12)
            length=2+2*eps
            self.assertAlmostEqual(length/(1+eps),2)
            self.assertLessEqual(length/2*(1-1/(1+eps)),eps+1e-12)

    def test_radial_regularity_at_short_scales(self):
        for b in (1,1.01,1.05,1.1):
            self.assertLessEqual((1+b*b-4)/(2*b),-.5)

    def test_formal_proofs(self):
        root=Path(__file__).resolve().parents[2]/'chapters/pl/metric_geometry'
        src=next(root.glob('36-*.tex')).read_text()
        for label in ('gmet:thm:perelman-parametric-stability','gmet:thm:perelman-stability-sequence','gmet:thm:perelman-pointed-stability','gmet:thm:perelman-topological-tangent-cone','gmet:thm:perelman-boundary-invariant','gmet:thm:perelman-boundary-pointed-convergence','gmet:thm:perelman-boundary-extremal','gmet:cor:perelman-boundary-intrinsic-tangent'):
            self.assertIn(r'\begin{proof}',src.split(r'\label{'+label+'}',1)[1].split(r'\end{proof}',1)[0])
