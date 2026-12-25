"""Finite exact witnesses for model formulation, equivalence and bounds."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/mathematical_programming'
class ModelTests(unittest.TestCase):
    def test_statuses(self):
        for x in range(-10,11):
            self.assertFalse(x>=1 and x<=0)
        for n in range(1,21):
            self.assertLess(-n,0)
            self.assertGreater(Q(1,n),0)
        self.assertEqual(min(x*x for x in range(1,21)),1)
    def test_epigraph_max(self):
        for x,y in product(range(-6,7),repeat=2):
            s=max(2*x-y,1+x+y)
            self.assertTrue(all(v<=s for v in (2*x-y,1+x+y)))
            self.assertFalse(all(v<=s-1 for v in (2*x-y,1+x+y)))
    def test_absolute_value_model(self):
        for r in range(-15,16):
            s=abs(r)
            self.assertLessEqual(-s,r)
            self.assertLessEqual(r,s)
            self.assertFalse(-(s-Q(1,2))<=r<=s-Q(1,2))
    def test_exact_slacks(self):
        for x,y in product(range(-5,6),repeat=2):
            if 2*x-y<=4:
                s=4-(2*x-y)
                self.assertGreaterEqual(s,0)
                self.assertEqual(2*x-y+s,4)
        for x in range(-10,11):
            a,b=max(x,0),min(x,0)
            self.assertEqual(a-(-b),x)
    def test_integer_relaxation(self):
        self.assertEqual(min(x for x in [0,1] if 2*x>=1),1)
        self.assertEqual(min(x for x in [Q(i,20) for i in range(21)] if 2*x>=1),Q(1,2))
    def test_resource_certificate(self):
        for x,y in product([Q(i,6) for i in range(31)],repeat=2):
            if x+2*y>=4 and 2*x+y>=4:
                self.assertGreaterEqual(x+y,Q(8,3))
                if x+y==Q(8,3):
                    self.assertEqual((x,y),(Q(4,3),Q(4,3)))
        x=y=Q(4,3)
        self.assertEqual(x+2*y,4);self.assertEqual(2*x+y,4)
    def test_source_structure(self):
        p=next(DIR.glob('01-*.tex'));s=p.read_text()
        labels=re.findall(r'\\label\{([^{}]+)\}',s)
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\(?:eqref|ref)\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env,count in [('proof',4),('przyklad',4),('tikzpicture',1)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
