"""Exact and numerical spot checks for geometry of numbers."""
from fractions import Fraction as Q
from itertools import product
from math import factorial,prod,sqrt
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'

class GeometryOfNumbersTests(unittest.TestCase):
    def test_dual_lattice_matrix(self):
        for a,b,c,d in product(range(-2,3),repeat=4):
            det=a*d-b*c
            if det==0:continue
            columns=[(a,c),(b,d)]
            dual=[(Q(d,det),Q(-b,det)),(Q(-c,det),Q(a,det))]
            for i,j in product(range(2),repeat=2):
                self.assertEqual(sum(x*y for x,y in zip(columns[i],dual[j])),int(i==j))

    def test_blichfeldt_threshold_grid(self):
        # Rectangle of area > 1, each axis length > 1, has a duplicate modulo Z².
        for a,b in product((Q(11,10),Q(3,2),Q(17,10)),repeat=2):
            self.assertGreater(a*b,1)
            p=(Q(1,20),Q(1,20));q=(p[0]+1,p[1])
            self.assertTrue(0<p[0]<q[0]<a and 0<p[1]<b)
            self.assertEqual((q[0]-p[0],q[1]-p[1]),(1,0))

    def test_second_minima_rectangles(self):
        for d in range(1,5):
            for lengths in product((Q(1,2),Q(1),Q(3,2)),repeat=d):
                minima=sorted(1/a for a in lengths)
                volume=2**d*prod(lengths)
                self.assertEqual(volume*prod(minima),2**d)
                self.assertGreaterEqual(volume*prod(minima),Q(2**d,factorial(d)))

    def test_henk_intermediate_inequalities_boxes(self):
        # Order box half-widths decreasingly, so adapted flag is standard.
        for d in range(2,5):
            for widths in product((Q(1),Q(2),Q(3)),repeat=d):
                widths=sorted(widths,reverse=True)
                minima=[1/a for a in widths]
                for n in (1,3):
                    def vol(lam):
                        side=[lam*a for a in widths]
                        return prod(min((2*n+1)*length,2*n+length) for length in side)
                    for i in range(d-1):
                        self.assertGreaterEqual(vol(minima[i+1]),(minima[i+1]/minima[i])**(d-i-1)*vol(minima[i]))

    def test_dirichlet_simultaneous(self):
        for a,b in ((sqrt(2),sqrt(3)),(.31,.77),(3.141592653589793,2.718281828459045)):
            for qmax in (2,3,4,5):
                found=any(max(abs(q*a-round(q*a)),abs(q*b-round(q*b)))<=1/qmax+1e-12
                          for q in range(1,qmax*qmax+1))
                self.assertTrue(found)

    def test_triangular_lattice_minima(self):
        for m,n in product(range(-10,11),repeat=2):
            if m or n:self.assertGreaterEqual(m*m+m*n+n*n,1)
        self.assertEqual([(m*m+m*n+n*n) for m,n in ((1,0),(0,1))],[1,1])
        self.assertAlmostEqual(sqrt(3)/2*sqrt(3)/2,.75)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:25];s=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'25')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        self.assertIn('math/0204158',s)
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9]|[A-Z])')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+300])
