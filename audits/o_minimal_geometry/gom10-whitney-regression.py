"""Finite algebraic diagnostics for projectors and stratification checks."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('10-*'))
class GOM10(unittest.TestCase):
 def test_projector(self):
  v=(Fraction(3),Fraction(4))
  P=[[vi*vj/sum(x*x for x in v) for vj in v] for vi in v]
  self.assertEqual([[sum(P[i][k]*P[k][j] for k in range(2)) for j in range(2)] for i in range(2)],P)
  self.assertEqual(P[0][0]+P[1][1],1)
  self.assertEqual(P[0][1],P[1][0])
  self.assertEqual(tuple(sum(P[i][j]*v[j] for j in range(2)) for i in range(2)),v)
 def test_normal_secant(self):
  for t in (Fraction(1,2),Fraction(1,5),Fraction(1,17)):
   z=(0,t)
   self.assertEqual((z[0]/t,z[1]/t),(0,1))
 def test_horizontal_plus_normal(self):
  for a,b in [(3,4),(-3,4),(0,1)]:
   squared=a*a+b*b
   self.assertLessEqual(a*a,squared);self.assertLessEqual(b*b,squared)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),10)
  self.assertEqual(s.count(r'\end{proof}'),10)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
  targets=re.findall(r'\\atlasref\{RGA-16::([^}]+)\}',s)
  self.assertEqual(len(targets),2)
  target_file=next((ROOT/'chapters/pl/real_analytic_geometry').glob('16-*')).read_text()
  for target in targets: self.assertIn(r'\label{'+target+'}',target_file)
if __name__=='__main__':unittest.main()
