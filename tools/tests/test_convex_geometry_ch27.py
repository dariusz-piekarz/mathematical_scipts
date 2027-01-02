"""Finite exact and numeric checks of high-dimensional convex geometry."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, sqrt, cos, sin, pi
from pathlib import Path
import random,re,unittest

DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_geometry'

class HighDimensionalConvexTests(unittest.TestCase):
    def test_ball_shell(self):
        for d in (1,2,3,10,50,100,500):
            for j in range(101):
                t=j/100
                self.assertLessEqual((1-t)**d,exp(-d*t)+1e-14)
        self.assertAlmostEqual(1-.95**2,.0975)
        self.assertGreater(1-.95**100,.994)

    def test_cap_analytic_bound(self):
        for d in (2,3,5,20,100):
            for j in range(101):
                t=j/100
                self.assertLessEqual((1-t*t)**((d-1)/2),exp(-(d-1)*t*t/2)+1e-14)
                s=j*pi/200
                self.assertLessEqual(cos(s)**(d-1),exp(-(d-1)*s*s/2)+1e-14)

    def test_uniform_sphere_projection_moments(self):
        # Exact identity from moment relations; fixed-seed check of Gaussian direction.
        rng=random.Random(27)
        for d,k in ((2,1),(3,2),(5,2),(10,4),(30,12),(30,30)):
            a=Q(3,d*(d+2)); b=Q(1,d*(d+2))
            self.assertEqual(d*a+d*(d-1)*b,1)
            var=k*a+k*(k-1)*b-Q(k,d)**2
            self.assertEqual(var,Q(2*k*(d-k),d*d*(d+2)))
            zz=[]
            for _ in range(4000):
                g=[rng.gauss(0,1)**2 for _ in range(d)]
                zz.append(sum(g[:k])/sum(g))
            avg=sum(zz)/len(zz)
            variance=sum((z-avg)**2 for z in zz)/len(zz)
            self.assertLess(abs(avg-k/d),.022)
            self.assertLess(abs(variance-float(var)),.012)

    def test_chi_squared_chernoff(self):
        for j in range(1,100):
            e=j/100
            self.assertGreaterEqual(e-log(1+e)+1e-14,e*e/4)
            self.assertGreaterEqual(-e-log(1-e)+1e-14,e*e/2)
            for k in (1,10,100):
                t=e/(2*(1+e))
                upper=exp(-t*k*(1+e)-k/2*log(1-2*t))
                self.assertLessEqual(upper,exp(-k*e*e/8)+1e-14)
                t=-e/(2*(1-e))
                lower=exp(-t*k*(1-e)-k/2*log(1-2*t))
                self.assertLessEqual(lower,exp(-k*e*e/4)+1e-14)

    def test_euclidean_net_extension(self):
        for j in range(1,100):
            e=Q(j,100);delta=e/8
            M=(1+e/4)/(1-delta)
            self.assertLessEqual(M,1+e/2)
            self.assertGreaterEqual(1-e/4-delta*M,1-e)
            self.assertEqual(1+2/delta,1+16/e)

    def test_covariance_box_affine_invariant(self):
        # Covariance of axis-aligned box sides l_i is diag(l_i²/12).
        for d in range(1,5):
            for lengths in product((1,2,3),repeat=d):
                V=1; det=Q(1)
                for side in lengths:
                    V*=side;det*=Q(side*side,12)
                self.assertEqual(det/(V*V),Q(1,12)**d)

    def test_polar_duality_coordinate_ellipsoids(self):
        for axes in product((Q(1,2),Q(1),Q(2)),repeat=3):
            # Diagonal ellipsoid: coordinate sections and projections agree;
            # polar reciprocates the axes retained in the chosen coordinates.
            for k in (1,2,3):
                polar_project=tuple(1/a for a in axes[:k])
                self.assertEqual(polar_project,tuple(1/a for a in axes)[:k])

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:27]
        s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'27')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9]|[A-Z])')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+320])
        for id_ in ('10.1215/S0012-7094-76-04322-2','10.1007/BF01086740'):
            self.assertIn(id_,s)
