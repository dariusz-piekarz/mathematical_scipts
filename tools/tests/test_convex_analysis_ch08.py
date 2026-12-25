"""Finite exact witnesses for convex subgradients and support functions."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class SubgradientTests(unittest.TestCase):
    def test_absolute_value_subgradients(self):
        for x,y in product(range(-8,9),repeat=2):
            ps=[Q(1)] if x>0 else [Q(-1)] if x<0 else [Q(i,4) for i in range(-4,5)]
            for p in ps:self.assertGreaterEqual(abs(y),abs(x)+p*(y-x))
        for p in (Q(-5,4),Q(5,4)):
            y=-1 if p<0 else 1
            self.assertLess(abs(y),p*y)

    def test_directional_support_max(self):
        for h in range(-12,13):
            ps=[Q(i,4) for i in range(-4,5)]
            self.assertEqual(max(p*h for p in ps),abs(h))
            for t in (Q(1,10),Q(1,100)):
                self.assertEqual(abs(t*h)/t,abs(h))

    def test_relative_line_subgradient(self):
        for x,y,b in product(range(-4,5),range(-4,5),range(-5,6)):
            self.assertGreaterEqual(y*y,x*x+2*x*(y-x)+b*0)
        for x,a in product(range(-4,5),range(-6,7)):
            if a!=2*x:
                h=Q(a-2*x,2)
                self.assertLess((x+h)**2,x*x+a*h)

    def test_boundary_obstruction(self):
        for p in range(-15,16):
            y=Q(1,(abs(p)+1)**2)
            self.assertLess(-Q(1,abs(p)+1),p*y)
        for p,y in product(range(-15,1),range(0,8)):
            self.assertLessEqual(p*y,0)

    def test_norm_max_subgradients(self):
        for p,u,v in product([Q(i,8) for i in range(9)],range(-7,8),range(-7,8)):
            self.assertGreaterEqual(max(abs(u),abs(v)),1+p*(u-1)+(1-p)*(v-1))
        for a,b in product(range(-4,5),repeat=2):
            norm=max(abs(a*u+b*v) for u,v in product((-1,1),repeat=2))
            self.assertEqual(norm,abs(a)+abs(b))

    def test_monotonicity(self):
        for x,y in product(range(-4,5),repeat=2):
            ps=[Q(1)] if x>0 else [Q(-1)] if x<0 else [Q(-1),Q(0),Q(1)]
            qs=[Q(1)] if y>0 else [Q(-1)] if y<0 else [Q(-1),Q(0),Q(1)]
            for p,q in product(ps,qs):self.assertGreaterEqual((p-q)*(x-y),0)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:8];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'08')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        self.assertIn(r'\iota_{[0,+\infty)}',s)
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
