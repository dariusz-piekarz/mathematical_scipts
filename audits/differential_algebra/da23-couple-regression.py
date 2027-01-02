"""Finite checks for the examples of DA-23; not a substitute for proof."""
from pathlib import Path
from itertools import product
import re, unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/differential_algebra').glob('23-*'))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(a,n): return tuple(n*x for x in a)
def psi(a):
    k=next(i for i,x in enumerate(a) if x)
    return tuple(int(i<=k) for i in range(len(a)))
def derivative(a): return add(a,psi(a))
class DA23(unittest.TestCase):
    def test_axioms(self):
        z=(0,)*4
        pts=[x for x in product(range(-1,2),repeat=4) if x!=z]
        for a,b in product(pts,repeat=2):
            c=add(a,b)
            if c!=z: self.assertGreaterEqual(psi(c),min(psi(a),psi(b)))
            if a>z: self.assertGreater(derivative(a),psi(b))
            if z<a<=b: self.assertGreaterEqual(psi(a),psi(b))
            if a<b: self.assertLess(derivative(a),derivative(b))
            self.assertEqual(psi(scale(a,-3)),psi(a))
    def test_integral_and_gap(self):
        # finite vectors include trailing zero; a finite prefix of lambda
        # can be tested for every positive derivative with a nonzero prefix.
        for gamma in product(range(-1,3),repeat=4):
            target=gamma+(0,)
            k=next(i for i,x in enumerate(target) if x!=1)
            alpha=sub(target,tuple(int(i<=k) for i in range(len(target))))
            self.assertEqual(derivative(alpha),target)
        lam=(1,)*5; z=(0,)*5
        for alpha in product(range(-1,2),repeat=5):
            if alpha>z: self.assertGreater(derivative(alpha),lam)
            if alpha!=z and next(i for i,x in enumerate(alpha) if x)<4:
                self.assertLess(psi(alpha),lam)
    def test_references(self):
        s=P.read_text()
        files=list((ROOT/'chapters/pl/differential_algebra').glob('*.tex'))+list(P.parent.glob('2[0-3]-*'))
        labels={l for p in files for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
        self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
        self.assertEqual(s.count(r'\begin{proof}'),8)
        self.assertEqual(s.count(r'\end{proof}'),8)
if __name__=='__main__': unittest.main()
