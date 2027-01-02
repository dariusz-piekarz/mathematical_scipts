"""Finite exact diagnostics for embedding and definable quotient formulas."""
from pathlib import Path
from fractions import Fraction as F
import re, unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('16-*'))
class GOM16(unittest.TestCase):
 def test_embedding_blocks(self):
  for x in (F(-1,3),F(0),F(3,4)):
   for d in (F(1,10),F(1)):
    self.assertEqual((d,d*x)[1]/d,x)
 def test_bounded_extension(self):
  # A={-1,1}, f(a)=a, x off A, exact infimum over two points.
  for x in (F(-99,100),F(0),F(99,100)):
   ds=[abs(x-a) for a in (-1,1)];d=min(ds)
   h=min(a+(z-d)/d for a,z in zip((-1,1),ds))
   self.assertTrue(-1<=h<=1)
   if x!=0:self.assertEqual(h, -1 if x<0 else 1)
 def test_attachment_block(self):
  for x,d in ((F(1,2),F(1,4)),(F(0),F(1))):
   p=(x*x,d,d*x)
   self.assertEqual(p[2]/p[1],x)
 def test_projector(self):
  for x,y in ((F(1),F(2)),(F(-1),F(2)),(F(0),F(1))):
   v=[x,y];n=x*x+y*y
   P=[[a*b/n for b in v] for a in v]
   self.assertEqual(sum(P[i][i] for i in range(2)),1)
   self.assertEqual([[sum(P[i][k]*P[k][j] for k in range(2)) for j in range(2)] for i in range(2)],P)
   self.assertEqual([[(2*a)*(2*b)/(4*n) for b in v] for a in v],P)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),14)
  self.assertEqual(s.count(r'\end{proof}'),14)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
