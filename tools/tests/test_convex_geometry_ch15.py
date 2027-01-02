"""Numeric/exact regressions for radial and support functions and boundary normals."""
from fractions import Fraction as Q
from itertools import product
from math import cos,sin,pi,sqrt,hypot
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def ellipse_rho(a,b,u):return 1/sqrt((u[0]/a)**2+(u[1]/b)**2)
def ellipse_support(a,b,u):return hypot(a*u[0],b*u[1])

class RadialBoundaryTests(unittest.TestCase):
    def test_ellipse_radial_and_polar_support(self):
        for a,b in product(range(1,6),repeat=2):
            for k in range(24):
                u=(cos(k*pi/12),sin(k*pi/12));rho=ellipse_rho(a,b,u)
                self.assertAlmostEqual(rho*ellipse_support(1/a,1/b,u),1,places=12)
                x=(rho*u[0],rho*u[1])
                self.assertAlmostEqual((x[0]/a)**2+(x[1]/b)**2,1,places=12)

    def test_radial_lipschitz(self):
        a,b=3,1;dirs=[(cos(k*pi/24),sin(k*pi/24)) for k in range(48)]
        for u,w in product(dirs,repeat=2):
            self.assertLessEqual(abs(ellipse_rho(a,b,u)-ellipse_rho(a,b,w)),9*hypot(*sub(u,w))+1e-12)

    def test_support_directional_square(self):
        pts=list(product((-1,1),repeat=2))
        for u in product(range(-2,3),repeat=2):
            face=[p for p in pts if dot(u,p)==max(dot(u,q) for q in pts)]
            for v in product(range(-2,3),repeat=2):
                t=Q(1,100);w=tuple(a+t*b for a,b in zip(u,v))
                deriv=(max(dot(w,p) for p in pts)-max(dot(u,p) for p in pts))/t
                self.assertEqual(deriv,max(dot(v,p) for p in face))

    def test_lens_outward_normals(self):
        for k in range(1,16):
            a=k/16;x=(0,sqrt(1-a*a));n1=sub(x,(a,0));n2=sub(x,(-a,0))
            self.assertAlmostEqual(hypot(*n1),1,places=12);self.assertAlmostEqual(hypot(*n2),1,places=12)
            self.assertNotEqual(n1,n2);self.assertGreater(dot(x,n1),0);self.assertGreater(dot(x,n2),0)

    def test_radial_normal_ellipse(self):
        a,b=2,1
        for k in range(64):
            t=k*pi/32;u=(cos(t),sin(t));w=(-sin(t),cos(t));rho=ellipse_rho(a,b,u)
            dr=-(rho**3)*(u[0]*w[0]/(a*a)+u[1]*w[1]/(b*b))
            tangent=tuple(dr*x+rho*y for x,y in zip(u,w));normal=tuple(rho*x-dr*y for x,y in zip(u,w))
            self.assertAlmostEqual(dot(tangent,normal),0,places=10)
            self.assertGreater(dot(normal,u),0)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:15];source=paths[-1].read_text(encoding='utf-8');self.assertEqual(paths[-1].name[:2],'15')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',source))-set(labels))
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(source.count('\\begin{'+env+'}'),source.count('\\end{'+env+'}'))
        self.assertNotRegex(source,r'\\(?:q?quad|sqcup)[A-Za-z]')
        self.assertNotIn(r'\int',source)

if __name__=='__main__':unittest.main()
