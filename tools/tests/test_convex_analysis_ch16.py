"""Finite exact witnesses for minimization, weak topology counterexamples."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class BanachMinimizationTests(unittest.TestCase):
    def test_strong_convex_midpoint_and_gap(self):
        for mu,x,y in product((Q(1),Q(2),Q(3)),range(-7,8),range(-7,8)):
            f=lambda x:mu*x*x/2+abs(x)
            self.assertLessEqual(f(Q(x+y,2)),(f(x)+f(y))/2-mu*Q((x-y)**2,8))
            self.assertGreaterEqual(f(y)-f(0),mu*y*y/2)

    def test_tikhonov_scalar(self):
        for a,b,lam in product(range(-4,5),range(-5,6),(Q(1),Q(2),Q(1,2))):
            z=Q(a*b,a*a+lam)
            self.assertEqual(a*(a*z-b)+lam*z,0)
            f=lambda x:Q(a*x-b)**2/2+lam*Q(x)**2/2
            for y in range(-4,5):
                self.assertEqual(f(y)-f(z),(a*a+lam)*(y-z)**2/2)

    def test_c0_infimum(self):
        for n in range(1,30):
            p=1-Q(1,2**n)
            self.assertEqual(Q(1,2)-p,-Q(1,2)+Q(1,2**n))
            self.assertGreater(Q(1,2)-p,-Q(1,2))

    def test_hilbert_weak_lsc_failure(self):
        j0=1
        for n in range(1,20):
            jn=(1-1)**2+Q(1,2**n)
            self.assertGreater(j0,jn)
            self.assertGreater(jn,0)
        self.assertEqual((0-1)**2,1)

    def test_weakstar_failure(self):
        for n in range(1,19):
            x=[0]*n+[1]
            j=(sum(x)-1)**2+Q(sum(abs(v) for v in x)**2,4)
            self.assertEqual(j,Q(1,4))
            self.assertGreater(1,j)

    def test_weak_sublevel_nested_finite_witness(self):
        grid=[Q(i,3) for i in range(-12,13)]
        f=lambda x:(x-1)**2
        k=[x for x in grid if f(x)<=4]
        subsets=[{x for x in k if f(x)<=Q(1,n)} for n in range(1,20)]
        self.assertTrue(all(b<=a for a,b in zip(subsets,subsets[1:])))
        self.assertIn(Q(1),set.intersection(*subsets))

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:16];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'16')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
