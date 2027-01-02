"""Finite witness checks for comparison curves (not proof verification)."""
import math
import unittest
from itertools import product
from pathlib import Path

class MetricGeometryCh28(unittest.TestCase):
    def test_model_modified_distance(self):
        for k,r in product((-2.,0.,1.),(.1,.4,.8)):
            if not k:
                m=r*r/2;s=r;c=1
            elif k>0:
                a=math.sqrt(k);c=math.cos(a*r);s=math.sin(a*r)/a;m=(1-c)/k
            else:
                a=math.sqrt(-k);c=math.cosh(a*r);s=math.sinh(a*r)/a;m=(1-c)/k
            self.assertAlmostEqual(c,1-k*m)
            self.assertAlmostEqual(c*c+k*s*s,1)

    def test_reflection(self):
        for q,a,b,t in product((0,1,3),(-3,-.2,0),(0,1,4),(0,.2,.6,1)):
            f=lambda x:-q*abs(x)+q*q/2
            self.assertGreaterEqual(f((1-t)*a+t*b)+1e-12,(1-t)*f(a)+t*f(b))

    def test_circle_collapse(self):
        for j,q,t in product((1,2,7,30),(.1,.2),(-.1,.4,1.)):
            u=j*(t-q);d=abs(u-round(u))/j
            self.assertLessEqual(d,1/(2*j)+1e-12)
            self.assertAlmostEqual(.5*d*d-.5*t*t,min(-(q+m/j)*t+.5*(q+m/j)**2 for m in range(round(u)-2,round(u)+3)))

    def test_cone_projection(self):
        for c,t in product((.1,1,2),(-2,-.4,0,.7,3)):
            r=math.hypot(c,t)
            x=math.atan(t/c)
            self.assertAlmostEqual(r*math.sin(x),t)
            self.assertAlmostEqual(r*math.cos(x),c)
            self.assertAlmostEqual((t/r)**2+r*r*(c/(t*t+c*c))**2,1)

    def test_formal_proofs(self):
        p=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("28-*.tex"))
        s=p.read_text()
        for label in ("gmet:thm:qg-one-sided-velocity","gmet:thm:qg-speed-convergence","gmet:thm:qg-cone-radial-quadratic"):
            self.assertIn(r"\begin{proof}",s.split(r"\label{"+label+"}",1)[1].split(r"\end{proof}",1)[0])
