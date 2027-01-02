"""Finite algebraic diagnostics, separate from the complete written proofs."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('09-*'))
class GOM09(unittest.TestCase):
 def test_normalized_inverse_bounds(self):
  # f(x)=(1+1/8)x satisfies displayed estimates
  for x in map(Fraction,range(-3,4)):
   for y in map(Fraction,range(-3,4)):
    self.assertTrue(Fraction(3,4)*abs(x-y)<=abs(Fraction(9,8)*(x-y))<=Fraction(5,4)*abs(x-y))
 def test_boundary_minimizer_comparison(self):
  for n in range(1,10):
   r=Fraction(3,2)
   self.assertLess(n*(r/(4*n))**2,r*r/4)
   self.assertGreaterEqual(Fraction(3,4)*r-r/(4*n),r/2)
 def test_good_directions_leading_coefficient(self):
  # n=2; det([P'(s)+t e1,(s,1)])=p1+t-s*p2
  for s,p1,p2 in [(1,2,3),(-2,4,0),(Fraction(1,3),2,7)]:
   det=lambda t:p1+t-s*p2
   self.assertEqual(det(2)-det(1),1)
 def test_piecewise_power(self):
  from math import factorial
  for p in range(1,10):
   coeff=1
   for k in range(p):
    coeff*=p+1-k
   self.assertEqual(coeff,factorial(p+1))
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('0[1-9]-*') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),14)
  self.assertEqual(s.count(r'\end{proof}'),14)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
