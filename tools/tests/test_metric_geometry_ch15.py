"""Finite witness checks for tangent metrics and first variation."""
import math
import unittest,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=next((ROOT/"chapters/pl/metric_geometry").glob("15-*.tex"))
from itertools import product

class MetricGeometryCh15(unittest.TestCase):
    def test_cone_distance_on_plane(self):
        for r,s,angle in product((0,.2,1,3),(0,.5,2),(0,.4,math.pi/2,math.pi)):
            formula=math.sqrt((r-s)**2+4*r*s*math.sin(angle/2)**2)
            direct=math.hypot(r-s*math.cos(angle),s*math.sin(angle))
            self.assertAlmostEqual(formula,direct)

    def test_first_variation_fixed_euclidean_point(self):
        for a,theta in product((.5,1.3,2),(0,.5,1.5,2.4,math.pi)):
            for t in (1e-3,1e-4):
                b=math.hypot(a*math.cos(theta)-t,a*math.sin(theta))
                self.assertLessEqual(abs((b-a)/t+math.cos(theta)),2*t/a)

    def test_first_variation_model_small_side(self):
        for a,theta in product((.3,.8,1.3),(.2,1.2,2.9)):
            t=1e-4
            sphere=math.acos(math.cos(a)*math.cos(t)+math.sin(a)*math.sin(t)*math.cos(theta))
            hyp=math.acosh(math.cosh(a)*math.cosh(t)-math.sinh(a)*math.sinh(t)*math.cos(theta))
            for b in (sphere,hyp):
                self.assertLess(abs((b-a)/t+math.cos(theta)),.001)

    def test_circle_cut_locus(self):
        for t in (.1,.2,.4):
            q=.5
            self.assertAlmostEqual(min(abs(q-t),1-abs(q-t)),q-t)
            self.assertAlmostEqual(min(abs(q+t),1-abs(q+t)),q-t)

    def test_scaled_cosine_law(self):
        for a,b,theta,k in product((.1,.5,1.3,2.),(.1,.6,1.8),(.1,1.3,3.),(-1,1)):
            for t in (.01,.02,.04):
                direct=(a*a+b*b-2*a*b*math.cos(theta))
                if k==1:
                    d=math.acos(max(-1,min(1,math.cos(t*a)*math.cos(t*b)+math.sin(t*a)*math.sin(t*b)*math.cos(theta))))
                else:
                    d=math.acosh(max(1,math.cosh(t*a)*math.cosh(t*b)-math.sinh(t*a)*math.sinh(t*b)*math.cos(theta)))
                self.assertLessEqual(abs((d/t)**2-direct),50*t*t+1e-8)

    def test_scaled_midpoint_interpolation(self):
        for A,B,D,k in product((1.,1.5,2.),(1.,1.5,2.),(.7,1.,1.5),(-1,1)):
            if not abs(A-B)<=D<=A+B:continue
            for t in (.01,.02,.04):
                target=.5*(A*A+B*B)-D*D/4
                if k==1:
                    q=math.acos(max(-1,min(1,(math.cos(t*A)+math.cos(t*B))/(2*math.cos(t*D/2)))))
                else:
                    q=math.acosh(max(1,(math.cosh(t*A)+math.cosh(t*B))/(2*math.cosh(t*D/2))))
                self.assertLessEqual(abs((q/t)**2-target),50*t*t+1e-8)

    def test_candidate_midpoint_defect(self):
        # Exact Hilbert case: squared defect equals squared distance to midpoint.
        v=(2.,-3.);w=(-1.,5.);m=tuple((a+b)/2 for a,b in zip(v,w))
        ds=lambda a,b:sum((x-y)**2 for x,y in zip(a,b))
        for x,y in product(range(-4,5),repeat=2):
            z=(x,y)
            E=.5*ds(v,z)+.5*ds(w,z)-.25*ds(v,w)
            self.assertAlmostEqual(E,ds(m,z))
        for den in (2,5,50,100):
            z=(m[0]+1/den,m[1]-1/den)
            u=(m[0]-1/den,m[1]+1/den)
            self.assertAlmostEqual(math.sqrt(ds(z,u)),math.sqrt(ds(z,m))+math.sqrt(ds(u,m)))

    def test_tangent_cat_proof_present(self):
        s=SOURCE.read_text()
        start=s.index(r"\label{gmet:thm:tangent-cat0}")
        end=s.index(r"\begin{przyklad}[Proste modele",start)
        t=s[start:end]
        self.assertIn(r"\begin{proof}",t)
        self.assertIn(r"\ref{gmet:thm:midpoint-criterion}",t)
        self.assertIn(r"\ref{gmet:thm:cat0-cn}",t)
        self.assertNotIn("To twierdzenie przytaczamy",t)

if __name__=='__main__':unittest.main()
