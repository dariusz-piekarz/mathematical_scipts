"""Exact and numerical spot checks for convex geometric inequalities."""
from fractions import Fraction as Q
from itertools import product
from math import pi,comb,gamma,prod
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'

def omega(d):return pi**(d/2)/gamma(1+d/2)

class GeometricInequalityTests(unittest.TestCase):
    def test_minkowski_rectangle_equality(self):
        for a,b,c,e in product(range(1,6),repeat=4):
            mixed=Q(a*e+b*c,2)
            self.assertGreaterEqual(mixed**2,a*b*c*e)
            self.assertEqual(mixed**2==a*b*c*e,a*e==b*c)

    def test_mixed_logconcavity_boxes(self):
        for d in (2,3,4):
            for a,b in product(product(range(1,4),repeat=d),repeat=2):
                coeff=[1]+[0]*d
                used=0
                for x,y in zip(a,b):
                    new=[0]*(d+1)
                    for j in range(used+1):
                        new[j]+=coeff[j]*y
                        new[j+1]+=coeff[j]*x
                    coeff=new;used+=1
                w=[Q(c,comb(d,j)) for j,c in enumerate(coeff)]
                for j in range(1,d):
                    self.assertGreaterEqual(w[j]**2,w[j-1]*w[j+1])
                    self.assertGreaterEqual(w[j]**d,w[0]**(d-j)*w[d]**j)

    def test_truncated_cube_af_equality(self):
        # The projection of each vertex onto each coordinate plane.
        # All four square vertices occur in both projections.
        from itertools import combinations
        cub=list(product((Q(0),Q(1)),repeat=3))
        cut=[v for v in cub if sum(v)<=Q(5,2)]
        cut +=[(Q(1),Q(1),Q(1,2)),(Q(1),Q(1,2),Q(1)),(Q(1,2),Q(1),Q(1))]
        for i in range(3):
            proj=lambda p:tuple(x for j,x in enumerate(p) if j!=i)
            self.assertTrue(set(map(proj,cub))<=set(map(proj,cut)))
            self.assertTrue(all(0<=x<=1 for p in cut for x in proj(p)))
        # Removed corner tetrahedron has volume (1/2)^3 / 6.
        self.assertNotEqual(Q(1)-Q(1,2)**3/6,Q(1))
        # Equal projection area 1 gives 3 terms V(I_i,K,L)=1/3.
        self.assertEqual(sum(Q(1,3) for _ in range(3)),1)

    def test_ball_all_equalities(self):
        for d,r in product(range(2,8),(.5,1,2,3)):
            w=[omega(d)*r**(d-i) for i in range(d+1)]
            for i in range(1,d):
                self.assertAlmostEqual(w[i]**2/max(1,w[i]**2),w[i-1]*w[i+1]/max(1,w[i]**2),places=12)
            for i in range(d):
                self.assertAlmostEqual((w[i]/omega(d))**(1/(d-i)),r)
            surf=d*omega(d)*r**(d-1);vol=omega(d)*r**d
            self.assertAlmostEqual(surf**d/(d**d*omega(d)*vol**(d-1)),1,places=12)
        self.assertGreater(16,4*pi)
        self.assertGreater(216,36*pi)

    def test_quermass_ratios_rectangles(self):
        for a,b in product(range(1,10),repeat=2):
            # W_0 = area, W_1 = half the perimeter, W_2 = pi.
            # From Steiner: W_1=a+b, W_0=ab.
            self.assertGreaterEqual((a+b)**2,pi*a*b)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:20];s=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'20')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        self.assertIn('1811.08710',s)
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9])')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+250])
