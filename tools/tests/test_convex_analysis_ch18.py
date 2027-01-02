"""Finite exact witnesses for convex Lagrangian duality, Slater and KKT."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class ConvexKKTTests(unittest.TestCase):
    def test_scalar_lagrangian_duality(self):
        for x,lam in product([Q(i,4) for i in range(-8,13)],[Q(i,4) for i in range(13)]):
            L=x*x/2+lam*(1-x)
            d=lam-lam*lam/2
            self.assertEqual(L-d,(x-lam)**2/2)
            if x>=1:self.assertLessEqual(L,x*x/2)
        self.assertEqual(Q(1)-Q(1,2),Q(1,2))

    def test_sensitivity_support(self):
        for u in [Q(i,8) for i in range(-20,21)]:
            H=max(1-u,0)**2/2
            self.assertGreaterEqual(H,Q(1,2)-u)
            if u<1:self.assertEqual(H-(Q(1,2)-u),u*u/2)

    def test_equality_simplex(self):
        for i in range(21):
            x=Q(i,20);y=1-x
            self.assertGreaterEqual((x*x+y*y)/2,Q(1,4))
        for x,y in product(range(-4,5),repeat=2):
            xf,yf=Q(x),Q(y)
            L=(xf*xf+yf*yf)/2-Q(1,2)*(xf+yf-1)
            self.assertGreaterEqual(L,Q(1,4))

    def test_no_slater_dual_nonattainment(self):
        for lam in [Q(i,3) for i in range(1,20)]:
            x=-1/(2*lam)
            self.assertEqual(x+lam*x*x,-1/(4*lam))
            self.assertLess(-1/(4*lam),0)

    def test_perturbation_monotonicity(self):
        for u,v in product([Q(i,8) for i in range(-10,11)],repeat=2):
            if u<=v:self.assertGreaterEqual(max(1-u,0)**2,max(1-v,0)**2)

    def test_complementarity(self):
        for i,j in product(range(10),repeat=2):
            f1=-Q(i);f2=-Q(j)
            for a,b in product(range(4),repeat=2):
                self.assertEqual(a*f1+b*f2==0,a*f1==0 and b*f2==0)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:18];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'18')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
