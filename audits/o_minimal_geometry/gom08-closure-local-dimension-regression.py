"""Finite exact diagnostics for frontier examples and parameter formulas."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('08-*'))
class GOM08(unittest.TestCase):
 def test_axis_segment(self):
  axis={(Fraction(i,10),0) for i in range(1,10)}
  endpoints={(0,0),(1,0)}
  self.assertFalse(axis & endpoints)
  self.assertEqual(len(endpoints),2)
 def test_local_dimension_example(self):
  for x in [0,Fraction(1,2),1]:
   self.assertTrue(0<=x<=1)
  for x in [Fraction(3,2),2]:
   radius=(x-1)/2
   self.assertGreater(x-radius,1)
 def test_exact_box_parameter(self):
  a=(Fraction(1,3),Fraction(-3,4))
  for t in (Fraction(1,17),Fraction(1,2),Fraction(1,100)):
   x=(a[0]+t,a[1]+t/2)
   self.assertEqual(max(abs(xi-ai) for xi,ai in zip(x,a)),t)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('0[1-8]-*') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),9)
  self.assertEqual(s.count(r'\end{proof}'),9)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
