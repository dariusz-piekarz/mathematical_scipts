"""Finite exact diagnostics; mathematical statements require the written proofs."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('06-*'))
class GOM06(unittest.TestCase):
 def test_choice_intervals(self):
  e=Fraction(1,3)
  for a,b in [(None,None),(None,2),(-2,None),(-2,3)]:
   c=0 if a is None and b is None else b-e if a is None else a+e if b is None else Fraction(a+b,2)
   self.assertTrue(a is None or a<c)
   self.assertTrue(b is None or c<b)
 def test_choice_automorphism(self):
  for a in map(Fraction,[1,2,3]):
   self.assertNotEqual(a,2*a)
 def test_fiber_formula(self):
  fiber_dims={1:1,2:0}
  self.assertEqual(max(d+base for d,base in fiber_dims.items()),2)
  self.assertNotEqual(max(fiber_dims)+1,2)
 def test_product_cell_weights(self):
  for a in [[0],[1],[0,1],[1,1,0]]:
   for b in [[0],[1],[1,0]]:
    self.assertEqual(sum(a+b),sum(a)+sum(b))
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('0[1-6]-*') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),11)
  self.assertEqual(s.count(r'\end{proof}'),11)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
