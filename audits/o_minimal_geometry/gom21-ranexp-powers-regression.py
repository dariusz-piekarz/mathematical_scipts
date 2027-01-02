"""Finite exact diagnostics for exponent algebra and tower bounds."""
from pathlib import Path
from fractions import Fraction as F
import re,unittest,math
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('21-*'))
class GOM21(unittest.TestCase):
 def test_exponents(self):
  r,s=F(2,3),F(-1,4)
  self.assertEqual(r+s,F(5,12));self.assertEqual(r*s,F(-1,6))
  self.assertEqual(r*(1/r),1)
 def test_tower_dominance(self):
  for x in (1,2,3,4):
   self.assertGreater(math.exp(x),x)
 def test_two_sided_inverse(self):
  for f in (F(1,4),F(2),F(10)):
   b=F(12)
   self.assertLess(abs(f),b)
   self.assertLess(1/abs(f),b)
   self.assertGreater(abs(f),1/b)
 def test_rational_squares(self):
  # the exponent of 2 in 3/2 is odd and the exponent of 3 in 3 is odd.
  self.assertEqual(F(3,2).denominator,2)
  self.assertEqual(F(3).numerator,3)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),8)
  self.assertEqual(s.count(r'\end{proof}'),8)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
