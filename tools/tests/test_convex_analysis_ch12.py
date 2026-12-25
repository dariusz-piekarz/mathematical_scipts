"""Finite exact witnesses for biconjugation and closed convex envelopes."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class FenchelMoreauTests(unittest.TestCase):
    def test_quadratic_biconjugate(self):
        for x,p in product([Q(i,3) for i in range(-9,10)],repeat=2):
            self.assertLessEqual(p*x-p*p/2,x*x/2)
        for x in [Q(i,3) for i in range(-9,10)]:
            p=x
            self.assertEqual(p*x-p*p/2,x*x/2)

    def test_endpoint_closure(self):
        for x,p in product([Q(i,10) for i in range(11)],range(-9,10)):
            self.assertLessEqual(p*x-max(0,p-1),x)
            self.assertEqual(x-max(0,1-1),x)
        for n in range(1,20):
            self.assertGreater(Q(-n)*Q(-1,2),0)
            self.assertEqual(n*Q(3,2)-max(0,n-1),Q(n,2)+1)

    def test_indicator_closed_convex_hull(self):
        # two point set {-1,1}; support is abs(p), biconjugate vanishes on hull
        for x,p in product([Q(i,10) for i in range(-10,11)],range(-10,11)):
            self.assertLessEqual(p*x-abs(p),0)
        for n in range(1,20):
            self.assertEqual(n*Q(3,2)-n,Q(n,2))

    def test_triple_conjugate_quadratic_shift(self):
        # f(x)=(x-2)^2/2+1 has f*(p)=p²/2+2p-1
        g=lambda p:Q(p*p,2)+2*p-1
        for p in range(-9,10):
            x=p+2
            self.assertEqual(p*x-(Q((x-2)**2,2)+1),g(p))

    def test_duality_subgradients_norm(self):
        for p,x in product([Q(i,4) for i in range(-4,5)],range(-5,6)):
            support=abs(x)==p*x
            normal=all((q-p)*x<=0 for q in (Q(-1),Q(1)))
            self.assertEqual(support,normal)

    def test_improper_biconjugate_obstruction(self):
        for p,M in product(range(-6,7),range(1,10)):
            x=abs(p)+M+2
            self.assertGreater(p*x+x*x,M)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:12];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'12')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
