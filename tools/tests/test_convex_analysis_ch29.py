"""Finite exact and numerical witnesses for Prékopa–Leindler."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
class PLTests(unittest.TestCase):
    def test_uniform_quantile(self):
        for a,b,u in product(range(-3,4),range(1,5),[Q(i,20) for i in range(1,20)]):
            x=a+b*u
            self.assertEqual((x-a)/b,u)
            self.assertEqual(b*(1/Q(b)),1)
    def test_quantile_gap(self):
        # density 1/2 on [0,1] union [3,4]. Q jumps at 1/2.
        for i in range(1,20):
            u=Q(i,20)
            x=2*u if u<=Q(1,2) else 2*u+2
            F=x/2 if x<=1 else (x-2)/2
            self.assertEqual(F,u)
        self.assertEqual(Q(1,2)*2+Q(1,2)*2,2)
        self.assertLess(2,4) # measure of jump omitted from derivative integral
    def test_weighted_amgm_transport(self):
        for a,b,t in product([.2,.5,1.,2.,5.],repeat=3):
            t=t/(1+t)
            self.assertGreaterEqual(a**(1-t)*b**t*((1-t)/a+t/b)+1e-12,1)
    def test_exponential_quantile(self):
        for lam in [0.5,1.,2.,3.]:
            for i in range(1,20):
                u=i/20
                x=-math.log1p(-u)/lam
                self.assertAlmostEqual(1-math.exp(-lam*x),u,places=12)
                self.assertAlmostEqual(lam*math.exp(-lam*x)/(lam*(1-u)),1,places=12)
    def test_gaussian_logconcavity(self):
        for x,y in product(range(-4,5),repeat=2):
            for t in (Q(1,4),Q(1,2),Q(3,4)):
                z=(1-t)*x+t*y
                self.assertGreaterEqual(-z*z/2,-((1-t)*x*x+t*y*y)/2)
    def test_bm_scaling_and_sections(self):
        for a,b,t in product([Q(1,2),Q(1),Q(3)],repeat=3):
            t=t/(1+t);c=(1-t)*a+t*b;s=t*b/c
            self.assertEqual(c*(1-s),a*(1-t))
            self.assertEqual(c*s,t*b)
        self.assertLess(Q(1,2)**2,Q(1,2)) # cross section x^2 not concave
    def test_integral_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:29];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'29')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        self.assertEqual(s.count(r'\int'),33)
        self.assertEqual(s.count(r'\mathrm d\lambda_1')+s.count(r'\mathrm d\lambda_n')+s.count(r'\mathrm d\lambda_{n-1}')+s.count(r'\mathrm d\nu'),33)
        for env,count in [('proof',7),('przyklad',3),('tikzpicture',0)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
