"""Exact and numerical spot checks for the Brunn--Minkowski chapter."""
from fractions import Fraction as Q
from itertools import product
from math import prod, sqrt
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'

class BrunnMinkowskiTests(unittest.TestCase):
    def test_boxes_and_equality(self):
        for d in (1,2,3,4):
            for a,b in product(product(range(1,4),repeat=d),repeat=2):
                homothetic=all(Q(x,a[0])==Q(y,b[0]) for x,y in zip(a,b))
                for r in (Q(1,4),Q(1,2),Q(3,4)):
                    v=prod((1-r)*x+r*y for x,y in zip(a,b))
                    lhs=float(v)**(1/d);rhs=(1-float(r))*prod(a)**(1/d)+float(r)*prod(b)**(1/d)
                    self.assertGreaterEqual(lhs+1e-12,rhs)
                    self.assertEqual(abs(lhs-rhs)<1e-11,homothetic)

    def test_quantile_argument_product(self):
        for d,a,b,t in product((2,3,5),(0.1,0.25,1,3,10),(0.1,0.25,1,3,10),(.1,.3,.5,.9)):
            lower=((1-t)*a**(1/(d-1))+t*b**(1/(d-1)))**(d-1)
            jac=(1-t)/a+t/b
            self.assertGreaterEqual(lower*jac+1e-12,1)
            self.assertEqual(abs(lower*jac-1)<1e-12,a==b)

    def test_rectangle_slice_quantiles(self):
        # Unit-area rectangles with dimensions (2,.5) and (.5,2).
        for i in range(1,40):
            r=Q(i,40)
            p=r/2;q=2*r
            self.assertEqual(2*p,q/2)
            for t in (Q(1,4),Q(1,2),Q(3,4)):
                z=(1-t)*p+t*q
                width=(1-t)*2+t/2
                jac=(1-t)/2+t*2
                self.assertGreater(width*jac,1)
                self.assertLess(z,jac)

    def test_section_profiles(self):
        for d in range(2,7):
            for i,j in product(range(21),repeat=2):
                r=-1+i/10;s=-1+j/10
                for t in (.15,.5,.85):
                    x=(1-t)*r+t*s
                    self.assertGreaterEqual(sqrt(max(0,1-x*x))+1e-12,(1-t)*sqrt(max(0,1-r*r))+t*sqrt(max(0,1-s*s)))
            self.assertAlmostEqual((Q(1,2)**(d-1))**(1/(d-1)),.5)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:17]
        self.assertEqual(paths[-1].name[:2],'17')
        s=paths[-1].read_text(encoding='utf-8')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9KL]).*')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+200])
