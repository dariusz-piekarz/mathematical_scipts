"""Exact and numerical spot checks for symmetrizations and volume products."""
from fractions import Fraction as Q
from itertools import product
from math import pi,comb,gamma,factorial,cos,sin
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'

def hull(points):
    p=sorted(set(points))
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    low=[];high=[]
    for q in p:
        while len(low)>=2 and cross(low[-2],low[-1],q)<=0:low.pop()
        low.append(q)
    for q in reversed(p):
        while len(high)>=2 and cross(high[-2],high[-1],q)<=0:high.pop()
        high.append(q)
    return low[:-1]+high[:-1]

class SymmetrizationTests(unittest.TestCase):
    def test_interval_moment(self):
        for m,l in product(range(-4,5),range(1,6)):
            m,l=Q(m),Q(l)
            moment=((m+l/2)**3-(m-l/2)**3)/3
            self.assertEqual(moment,l*m*m+l**3/12)
            self.assertGreaterEqual(moment,l**3/12)
            self.assertEqual(moment==l**3/12,m==0)

    def test_steiner_illustration_geometry(self):
        for i in range(-10,11):
            x=Q(i,10)
            a=Q(-8,10)+(x+1)*Q(35,100)
            b=Q(35,100)+(x+1)*Q(35,100)
            self.assertEqual(b-a,Q(115,100))
            self.assertEqual((b-a)/2,Q(575,1000))

    def test_difference_triangle(self):
        tri=[(0,0),(1,0),(0,1)]
        diff=hull([(x-u,y-v) for (x,y),(u,v) in product(tri,repeat=2)])
        area=Q(abs(sum(x*y2-y*x2 for (x,y),(x2,y2) in zip(diff,diff[1:]+diff[:1]))),2)
        self.assertEqual(area,3)
        self.assertEqual(area/Q(1,2),comb(4,2))

    def test_beta_integral_binomial(self):
        for d in range(1,9):
            # Expand s^d(1-s)^(d-1) and integrate monomials exactly.
            integral=sum(Q((-1)**k*comb(d-1,k),d+k+1) for k in range(d))
            self.assertEqual(d*integral,Q(1,comb(2*d,d)))

    def test_simplex_polar_vertices(self):
        for d in range(2,7):
            z=[Q(1,d+1)]*d
            vertices=[[d+1]*d]+[[-(d+1) if i==j else 0 for i in range(d)] for j in range(d)]
            for y in vertices:
                zy=sum(a*b for a,b in zip(z,y))
                self.assertLessEqual(-zy,1)
                self.assertTrue(all(v-zy<=1 for v in y))
            self.assertTrue(all(sum(y[i] for y in vertices)==0 for i in range(d)))
            self.assertEqual(Q((d+1)**(d+1),factorial(d)**2),Q((d+1)**(d+1),factorial(d))/factorial(d))

    def test_ellipsoid_volume_product(self):
        # Ellipse and its polar, using independent axis lengths.
        for a,b in product((.25,1,2,4),repeat=2):
            self.assertAlmostEqual((pi*a*b)*(pi/a/b),pi*pi,places=12)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:23];s=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'23')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        self.assertIn('10.1007/BF01199119',s)
        self.assertIn('10.1007/BF01388911',s)
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9]|[A-Z])')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+300])
