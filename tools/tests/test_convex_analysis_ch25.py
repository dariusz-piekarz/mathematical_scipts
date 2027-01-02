"""Finite exact and numerical witnesses for Bregman geometry."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
class BregmanTests(unittest.TestCase):
    def test_quadratic_nonmetric(self):
        D=lambda x,y:(x-y)**2/2
        self.assertGreater(D(Q(0),Q(2)),D(Q(0),Q(1))+D(Q(1),Q(2)))
        for x,y in product(range(-6,7),repeat=2):
            self.assertEqual(Q(x*x-y*y,2)-y*(x-y),Q((x-y)**2,2))
    def test_three_point(self):
        f=lambda x:x**4
        df=lambda x:4*x**3
        D=lambda x,y:f(x)-f(y)-df(y)*(x-y)
        for x,y,z in product([Q(i,3) for i in range(-5,6)],repeat=3):
            self.assertGreaterEqual(D(x,y),0)
            self.assertEqual(D(x,z)-D(x,y)-D(y,z),(df(y)-df(z))*(x-y))
            self.assertEqual(D(x,y)+D(y,x),(df(x)-df(y))*(x-y))
    def test_legendre_dual(self):
        f=lambda x:math.exp(x)
        fs=lambda p:p*math.log(p)-p
        for x,y in product([i/5 for i in range(-10,11)],repeat=2):
            p,q=f(x),f(y)
            self.assertAlmostEqual(f(x)-f(y)-q*(x-y),fs(q)-fs(p)-x*(q-p),places=11)
    def test_simplex_normalization(self):
        f=lambda x:sum(t*math.log(t) if t else 0 for t in x)
        def D(x,y):return f(x)-f(y)-sum((1+math.log(b))*(a-b) for a,b in zip(x,y))
        for y in [(1.,2.,3.),(.5,.2,.1),(2.,2.,2.)]:
            p=tuple(t/sum(y) for t in y)
            for i in range(11):
                for j in range(11-i):
                    u=(i/10,j/10,1-(i+j)/10)
                    self.assertGreaterEqual(D(u,y)+1e-12,D(p,y))
                    self.assertAlmostEqual(D(u,y),D(u,p)+D(p,y),places=12)
    def test_log_barrier_scale(self):
        D=lambda x,y:x/y-math.log(x/y)-1
        for x,y,t in product([.2,.5,1.,2.,3.],repeat=3):
            self.assertGreaterEqual(D(x,y)+1e-14,0)
            self.assertAlmostEqual(D(x,y),D(t*x,t*y),places=12)
    def test_bregman_quadratic_reg(self):
        for y,l,c in product(range(-6,7),[Q(1,2),Q(2)],[Q(1),Q(3)]):
            p=Q(y)/(1+l*c)
            self.assertEqual((y-p)/l,c*p)
            F=lambda u:c*u*u/2+(u-y)**2/(2*l)
            self.assertGreater(F(p+1),F(p))
    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:25];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'25')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        self.assertEqual(s.count(r'\int_0^1'),2)
        for env,count in [('proof',6),('przyklad',4),('tikzpicture',1)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
