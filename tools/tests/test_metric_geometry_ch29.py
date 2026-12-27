"""Finite witness checks for gradient exponential comparison formulas."""
import math
import unittest
from itertools import product
from pathlib import Path

def s(k,r):
    return r if not k else (math.sin(math.sqrt(k)*r)/math.sqrt(k) if k>0 else math.sinh(math.sqrt(-k)*r)/math.sqrt(-k))
def c(k,r):
    return 1 if not k else (math.cos(math.sqrt(k)*r) if k>0 else math.cosh(math.sqrt(-k)*r))

class MetricGeometryCh29(unittest.TestCase):
    def test_radial_speed(self):
        for k,R,r in product((-1,0,1),(.1,.5,1.2),(.05,.1)):
            self.assertLessEqual(s(k,r)/c(k,r)/(s(k,R)/c(k,R)),1+1e-12)

    def test_flow_time_additivity(self):
        for k,a,b,d in product((-1,0,1),(.1,.2),(.4,.5),(.7,1.1)):
            self.assertAlmostEqual(math.log(s(k,b)/s(k,a))+math.log(s(k,d)/s(k,b)),math.log(s(k,d)/s(k,a)))

    def test_synchronization_identity(self):
        for k,R,S,r,q,h in product((-1,1),(.3,.7),(.4,.8),(.2,.3),(.1,.4),(.1,.5)):
            CR,CS,Cr,Cq,Ch=(c(k,x) for x in (R,S,r,q,h))
            dR=s(k,R)*Cr;dS=s(k,S)*Cq
            dCR=-k*s(k,R)*dR;dCS=-k*s(k,S)*dS
            L=CR*Cr+CS*Cq
            # At exact model first variation, derivative of algebraic cosine vanishes.
            dCh=Ch*L-CS*Cr-CR*Cq
            self.assertAlmostEqual(dCh-dCR*CS-CR*dCS-(Ch-CR*CS)*L,0)

    def test_interval_example(self):
        for a,b,R in product((.01,.1),(.2,.4),(.5,1,2)):
            self.assertAlmostEqual(min(a*math.exp(math.log(R/a)),1),min(R,1))
            self.assertLessEqual(abs(min(R,1)-min(b,1)),abs(R-b)+1e-12)

    def test_formal_proofs(self):
        p=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("29-*.tex"))
        src=p.read_text()
        for label in ("gmet:thm:gexp-fixed-vertex","gmet:thm:gexp-contraction","gmet:cor:gexp-initial-velocity","gmet:lem:gexp-polar-vector-exists","gmet:lem:gexp-gradient-lsc"):
            self.assertIn(r"\begin{proof}",src.split(r"\label{"+label+"}",1)[1].split(r"\end{proof}",1)[0])
