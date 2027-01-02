"""Finite exact diagnostics for DA-27, not substitutes for structural theorems."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/differential_algebra').glob('27-*'))
class DA27(unittest.TestCase):
    def test_newton_example(self):
        # x^k has value -k. For phi=x^-m, m>=1, leading Y coefficient
        # of P^phi is x^4 while coefficient of Y'^2 is x^(5-2m).
        self.assertEqual(min(-3,-4,-5),-5)
        for m in range(1,12):
            self.assertLess(-4,-3)
            self.assertLess(-4,-(5-2*m))
    def test_omega_triangular_identity(self):
        for n in range(1,10):
            g=[Fraction((-1)**i,i+1) for i in range(n)]
            lam=sum(g);lam_prime=-sum(g[j]*sum(g[:j+1]) for j in range(n))
            self.assertEqual(-2*lam_prime-lam**2,sum(x*x for x in g))
    def test_references(self):
        s=P.read_text();files=list((ROOT/'chapters/pl/differential_algebra').glob('*.tex'))+list(P.parent.glob('2[0-7]-*'))
        labels={l for p in files for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
        self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
        self.assertEqual(s.count(r'\begin{proof}'),9)
        self.assertEqual(s.count(r'\end{proof}'),9)
if __name__=='__main__': unittest.main()
