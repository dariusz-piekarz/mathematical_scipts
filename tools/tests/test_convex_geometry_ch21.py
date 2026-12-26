"""Exact and numerical spot checks for surface area measure and Minkowski problem."""
from fractions import Fraction as Q
from itertools import product
from math import pi,cos,sin,sqrt,hypot
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'

class MinkowskiProblemTests(unittest.TestCase):
    def test_triangle_atomic_balance(self):
        dirs=[(Q(0),Q(-1)),(Q(-1),Q(0)),(Q(4,5),Q(3,5))]
        w=[3,4,5]
        for u in dirs:self.assertEqual(sum(v*v for v in u),1)
        self.assertEqual(tuple(sum(a*u[i] for a,u in zip(w,dirs)) for i in range(2)),(0,0))
        self.assertEqual(hypot(3,4),5)

    def test_reconstruct_boxes(self):
        for a,b,c in product(range(1,6),repeat=3):
            A,B,C=b*c,a*c,a*b
            self.assertAlmostEqual(sqrt(B*C/A),a)
            self.assertAlmostEqual(sqrt(A*C/B),b)
            self.assertAlmostEqual(sqrt(A*B/C),c)

    def test_facet_variation_boxes(self):
        for a,b,c in product(range(1,5),repeat=3):
            h=Q(1,20)
            # Shift only positive x facet, keep all other inequalities.
            derivative=((a+h)*b*c-(a-h)*b*c)/(2*h)
            self.assertEqual(derivative,b*c)

    def test_balanced_discrete_approximations_circle(self):
        # Centroid vectors of n equal arcs sum to zero.
        for n in (4,8,16,32,64):
            half=pi/n
            vecs=[(2*sin(half)*cos(2*pi*k/n),2*sin(half)*sin(2*pi*k/n)) for k in range(n)]
            self.assertAlmostEqual(sum(x for x,y in vecs),0,places=12)
            self.assertAlmostEqual(sum(y for x,y in vecs),0,places=12)
            mass=sum(hypot(x,y) for x,y in vecs)
            self.assertLessEqual(mass,2*pi+1e-12)
            self.assertLess(2*pi-mass,pi**3/(3*n*n)+1e-12)

    def test_radial_surface_for_circle_and_ellipse(self):
        for a,b in ((1,1),(2,1),(3,2)):
            for k in range(72):
                t=k*2*pi/72
                u=(cos(t),sin(t))
                denom=u[0]**2/a**2+u[1]**2/b**2
                rho=denom**-.5
                dr=-(sin(t)*cos(t)*(1/b**2-1/a**2))*denom**-1.5
                tangent=(-sin(t),cos(t))
                n=tuple((rho*x-dr*y)/hypot(rho,dr) for x,y in zip(u,tangent))
                p=(rho*u[0],rho*u[1]);g=(p[0]/a**2,p[1]/b**2)
                for x,y in zip(n,g):self.assertAlmostEqual(x,y/hypot(*g),places=11)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:21];s=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'21')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9])')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+250])
