"""Finite exact and numerical checks for Fenchel conjugates."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class FenchelConjugateTests(unittest.TestCase):
    def test_quadratic_young(self):
        for x,p,mu in product([Q(i,3) for i in range(-9,10)],[Q(i,4) for i in range(-8,9)],(Q(1),Q(2),Q(3,2))):
            gap=mu*x*x/2+p*p/(2*mu)-p*x
            self.assertEqual(gap,mu*(x-p/mu)**2/2)
            self.assertEqual(gap==0,x==p/mu)

    def test_quadratic_matrix(self):
        # Q=[[2,1],[1,2]], Q^-1=[[2,-1],[-1,2]]/3
        f=lambda x,y:x*x+x*y+y*y
        for x,y,p,q in product(range(-3,4),repeat=4):
            u,v=Q(2*p-q,3),Q(2*q-p,3)
            star=Q(p*u+q*v,2)
            self.assertEqual(star-(p*x+q*y-f(x,y)),f(x-u,y-v))
            self.assertEqual(p*u+q*v-f(u,v),star)

    def test_nonattainment_c0_witness(self):
        for m in range(1,20):
            val=sum(Q(1,2**n) for n in range(1,m+1))
            self.assertEqual(val,1-Q(1,2**m))
            self.assertLess(val-Q(1,2),Q(1,2))

    def test_exponential_entropy(self):
        for p in (0.01,.1,.5,1,2,5,10):
            star=p*math.log(p)-p
            self.assertAlmostEqual(p*math.log(p)-math.exp(math.log(p)),star)
            for x in range(-6,7):
                self.assertLessEqual(p*x-math.exp(x),star+1e-10)
        for x in range(-5,6):
            p=math.exp(x)
            self.assertAlmostEqual(x*p-(p*math.log(p)-p),math.exp(x),places=9)

    def test_log_barrier(self):
        for p in (-5,-2,-1,-.5,-.05):
            star=-1-math.log(-p)
            self.assertAlmostEqual(p*(-1/p)+math.log(-1/p),star)
            for x in (.01,.1,.2,1,2,5,10,20):
                self.assertLessEqual(p*x+math.log(x),star+1e-12)

    def test_affine_transforms(self):
        for p,a,u,b,c in product(range(-3,4),range(-2,3),range(-2,3),(-1,1),(Q(1),Q(2))):
            x=u+Q(p-a,c)
            expected=Q((p-a)**2,2*c)+(p-a)*u-b
            value=p*x-(c*(x-u)**2/2+a*x+b)
            self.assertEqual(value,expected)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:11];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'11')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
