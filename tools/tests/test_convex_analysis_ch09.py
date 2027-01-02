"""Finite exact witnesses for convex subdifferential calculus."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class SubgradientCalculusTests(unittest.TestCase):
    def test_sum_rule_absolute_quadratic(self):
        f=lambda x:abs(x)+Q(x*x,2)
        for x,y in product(range(-7,8),repeat=2):
            ps=[Q(x+1)] if x>0 else [Q(x-1)] if x<0 else [Q(i,4) for i in range(-4,5)]
            for p in ps:self.assertGreaterEqual(f(y),f(x)+p*(y-x))

    def test_perturbation_support_quadratics(self):
        # inf_z ((z-a)^2+2(z-u-b)^2) = 2/3 (a-b-u)^2
        for a,b,u in product(range(-3,4),repeat=3):
            z=Q(a+2*(u+b),3)
            H=Q(2,3)*(a-b-u)**2
            self.assertEqual((z-a)**2+2*(z-u-b)**2,H)
            H0=Q(2,3)*(a-b)**2;q=-Q(4,3)*(a-b)
            self.assertGreaterEqual(H,H0+q*u)

    def test_affine_chain_absolute(self):
        for a,b,x,y in product(range(-3,4),repeat=4):
            t=a*x+b
            ps=[a] if t>0 else [-a] if t<0 else [Q(a)*Q(i,3) for i in range(-3,4)]
            for p in ps:self.assertGreaterEqual(abs(a*y+b),abs(t)+p*(y-x))

    def test_active_max_and_minimizer(self):
        slopes=((1,0),(0,2),(-1,-1))
        f=lambda x,y:max(a*x+b*y for a,b in slopes)
        for x,y in product(range(-5,6),repeat=2):
            self.assertGreaterEqual(f(x,y),0)
            for i,j in product(range(5),repeat=2):
                if i+j>4:continue
                l=(Q(i,4),Q(j,4),Q(4-i-j,4))
                a,b=(sum(w*s[k] for w,s in zip(l,slopes)) for k in (0,1))
                self.assertGreaterEqual(f(x,y),a*x+b*y)
        self.assertEqual(tuple(sum(w*s[k] for w,s in zip((Q(2,5),Q(1,5),Q(2,5)),slopes)) for k in (0,1)),(0,0))

    def test_approximate_active_supremum(self):
        # sup over finite approximations to affine family, at points away from switching.
        slopes=(Q(-2),Q(1),Q(3));offsets=(Q(0),Q(1),Q(-1))
        for x in [Q(i,4) for i in range(-8,9)]:
            vals=[a*x+b for a,b in zip(slopes,offsets)];f=max(vals)
            for h in range(-3,4):
                p=max(a*h for a,r in zip(slopes,vals) if r==f)
                for t in (Q(1,100),Q(1,1000)):
                    quotient=(max(a*(x+t*h)+b for a,b in zip(slopes,offsets))-f)/t
                    self.assertGreaterEqual(quotient,p)
                    eps=t*t;active=[a*h for a,r in zip(slopes,vals) if f-r<=eps]
                    self.assertGreaterEqual(quotient,max(active)-t)
                for eps in (Q(1,4),Q(1,2),Q(1)):
                    s=max(a*h for a,r in zip(slopes,vals) if f-r<=eps)
                    self.assertLessEqual(p,s)

    def test_nonattainment_supremum(self):
        for x in range(-3,4):
            for j in range(1,20):self.assertLess(Q(x)-Q(1,j),x)
            for e in (Q(1,3),Q(1,20),Q(1,100)):
                j=math.ceil(1/e)
                self.assertLessEqual(Q(1,j),e)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:9];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'09')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
