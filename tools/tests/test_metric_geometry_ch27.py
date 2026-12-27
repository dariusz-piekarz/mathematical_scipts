"""Finite witness checks for semiconcavity and gradient flow."""
import math
import unittest
from itertools import product
from pathlib import Path

class MetricGeometryCh27(unittest.TestCase):
    def test_semiconcavity_of_squared_distance(self):
        for x,y,z,t in product((-2,0,3),(-1,1,4),(-4,.2,5),(0,.2,.6,1)):
            m=(1-t)*x+t*y
            lhs=.5*(m-z)**2
            rhs=(1-t)*.5*(x-z)**2+t*.5*(y-z)**2-.5*t*(1-t)*(x-y)**2
            self.assertAlmostEqual(lhs,rhs)

    def test_quadratic_gradient_evi(self):
        for p,z,t in product((-3,0,2),(-2,.5,4),(0,.3,1,3)):
            a=p*math.exp(-t)
            lhs=-(a-z)*a
            rhs=-a*a/2+z*z/2-(a-z)**2/2
            self.assertAlmostEqual(lhs,rhs)

    def test_absolute_gradient_evi(self):
        for p,z,t in product((-3,0,2),(-2,.5,4),(0,.3,1,3,4)):
            sign=1 if p>0 else -1
            q=max(abs(p)-t,0)
            a=sign*q
            vel=-sign if q>0 else 0
            self.assertLessEqual((a-z)*vel,-abs(a)+abs(z)+1e-12)

    def test_gradient_contraction(self):
        for x,y,t in product((-4,1,3),(-3,0,5),(0,.1,2.1)):
            self.assertAlmostEqual(abs(math.exp(-t)*x-math.exp(-t)*y),math.exp(-t)*abs(x-y))

    def test_gradient_support(self):
        for a,b,x,y in product((-2,0,4),(-3,1),(-1,0,5),(-2,3)):
            M=math.hypot(a,b)
            derivative=a*x+b*y
            norm=math.hypot(x,y)
            if M>0:
                u,v=a/M,b/M
                self.assertAlmostEqual(derivative,M*(u*x+v*y))
                self.assertLessEqual(derivative,M*norm+1e-12)

    def test_formal_proofs(self):
        path=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("27-*.tex"))
        source=path.read_text()
        for label in ("gmet:thm:alexandrov-differential","gmet:thm:alexandrov-gradient-exists","gmet:thm:alexandrov-gradient-existence","gmet:thm:alexandrov-gradient-stability","gmet:thm:alexandrov-gradient-velocity","gmet:thm:alexandrov-gradient-gh"):
            section=source.split(r"\label{"+label+"}",1)[1]
            self.assertIn(r"\begin{proof}",section.split(r"\end{proof}",1)[0])

if __name__=='__main__':unittest.main()
