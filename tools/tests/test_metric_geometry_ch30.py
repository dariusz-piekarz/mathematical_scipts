"""Finite witness regression checks; independent of the mathematical proof audit."""
import math
import unittest
from pathlib import Path
from itertools import product

class MetricGeometryCh30(unittest.TestCase):
    def test_transform_hyperbolic(self):
        for k,a,t in product((.1,1,2),(.0,.3,1.),(1.2,2.1,3.)):
            V=lambda x: math.cosh(k*x)
            sigma=lambda x: math.tanh(k*x)/k
            sh=math.sinh(k*(t-a))/k
            self.assertAlmostEqual(V(a)*V(t)*(sigma(t)-sigma(a)),sh,places=8)
            self.assertAlmostEqual(V(t)/V(a)-k*math.sinh(k*a)/V(a)*sh,math.cosh(k*(t-a)),places=8)

    def test_slowing(self):
        for c,z in product((.1,.4,.7,1),(.01,.3,1.,2.,3.)):
            self.assertLessEqual(c/math.tanh(c*z),1/math.tanh(z)+1e-12)
            self.assertGreaterEqual(c/math.sinh(c*z)+1e-12,1/math.sinh(z))

    def test_weighted_secant(self):
        for L,s,d,x,y in product((-1,0,2),(-2,-1),(1,2),(3,4),(5,6)):
            self.assertLessEqual((d*L+(y-d)*(s-.1))/y,(d*L+(x-d)*s)/x+1e-12)

    def test_chord_estimate(self):
        for l,alpha in product((.01,.1,.4,1),(.01,.04,.1,.25)):
            h=math.acosh(math.cosh(l/2)+math.sinh(l)*math.sinh(l/2)*(1-math.cos(alpha)))
            self.assertLessEqual(h,l/2+l*alpha**2+1e-10)
            self.assertLessEqual(-math.log(1-4*alpha**2),8*alpha**2+1e-12)

    def test_atom(self):
        for q,c in product((0,.2,1,3),(.1,.5,.9)):
            self.assertLessEqual(-c*q-q,0)
            self.assertAlmostEqual(math.log(1)-math.log(c),-math.log(c))

    def test_formal_proofs(self):
        src=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("30-*.tex")).read_text()
        for label in ("gmet:thm:qg-normal-convex-exists","gmet:thm:pre-qg-exists","gmet:lem:pre-qg-chord-loss","gmet:lem:pre-qg-compactness","gmet:lem:pre-qg-tail-replacement"):
            self.assertIn(r"\begin{proof}",src.split(r"\label{"+label+"}",1)[1].split(r"\end{proof}",1)[0])
