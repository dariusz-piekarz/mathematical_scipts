"""Finite witness regression checks for polar volume and angular estimates."""
import math
import unittest
from itertools import product
from pathlib import Path

class MetricGeometryCh31(unittest.TestCase):
    def test_model_distance_formula(self):
        for r,s,angle in product((.15,.3,1.),(.2,.6,1.3),(0,.2,1.7,math.pi)):
            for k in (-1,0,1):
                if k==1:
                    h=math.acos(max(-1,min(1,math.cos(r)*math.cos(s)+math.sin(r)*math.sin(s)*math.cos(angle))))
                    a=1-math.cos(h);b=1-math.cos(r-s)+math.sin(r)*math.sin(s)*(1-math.cos(angle))
                elif k==-1:
                    h=math.acosh(max(1,math.cosh(r)*math.cosh(s)-math.sinh(r)*math.sinh(s)*math.cos(angle)))
                    a=math.cosh(h)-1;b=math.cosh(r-s)-1+math.sinh(r)*math.sinh(s)*(1-math.cos(angle))
                else:
                    a=(r*r+s*s-2*r*s*math.cos(angle))/2;b=(r-s)**2/2+r*s*(1-math.cos(angle))
                self.assertAlmostEqual(a,b,places=12)

    def test_cap_inequality(self):
        for alpha,r,theta in product((.0001,.01,.1,math.pi/4),(3*math.pi/4,4*math.pi/5,5*math.pi/6),(0,.2,math.pi/6)):
            cosh=math.cos(alpha)*math.cos(r)+math.sin(alpha)*math.sin(r)*math.cos(theta)
            self.assertGreaterEqual(cosh-math.cos(r)+1e-12,alpha/4)
            self.assertLessEqual(cosh,1e-12)

    def test_annular_slack(self):
        for n,c0 in product(range(2,7),(.0001,.01,.2)):
            Cn=2*5**(n-1);eps=c0/8;delta=c0/(8*(1+2*Cn))
            self.assertGreaterEqual(1-delta-(1+eps-c0)*(1+Cn*delta),c0/2-1e-12)

    def test_flat_cone(self):
        for ell,r in product((.1,math.pi,5.9),(.01,.5,2.1)):
            self.assertAlmostEqual(ell*r*r/2/(r*r),ell/2)

    def test_formal_proofs(self):
        src=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("31-*.tex")).read_text()
        for label in ("gmet:lem:warped-polar-volume","gmet:thm:angular-volume-lsc","gmet:lem:angular-unique-ae","gmet:lem:angular-good-cap","gmet:thm:angular-annular-estimate"):
            self.assertIn(r"\begin{proof}",src.split(r"\label{"+label+"}",1)[1].split(r"\end{proof}",1)[0])
