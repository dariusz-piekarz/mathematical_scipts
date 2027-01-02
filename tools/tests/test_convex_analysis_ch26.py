"""Finite measure witnesses for integral functionals and duality."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
weights=(Q(1,6),Q(1,3),Q(1,2))
def I(v):return sum(w*x for w,x in zip(weights,v))
class IntegralTests(unittest.TestCase):
    def test_quadratic_dual_selection(self):
        for v in product([Q(i,2) for i in range(-4,5)],repeat=3):
            grid=[Q(i,2) for i in range(-4,5)]
            maximizers=[max(grid,key=lambda x:y*x-x*x/2) for y in v]
            self.assertEqual(tuple(maximizers),v)
            self.assertEqual(I([y*x-x*x/2 for y,x in zip(v,maximizers)]),I([y*y/2 for y in v]))
    def test_nested_finite_maxima(self):
        v=(Q(-1,2),Q(3,2),Q(1))
        grid=[Q(0),Q(1),Q(-1),Q(1,2),Q(-1,2),Q(3,2)]
        old=Q(0)
        for k in range(1,len(grid)+1):
            m=I([max(y*x-x*x/2 for x in grid[:k]) for y in v])
            self.assertGreaterEqual(m,old)
            old=m
        self.assertEqual(old,I([y*y/2 for y in v]))
    def test_pointwise_subgrad(self):
        for u,v in product(product([-1,0,1],repeat=3),product([Q(0),Q(1,2),Q(1)],repeat=3)):
            gap=I([max(x,0)-x*y for x,y in zip(u,v)])
            pointwise=all((y==0 if x<0 else y==1 if x>0 else 0<=y<=1) for x,y in zip(u,v))
            self.assertGreaterEqual(gap,0)
            self.assertEqual(gap==0,pointwise)
    def test_affine_minorant_and_convexity(self):
        f=lambda x:x*x/2-2*x-3
        for x,y in product(range(-10,11),repeat=2):
            self.assertGreaterEqual(f(x),-2*x-3)
            self.assertLessEqual(f(Q(x+y,2)),(f(x)+f(y))/2)
    def test_frechet_remainder(self):
        for u,w in product(product([-2,0,3],repeat=3),product([-1,0,1],repeat=3)):
            gap=I([Q((x+y)**2,2)-Q(x*x,2)-x*y for x,y in zip(u,w)])
            self.assertEqual(gap,I([Q(y*y,2) for y in w]))
    def test_exp_domain_and_constraint(self):
        for n in range(1,20):
            self.assertAlmostEqual(-math.log(math.exp(-n)),n,places=12)
        for u,v in product(product([0,1,2],repeat=3),repeat=2):
            self.assertTrue(all(0<=Q(a+b,2)<=2 for a,b in zip(u,v)))
    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:26];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'26')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        self.assertEqual(s.count(r'\int'),22)
        self.assertEqual(s.count(r'\mathrm d\mu(s)')+s.count(r'\mathrm d\lambda_1(s)')+s.count(r'\mathrm d\lambda_1(t)'),22)
        for env,count in [('proof',5),('przyklad',4),('tikzpicture',0)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
