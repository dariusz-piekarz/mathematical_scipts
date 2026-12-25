"""Finite exact checks for strong convexity and smooth gradients."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class StrongConvexityTests(unittest.TestCase):
    def test_strong_quadratic_identity(self):
        for x,y,t,mu in product(range(-4,5),range(-4,5),(Q(1,3),Q(1,2),Q(2,3)),(Q(1),Q(2))):
            f=lambda x:mu*x*x/2
            self.assertEqual(f((1-t)*x+t*y),(1-t)*f(x)+t*f(y)-mu*t*(1-t)*(x-y)**2/2)

    def test_uniform_x4_modulus(self):
        for m,h in product([Q(i,3) for i in range(-6,7)],repeat=2):
            gap=((m+h)**4+(m-h)**4)/2-m**4
            self.assertEqual(gap,6*m*m*h*h+h**4)
            self.assertGreaterEqual(gap,h**4)
        for n in range(1,20):
            r=Q(1,n)
            self.assertEqual(((r/2)**4+(-r/2)**4)/2,r**4/16)

    def test_strong_nondifferentiable(self):
        f=lambda x:abs(Q(x))+Q(x)*Q(x)/2
        for x,y,t in product(range(-5,6),range(-5,6),(Q(1,3),Q(1,2),Q(2,3))):
            self.assertLessEqual(f((1-t)*x+t*y),(1-t)*f(x)+t*f(y)-t*(1-t)*(x-y)**2/2)

    def test_quadratic_gradient_bounds_cocoercivity(self):
        mu=Q(1);L=Q(4)
        for h,k in product([Q(i,3) for i in range(-6,7)],repeat=2):
            q=h*h+4*k*k
            grad_norm2=h*h+16*k*k
            norm2=h*h+k*k
            self.assertGreaterEqual(q,mu*norm2)
            self.assertLessEqual(q,L*norm2)
            self.assertGreaterEqual(q,grad_norm2/L)
            self.assertGreaterEqual(grad_norm2,mu*mu*norm2)
            self.assertLessEqual(grad_norm2,L*L*norm2)

    def test_descent_nonlinear_example(self):
        f=lambda x:x*x+.18*math.sin(x)
        df=lambda x:2*x+.18*math.cos(x)
        xs=[i/10 for i in range(-18,19)]
        for x,y in product(xs,repeat=2):
            norm2=(y-x)**2
            remainder=f(y)-f(x)-df(x)*(y-x)
            self.assertGreaterEqual(remainder+1e-12,norm2/2)
            self.assertLessEqual(remainder,3*norm2/2+1e-12)
            self.assertGreaterEqual((df(y)-df(x))*(y-x)+1e-12,(df(y)-df(x))**2/3)

    def test_local_partition_cocoercivity(self):
        # Sum inequalities for arbitrary monotone slopes bounded by L.
        for increments in product((Q(1),Q(2),Q(3)),repeat=4):
            L=Q(3);h=Q(1)
            local=sum(d*d for d in increments)
            self.assertLessEqual(local,L*h*sum(increments))
            self.assertLessEqual(sum(increments)**2,len(increments)*local)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:6];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'06')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9]|[A-Z])')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+320])
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
