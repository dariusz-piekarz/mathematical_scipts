"""Finite exact diagnostics of the algebraic formulas, not continuous group proofs."""
from pathlib import Path
from fractions import Fraction as F
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('17-*'))
class GOM17(unittest.TestCase):
 def test_chunk_products(self):
  def mul(x,y):
   # affine group x↦a*x+b
   a,b=x;c,d=y
   return a*c,a*d+b
  def inv(x):
   a,b=x;return 1/a,-b/a
  a,b1,b2,c,x,y=[(F(i),F(i+1)) for i in range(1,7)]
  z=mul(mul(mul(mul(c,a),x),b1),b2)
  self.assertEqual(mul(inv(c),z),mul(mul(a,x),mul(b1,b2)))
  self.assertEqual(mul(inv(c),mul(z,y)),mul(mul(mul(a,x),mul(b1,b2)),y))
 def test_recoded_group(self):
  def sigma(x):return {0:1,1:0}.get(x,x)
  def op(x,y):return sigma(sigma(x)+sigma(y))
  self.assertEqual(op(0,2),3)
  self.assertEqual(op(F(1,7),2),2+F(1,7))
  for x in [F(0),F(1),F(1,3)]:self.assertEqual(op(1,x),x)
 def test_cosets(self):
  # Z/12, subgroup multiples of 4, fibers size 3.
  fibers={r:{x for x in range(12) if x%4==r} for r in range(4)}
  self.assertEqual(sum(map(len,fibers.values())),12)
  self.assertTrue(all(len(v)==3 for v in fibers.values()))
 def test_rotation(self):
  a,b=F(3,5),F(4,5);x,y=F(7,3),F(-2,3)
  self.assertEqual((a*x-b*y)**2+(b*x+a*y)**2,x*x+y*y)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),11)
  self.assertEqual(s.count(r'\end{proof}'),11)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
