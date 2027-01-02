"""Exact finite witnesses for convergence and stability of convex functions."""
from fractions import Fraction as Q
from pathlib import Path
import re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class ConvergenceTests(unittest.TestCase):
    def test_indicator_boundary_recovery(self):
        for n in range(1,51):
            for x in (Q(0),Q(1,10),Q(2)):
                y=max(x,Q(1,n))
                self.assertGreaterEqual(y,Q(1,n))
                self.assertLessEqual(abs(y-x),Q(1,n))
            for x in (Q(-1,5),Q(-2)):
                self.assertLess(x,Q(1,n))

    def test_escape_and_uniform_bound(self):
        for n in range(1,51):
            f=lambda x:max(1-x/Q(n),0)
            self.assertEqual(f(n),0)
            self.assertEqual(f(n+1),0)
            self.assertGreater(f(n-Q(1,3)),0)
            for x in [Q(i,4) for i in range(-20,21)]:
                self.assertLessEqual(abs(f(x)-1),abs(x)/n)

    def test_weak_witness(self):
        for n in range(1,51):
            x=[Q(0)]*n;x[-1]=-1
            self.assertEqual(sum(a*a for a in x),1)
            self.assertEqual(x[-1],-1)
            # Fixed finite support linear functionals eventually vanish.
            if n>5:self.assertEqual(sum(x[:5]),0)

    def test_common_strong_convexity_gap(self):
        for n in range(1,31):
            a=Q(1,n);x=a
            f=lambda y:Q(2)*(y-a)**2+Q(1,n)
            self.assertEqual(f(x),Q(1,n))
            for y in (Q(-2),Q(0),Q(2),a+Q(1,n)):
                self.assertEqual(f(y)-f(x),Q(4,2)*(y-x)**2)

    def test_quadratic_regularization(self):
        # f_n(x)=a_n x, z=2, lambda=3; common minorant
        # on bounded interval is not enough; instead f_n=(x-a_n)^2>=0.
        z=Q(2);lam=Q(3);limit=z/(1+2*lam)
        for n in range(1,51):
            a=Q(1,n);v=(z+2*lam*a)/(1+2*lam)
            self.assertEqual(2*(v-a)+(v-z)/lam,0)
            self.assertEqual(abs(v-limit),2*lam*a/(1+2*lam))
            F=lambda x:(x-a)**2+(x-z)**2/(2*lam)
            self.assertEqual(F(v+1)-F(v),1+1/(2*lam))

    def test_epigraph_recovery(self):
        for n in range(1,31):
            for x in (Q(-2),Q(0),Q(1,2),Q(2)):
                f=x*x;r=f+Q(1,3);fn=f+Q(1,n)
                rn=max(fn,r)
                self.assertGreaterEqual(rn,fn)
                self.assertLessEqual(rn-r,Q(1,n))

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:20];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'20')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env,count in [('proof',8),('przyklad',3),('tikzpicture',1)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
