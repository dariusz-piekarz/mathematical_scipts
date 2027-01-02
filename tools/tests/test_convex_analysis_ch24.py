"""Finite exact witnesses for Moreau envelope and Yosida regularization."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
def soft(x,l):return max(x-l,0)+min(x+l,0)
def E(x,l):
    u=soft(x,l)
    return abs(u)+(x-u)**2/(2*l)
def grad(x,l):return (x-soft(x,l))/l
class MoreauTests(unittest.TestCase):
    def test_huber_gradient_bounds(self):
        for x,y,l in product([Q(i,3) for i in range(-9,10)], [Q(i,3) for i in range(-9,10)],[Q(1,2),Q(1),Q(2)]):
            gap=E(y,l)-E(x,l)-grad(x,l)*(y-x)
            self.assertGreaterEqual(gap,0)
            self.assertLessEqual(gap,(y-x)**2/(2*l))
            self.assertLessEqual(abs(grad(x,l)-grad(y,l)),abs(x-y)/l)
    def test_pointwise_parameter(self):
        for x in [Q(i,5) for i in range(-20,21)]:
            old=E(x,Q(1))
            for n in range(2,31):
                l=Q(1,n);v=E(x,l)
                self.assertGreaterEqual(v,old)
                self.assertLessEqual(v,abs(x))
                self.assertLessEqual(abs(x)-v,l/2)
                old=v
    def test_moreau_duality(self):
        for x,l in product([Q(i,3) for i in range(-9,10)],[Q(1,2),Q(1),Q(3)]):
            p=max(-1,min(1,x/l))
            dual=l*(x/l-p)**2/2  # e_{1/l} indicator of [-1,1]
            self.assertEqual(E(x,l)+dual,x*x/(2*l))
    def test_strong_quadratic(self):
        for x,y,a,l in product(range(-4,5),range(-4,5),[Q(1,2),Q(2)],[Q(1,3),Q(3)]):
            mu=a/(1+l*a);u=x/(1+l*a)
            self.assertEqual(a*u*u/2+(x-u)**2/(2*l),mu*x*x/2)
            self.assertEqual((mu*x-mu*y)*(x-y),mu*(x-y)**2)
    def test_yosida_linear_convergence(self):
        for a,x in product([Q(0),Q(1,2),Q(2),Q(7)],range(-3,4)):
            for n in range(1,25):
                l=Q(1,n);p=a*x/(1+l*a)
                self.assertLessEqual(abs(p-a*x),l*a*a*abs(x))
                self.assertLessEqual(abs(p),abs(a*x))
    def test_yosida_boundary_and_minimal(self):
        # A=N_[0,infty), domain includes zero, zero minimum norm there.
        for x in range(-3,4):
            for n in range(1,25):
                l=Q(1,n);u=max(x,0);p=(x-u)/l
                if x>=0:self.assertEqual(p,0)
                else:self.assertEqual(abs(p),n*abs(x))
                self.assertEqual(x,u+l*p)
        for x in [Q(i,4) for i in range(-8,9) if i]:
            for n in range(1,25):
                p=grad(x,Q(1,n))
                self.assertLessEqual(abs(p),1)
                if Q(1,n)<=abs(x):self.assertEqual(p,x/abs(x))
    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:24];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'24')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env,count in [('proof',6),('przyklad',3),('tikzpicture',1)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
