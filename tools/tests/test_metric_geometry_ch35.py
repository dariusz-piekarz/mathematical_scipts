"""Finite checks for the admissible-map geometry; they do not prove the theorems."""
import math
import unittest
from pathlib import Path

class MetricGeometryCh35(unittest.TestCase):
    def test_der_example(self):
        a=[(math.cos(t),math.sin(t)) for t in (0,2*math.pi/3,4*math.pi/3)]
        dot=lambda u,v:sum(x*y for x,y in zip(u,v))
        for i in range(3):
            for j in range(i): self.assertAlmostEqual(dot(a[i],a[j]),-.5)
        self.assertAlmostEqual(abs(a[1][0]*a[2][1]-a[1][1]*a[2][0]),math.sqrt(3)/2)
        self.assertAlmostEqual(-dot(a[1],a[0]),.5)
        self.assertAlmostEqual(-dot(a[2],a[0]),.5)
        self.assertAlmostEqual(sum(x[0] for x in a),0)
        self.assertAlmostEqual(sum(x[1] for x in a),0)

    def test_strict_maximum_midpoint_estimate(self):
        for m,c,k,l,d in ((100,2,2,3,.2),(50,1,3,2,.1),(1000,3,4,5,.05)):
            h=-((m-c*k*l)/4)*d*d
            hy=(h+0)/2+m*d*d/8
            correction=c*k*l*d*d/8
            self.assertAlmostEqual(hy-correction,0)

    def test_formal_proofs(self):
        root=Path(__file__).resolve().parents[2]/'chapters/pl/metric_geometry'
        src=next(root.glob('35-*.tex')).read_text()
        for label in ('gmet:lem:admissible-distance-derivative','gmet:lem:der-coordinate-directions','gmet:thm:admissible-colipschitz','gmet:lem:admissible-strong-concavity','gmet:thm:admissible-key-lemma','gmet:thm:admissible-local-fibration'):
            self.assertIn(r'\begin{proof}',src.split(r'\label{'+label+'}',1)[1].split(r'\end{proof}',1)[0])
