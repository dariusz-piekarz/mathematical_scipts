"""Finite exact witnesses for conjugate calculus and infimal convolution."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class ConjugateCalculusTests(unittest.TestCase):
    def test_quadratic_infimal_convolution(self):
        for a,b,x,y in product((Q(1),Q(2),Q(3)),(Q(1),Q(2),Q(3)),range(-4,5),range(-4,5)):
            optimum=a*b*x*x/(2*(a+b));z=b*x/(a+b)
            self.assertEqual(a*y*y/2+b*(x-y)**2/2-optimum,(a+b)*(y-z)**2/2)
            self.assertEqual(a*z*z/2+b*(x-z)**2/2,optimum)

    def test_quadratic_sum_conjugate(self):
        for a,b,p,q in product((Q(1),Q(2)),(Q(1),Q(3)),range(-5,6),range(-5,6)):
            target=Q(p*p,2*(a+b));opt=Q(a*p,a+b)
            self.assertGreaterEqual(Q(q*q,2*a)+Q((p-q)**2,2*b),target)
            self.assertEqual(Q(opt*opt,2*a)+Q((p-opt)**2,2*b),target)

    def test_nonattainment_sqrt_conjugate(self):
        for q in range(-10,0):
            q=Q(q);t=-1/(2*q);star=-1/(4*q)
            self.assertEqual(q*t*t+t,star)
            for u in [Q(i,10) for i in range(21)]:
                self.assertLessEqual(q*u*u+u,star)

    def test_nonclosed_minkowski_sum(self):
        for s in [Q(1,n) for n in range(1,30)]:
            c=(s,1/s)
            self.assertEqual(c[0]*c[1],1)
            d=(0,-1/s)
            self.assertEqual((c[0]+d[0],c[1]+d[1]),(s,0))
            self.assertGreater(s,0)

    def test_affine_chain_absolute(self):
        for a,b,q,x in product((Q(1),Q(-2),Q(3)),range(-4,5),[Q(i,4) for i in range(-4,5)],range(-7,8)):
            p=q*a
            self.assertLessEqual(p*x-abs(a*x+b),-q*b)
            z=-Q(b,a)
            self.assertEqual(p*z-abs(a*z+b),-q*b)

    def test_marginal_quadratic(self):
        for x,y,p,q in product(range(-4,5),repeat=4):
            self.assertEqual(Q((x-y)**2+y*y,2)-Q(x*x,4),(Q(y)-Q(x,2))**2)
            z,w=2*p+q,p+q
            self.assertEqual(p*z+q*w-Q((z-w)**2+w*w,2),p*p+p*q+Q(q*q,2))

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:14];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'14')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
