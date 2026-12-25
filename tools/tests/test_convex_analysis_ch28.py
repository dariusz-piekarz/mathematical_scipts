"""Finite exact witnesses for variational inequalities and equilibrium."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def sq(x):return dot(x,x)
def A(x):return (2*x[0]-x[1]-1,x[0]+2*x[1])
def P(x):return (x[0],max(x[1],0))
class VITests(unittest.TestCase):
    def test_complementarity(self):
        for x in product(range(3),repeat=2):
            for a in product(range(-2,3),repeat=2):
                expected=all(v>=0 and u*v==0 for u,v in zip(x,a))
                actual=all(dot(a,sub(y,x))>=0 for y in product(range(4),repeat=2))
                self.assertEqual(expected,actual)
    def test_skew_solution(self):
        x=(Q(1,2),Q(0));self.assertEqual(A(x),(0,Q(1,2)))
        for y in product([Q(i,3) for i in range(-9,10)],[Q(i,3) for i in range(10)]):
            self.assertGreaterEqual(dot(A(x),sub(y,x)),0)
            self.assertGreaterEqual(dot(A(y),sub(y,x)),0)
    def test_projection_contraction(self):
        pts=list(product([Q(i,2) for i in range(-3,4)],[Q(i,2) for i in range(4)]))
        l=Q(1,3)
        T=lambda x:P(tuple(a-l*b for a,b in zip(x,A(x))))
        for x,y in product(pts,repeat=2):
            self.assertLessEqual(sq(sub(T(x),T(y))),(1-4*l+5*l*l)*sq(sub(x,y)))
    def test_kkm_cover_vi(self):
        ys=[(0,0),(1,0),(0,1)]
        for i in range(11):
            for j in range(11-i):
                a=[Q(i,10),Q(j,10),Q(10-i-j,10)]
                x=tuple(sum(w*y[k] for w,y in zip(a,ys)) for k in range(2))
                vals=[dot(A(y),sub(y,x)) for y in ys]
                self.assertGreaterEqual(sum(w*v for w,v in zip(a,vals)),0)
                self.assertTrue(any(v>=0 for w,v in zip(a,vals) if w>0))
    def test_coercive_truncation(self):
        for x in product(range(-4,5),repeat=2):
            if sq(x)>=4:self.assertGreater(dot(A(x),x),0)
    def test_equilibrium_saddle(self):
        # Phi(x,y)=x^2-y^2 +xy, unconstrained saddle (0,0).
        phi=lambda x,y:x*x-y*y+x*y
        for u,v in product(range(-4,5),repeat=2):
            self.assertLessEqual(phi(0,v),phi(0,0))
            self.assertGreaterEqual(phi(u,0),phi(0,0))
            self.assertGreaterEqual(phi(u,0)-phi(0,v),0)
    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:28];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'28')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env,count in [('proof',9),('przyklad',3),('tikzpicture',1)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
