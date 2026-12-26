"""Finite exact witnesses for Fenchel-Rockafellar duality and gap examples."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class FenchelRockafellarTests(unittest.TestCase):
    def test_quadratic_primal_dual_values(self):
        for c,x,p in product(range(-5,6),[Q(i,3) for i in range(-9,10)],[Q(i,4) for i in range(-8,9)]):
            primal=(x*x+(x-c)**2)/2
            dual=-p*p-c*p
            self.assertEqual(primal-dual,(x-Q(c,2))**2+(p+Q(c,2))**2)
            self.assertGreaterEqual(primal,dual)

    def test_affine_shift_sign(self):
        for a,b,x,p in product(range(-3,4),range(-3,4),range(-4,5),range(-4,5)):
            primal=Q(x*x+(a*x+b)**2,2)
            dual=p*b-Q((a*p)**2+p*p,2)
            self.assertEqual(primal-dual,Q((x+a*p)**2+(a*x+b-p)**2,2))

    def test_positive_gap_canonical_psd(self):
        for r in range(0,4):
            self.assertEqual((1-r)**2<=0,r==1)
        for t in (Q(1,10),Q(1,100),Q(2),Q(10)):
            s=1/t;r=0
            self.assertEqual(s*t,(1-r)**2)
            for u,v in product(range(-4,5),repeat=2):
                self.assertGreaterEqual(s*u*u+2*u*v+t*v*v,0)
        for p in range(0,5):
            for n in range(1,12):
                self.assertEqual(p*Q(1,n),Q(p,n))

    def test_perturbation_value_jump(self):
        H=lambda u:0 if u<0 else 1 if u==0 else math.inf
        self.assertEqual(H(0),1)
        for n in range(1,30):self.assertEqual(H(-Q(1,n)),0)

    def test_primal_nonattainment(self):
        for n in range(1,12):
            self.assertGreater(math.exp(-n),0)
            self.assertLess(math.exp(-n-1),math.exp(-n))

    def test_dual_nonattainment_sqrt(self):
        for n in range(1,30):
            d=-Q(1,4*n)
            self.assertLess(d,0)
            self.assertGreater(-Q(1,4*(n+1)),d)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:17];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'17')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
