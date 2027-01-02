"""Finite exact checks and numerical witnesses for Jensen and generalized convexity."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class JensenGeneralizedConvexityTests(unittest.TestCase):
    def test_jensen_extended_finite_support(self):
        for x,y,z in product(range(-3,4),repeat=3):
            for weights in [(Q(1,3),)*3,(Q(1,6),Q(1,3),Q(1,2))]:
                xs=(x,y,z);m=sum(w*a for w,a in zip(weights,xs))
                for f in (abs,lambda a:a**4,lambda a:max(a,a*a+1)):
                    self.assertLessEqual(f(m),sum(w*f(a) for w,a in zip(weights,xs)))
                self.assertEqual(sum(w*a*a for w,a in zip(weights,xs))==m*m,x==y==z)

    def test_strong_jensen_variance(self):
        for x,y,z in product(range(-3,4),repeat=3):
            w=(Q(1,4),Q(1,4),Q(1,2));v=(x,y,z)
            m=sum(a*b for a,b in zip(w,v))
            variance=sum(a*(b-m)**2 for a,b in zip(w,v))
            self.assertEqual(sum(a*b*b for a,b in zip(w,v))-m*m,variance)
            f=lambda a:abs(a)+2*a*a
            self.assertLessEqual(f(m)+2*variance,sum(a*f(b) for a,b in zip(w,v)))

    def test_logconvex_integral_finite_mixture(self):
        for x,y in product(range(-5,6),repeat=2):
            for t in (0.25,0.5,0.75):
                g=lambda u:sum(w*math.exp(a*u) for w,a in ((1.2,-2),(.4,1),(3.,3)))
                self.assertLessEqual(g((1-t)*x+t*y),g(x)**(1-t)*g(y)**t*(1+1e-12))

    def test_logsumexp_bound(self):
        for x in range(-10,11):
            for tau in (.1,.5,1,2):
                v=abs(x)+tau*math.log1p(math.exp(-2*abs(x)/tau))
                self.assertGreaterEqual(v,abs(x))
                self.assertLessEqual(v-abs(x),tau*math.log(2)+1e-12)

    def test_quasiconvex_and_gradient(self):
        for x,y,t in product(range(-5,6),range(-5,6),(Q(1,4),Q(1,2),Q(3,4))):
            self.assertLessEqual(((1-t)*x+t*y)**3,max(x**3,y**3))
            if y**3<=x**3:self.assertLessEqual(3*x*x*(y-x),0)
            f=lambda a:-max(a,0)
            self.assertLessEqual(f((1-t)*x+t*y),max(f(x),f(y)))
        self.assertGreater((-1)**3,((-2)**3+0**3)/2)
        self.assertEqual(-max(-2,0),-max(-1,0))
        self.assertLess(-max(1,0),-max(-1,0))

    def test_logconcavity_with_zero_values(self):
        for x,y,t in product(range(-3,4),range(-3,4),(Q(1,4),Q(1,2),Q(3,4))):
            indicator=lambda a:int(-1<=a<=1)
            self.assertGreaterEqual(indicator((1-t)*x+t*y),indicator(x)*indicator(y))

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:7];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'07')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9]|[A-Z]|\\)')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+320])
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
