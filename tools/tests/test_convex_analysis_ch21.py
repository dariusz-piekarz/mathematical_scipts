"""Finite exact witnesses for monotonicity and potential construction."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def J(x):return (-x[1],x[0])
class MonotoneTests(unittest.TestCase):
    def test_strong_scaling_and_sum(self):
        for x,y in product(range(-7,8),repeat=2):
            self.assertGreaterEqual((3*x-3*y)*(x-y),3*(x-y)**2)
            self.assertGreaterEqual((3*x+x**3-3*y-y**3)*(x-y),3*(x-y)**2)
            self.assertEqual(abs(Q(3*x-3*y,3)),abs(x-y))
    def test_skew(self):
        for x in product(range(-4,5),repeat=2):
            self.assertEqual(dot(J(x),x),0)
            self.assertEqual(dot(J(x),J(x)),dot(x,x))
        cycle=[(0,0),(1,0),(0,1)]
        self.assertEqual(sum(dot(J(x),sub(y,x)) for x,y in zip(cycle,cycle[1:]+cycle[:1])),1)
    def test_cyclic_quadratic(self):
        points=list(product(range(-1,2),repeat=2))
        A=lambda x:(2*x[0],3*x[1])
        for c in product(points,repeat=3):
            self.assertLessEqual(sum(dot(A(x),sub(y,x)) for x,y in zip(c,c[1:]+c[:1])),0)
    def test_finite_path_potential(self):
        P=[(0,-1),(1,2)]
        for z in [Q(i,3) for i in range(-9,10)]:
            candidates=[]
            for n in range(5):
                for tail in product(P,repeat=n):
                    c=[P[0],*tail]
                    candidates.append(sum(p*(y-x) for (x,p),(y,q) in zip(c,c[1:]))+c[-1][1]*(z-c[-1][0]))
            self.assertEqual(max(candidates),max(-z,2*z-3))
    def test_finite_potential_subgradients(self):
        f=lambda z:max(-z,2*z-3)
        for z in [Q(i,4) for i in range(-20,21)]:
            for x,p in [(0,-1),(1,-1),(1,0),(1,2)]:
                self.assertGreaterEqual(f(z),f(x)+p*(z-x))
    def test_strong_monotone_cocoercive(self):
        A=lambda x:(2*x[0]-x[1],x[0]+2*x[1])
        for x in product(range(-6,7),repeat=2):
            self.assertEqual(dot(A(x),x),2*dot(x,x))
            self.assertEqual(dot(A(x),A(x)),5*dot(x,x))
            self.assertEqual(dot(A(x),x),Q(2,5)*dot(A(x),A(x))
        )
    def test_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:21];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'21')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env,count in [('proof',6),('przyklad',3),('tikzpicture',1)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
