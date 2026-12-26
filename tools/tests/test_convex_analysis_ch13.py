"""Finite exact/numerical checks for gradients of Legendre conjugates."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class LegendreTests(unittest.TestCase):
    def test_exp_entropy_inverse_gradients(self):
        for x in [i/4 for i in range(-20,21)]:
            p=math.exp(x)
            self.assertAlmostEqual(math.log(p),x,places=12)
            self.assertAlmostEqual(p*(1/p),1,places=12)
            self.assertAlmostEqual(math.exp(x)+p*math.log(p)-p,p*x,places=10)

    def test_log_barrier_inverse(self):
        for x in [Q(i,7) for i in range(1,40)]:
            p=-1/x
            self.assertEqual(-1/p,x)
            self.assertEqual((1/x**2)*(1/p**2),1)

    def test_flat_hessian_inverse(self):
        for x in [Q(i,5) for i in range(-12,13)]:
            p=x**3
            # evaluate inverse using signed real cube root
            v=math.copysign(abs(float(p))**(1/3),float(p))
            self.assertAlmostEqual(v,float(x),places=11)
            self.assertEqual(p*x-x**4/4,3*x**4/4)
        for n in range(1,15):
            p=Q(1,n**3)
            self.assertEqual(Q(1,n)/p,n*n)

    def test_nonlegendre_halfline(self):
        for p in range(-5,6):
            if p<=0:
                for x in range(0,8):self.assertLessEqual(p*x-Q(x*x,2),0)
            else:
                for x in range(0,8):self.assertLessEqual(p*x-Q(x*x,2),Q(p*p,2))
                self.assertEqual(p*p-Q(p*p,2),Q(p*p,2))

    def test_open_gradient_local_sphere_bound(self):
        # f(z)=z²/2, x=p, perturbation |q-p| < eta/(2r)=r/4
        for x,r,sign in product(range(-4,5),[Q(1),Q(2),Q(3,2)],(-1,1)):
            p=Q(x);q=p+sign*r/8;eta=r*r/2
            for z in (x-r,x+r):
                g=lambda z:z*z/2-q*z
                self.assertGreater(g(z)-g(x),eta/2)
            self.assertLess(abs(q-x),r)

    def test_gradient_inverse_matrix(self):
        for x,y in product(range(-6,7),repeat=2):
            p,q=2*x+y,x+2*y
            self.assertEqual(Q(2*p-q,3),x)
            self.assertEqual(Q(2*q-p,3),y)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:13];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'13')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
