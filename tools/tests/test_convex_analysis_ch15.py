"""Finite exact witnesses for recession, coercivity and minimizers."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class RecessionTests(unittest.TestCase):
    def test_quadratic_secants(self):
        for x,h in product(range(-4,5),repeat=2):
            vals=[Q((x+t*h)**2-x*x,2*t) for t in (1,2,4,8)]
            self.assertEqual(vals,sorted(vals))
            self.assertTrue(all(v==x*h+Q(t*h*h,2) for v,t in zip(vals,(1,2,4,8))))

    def test_norm_recession(self):
        for x,h in product(range(-4,5),repeat=2):
            self.assertEqual(Q(abs(100*h),100),abs(h))
            vals=[Q(abs(x+t*h)-abs(x),t) for t in (1,2,4,8)]
            self.assertEqual(vals,sorted(vals))
            self.assertLessEqual(vals[-1],abs(h))

    def test_recession_exp_and_sum(self):
        for h in (-2,-1,0):
            vals=[(math.exp(t*h)-1)/t for t in (1,2,4,8)]
            self.assertEqual(vals,sorted(vals))
            self.assertLessEqual(vals[-1],0)
        for h in (1,2):
            self.assertGreater((math.exp(8*h)-1)/8,(math.exp(h)-1))

    def test_constrained_minimum(self):
        f=lambda s,t:s*s+math.exp(-t)
        for s,t in product([i/4 for i in range(-8,9)],[i/4 for i in range(-8,5)]):
            self.assertGreaterEqual(f(s,t),math.exp(-1))
        self.assertAlmostEqual(f(0,1),math.exp(-1))
        for t in range(1,10):
            self.assertLess(f(0,t+1),f(0,t))

    def test_zero_recession_unbounded_below(self):
        for n in range(1,20):
            self.assertEqual(-math.sqrt(n*n),-n)
            self.assertEqual(Q(-n,n*n),-Q(1,n))

    def test_coercive_vs_supercoercive(self):
        for r in range(1,15):
            self.assertEqual(Q(r,r),1)
            self.assertEqual(Q(r*r,2*r),Q(r,2))
            self.assertEqual(Q(r*r,2)-r*r+Q(r*r,2),0)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:15];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'15')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
