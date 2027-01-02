"""Finite exact witnesses for tangent and normal cones and constrained minimization."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class TangentNormalTests(unittest.TestCase):
    def test_disk_radial_steps(self):
        for u,v in product(range(-7,1),range(-7,8)):
            if u<0:
                t=Q(-u,u*u+v*v)
                self.assertLessEqual((1+t*u)**2+(t*v)**2,1)
            elif v!=0:
                for t in (Q(1,10),Q(1,100)):
                    self.assertGreater((1+t*u)**2+(t*v)**2,1)

    def test_disk_polar(self):
        for a,u,v in product(range(0,8),range(-8,1),range(-8,9)):
            self.assertLessEqual(a*u+0*v,0)
        for a,b in product(range(-5,6),repeat=2):
            if b!=0:self.assertGreater(b*(1 if b>0 else -1),0)
            elif a<0:self.assertGreater(-a,0)

    def test_tangent_limit_on_parabola(self):
        for u in range(-8,9):
            for n in range(1,25):
                r=Q(1,n);v=r*u*u
                self.assertEqual(r*v,(r*u)**2)
                if u!=0:self.assertGreater(v,0)
        for u,v in product(range(-4,5),range(1,5)):
            t=Q(v,1+u*u)
            self.assertGreaterEqual(t*v,(t*u)**2)

    def test_rectangle_normals(self):
        for a,b,z1,z2 in product(range(5),range(5),[Q(i,4) for i in range(5)],[Q(i,4) for i in range(9)]):
            self.assertLessEqual(a*(z1-1)+b*(z2-2),0)
        for a,b in product(range(-3,4),repeat=2):
            if a<0:self.assertGreater(a*(0-1)+b*(2-2),0)
            if b<0:self.assertGreater(a*(1-1)+b*(0-2),0)

    def test_constrained_quadratic(self):
        for x,y in product(range(-9,1),range(-9,10)):
            v=Q((x-2)**2+(y-1)**2,2)
            self.assertGreaterEqual(v,2)
            self.assertEqual(v==2,(x,y)==(0,1))
            self.assertGreaterEqual(-2*x,0)

    def test_projection_normal(self):
        for x,y in product(range(-6,7),repeat=2):
            p=min(1,max(-1,x));q=min(2,max(0,y))
            for u,v in product(range(-1,2),range(3)):
                self.assertLessEqual((x-p)*(u-p)+(y-q)*(v-q),0)
                self.assertLessEqual((x-p)**2+(y-q)**2,(x-u)**2+(y-v)**2)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:10];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'10')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
