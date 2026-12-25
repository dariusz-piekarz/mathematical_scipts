"""Exact scalar / vector tests for resolvents and proximal maps."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
def soft(x,l):return max(x-l,0)+min(x+l,0)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
class ProxTests(unittest.TestCase):
    def test_firm_equivalences(self):
        for x,y in product([Q(i,3) for i in range(-9,10)],repeat=2):
            h=x-y;k=soft(x,Q(1))-soft(y,Q(1))
            self.assertLessEqual(k*k,k*h)
            self.assertLessEqual(k*k+(h-k)**2,h*h)
            self.assertLessEqual((2*k-h)**2,h*h)
            self.assertLessEqual((h-k)**2,(h-k)*h)
    def test_parameter_identity(self):
        for x,l,m in product([Q(i,2) for i in range(-10,11)],[Q(1,2),Q(1),Q(3)],[Q(1,3),Q(2)]):
            u=soft(x,l)
            self.assertEqual(u,soft(m*x/l+(1-m/l)*u,m))
    def test_strong_contraction(self):
        for x,y,a,l in product(range(-3,4),range(-3,4),[Q(1,2),Q(2)],[Q(1,3),Q(2)]):
            J=lambda x:x/(1+l*a)
            self.assertEqual(abs(J(x)-J(y)),abs(x-y)/(1+l*a))
            self.assertEqual(J(0),0)
    def test_soft_threshold(self):
        for x,l in product([Q(i,4) for i in range(-12,13)],[Q(1,2),Q(1),Q(2)]):
            u=soft(x,l);p=(x-u)/l
            if u>0:self.assertEqual(p,1)
            elif u<0:self.assertEqual(p,-1)
            else:self.assertLessEqual(abs(p),1)
            for v in [Q(i,4) for i in range(-8,9)]:
                self.assertLessEqual(abs(u)+(u-x)**2/(2*l),abs(v)+(v-x)**2/(2*l))
    def test_norm_moreau(self):
        for a,l in product([Q(i,5) for i in range(-15,16)],[Q(1),Q(2)]):
            # x=(3a,4a), exact norm 5|a|
            x=(3*a,4*a);n=5*abs(a)
            u=tuple((1-l/n)*v if n>l else Q(0) for v in x)
            p=tuple(v/max(l,n) for v in x)
            self.assertEqual(tuple(v+l*w for v,w in zip(u,p)),x)
            self.assertLessEqual(dot(p,p),1)
            self.assertEqual(dot(p,u),max(n-l,0))
    def test_quadratic_prox(self):
        for x,a,b,l in product(range(-3,4),[Q(0),Q(2)],[-2,1],[Q(1,2),Q(3)]):
            u=(x-l*b)/(1+l*a)
            self.assertEqual(a*u+b+(u-x)/l,0)
            F=lambda z:a*z*z/2+b*z+(z-x)**2/(2*l)
            self.assertGreater(F(u+1),F(u))
    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:23];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'23')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env,count in [('proof',7),('przyklad',5),('tikzpicture',1)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
