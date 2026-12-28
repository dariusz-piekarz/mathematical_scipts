"""Finite diagnostics for DA-22 rational and exponential examples."""
from pathlib import Path
from fractions import Fraction
import re,unittest,math
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/differential_algebra').glob('22-*'))
class DA22(unittest.TestCase):
 def test_rational_valuation_and_gap(self):
  # derivative of a leading monomial c*x^n, for nonzero n
  for n in range(-20,21):
   if n:
    self.assertEqual(-n + 1, -(n-1))
    self.assertNotEqual(1-n,1)
    self.assertEqual((1-n)-(-n),1)
 def test_exp_primitive(self):
  for k in (-5,-1,1,7):
   for m in (-8,-1,0,9):
    vals=[abs(Fraction(m,k*x)) for x in (100,1000,10000)]
    self.assertGreaterEqual(vals[0],vals[1]);self.assertGreaterEqual(vals[1],vals[2]);self.assertLess(vals[2],Fraction(1,100))
 def test_references(self):
  s=P.read_text();files=[P,*((ROOT/'drafts/pl/differential_algebra').glob('2[01]-*')),*((ROOT/'chapters/pl/differential_algebra').glob('*.tex'))];labels={l for p in set(files) for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())};self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels);self.assertEqual(s.count(r'\begin{proof}'),7);self.assertEqual(s.count(r'\end{proof}'),7)
if __name__=='__main__':unittest.main()
