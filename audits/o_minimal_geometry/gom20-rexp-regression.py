"""Finite exact diagnostics of the algebraic projections and derivative recurrence."""
from pathlib import Path
from fractions import Fraction as F
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('20-*'))
class GOM20(unittest.TestCase):
 def test_positive_equation(self):
  for p,v in [(F(4),F(1,2)),(F(1,9),F(3))]:
   self.assertEqual(p*v*v,1)
  for p in (F(-1),F(0)):
   self.assertLessEqual(p*F(2)**2,0)
 def test_boolean_equations(self):
  self.assertGreater(1**2+(-2)**2,0)
  self.assertEqual(0*7,0)
 def test_rolle_bound(self):
  degrees=[2,1,3]
  k=degrees[0]+1
  B=sum(d+1 for d in degrees[1:])-1
  self.assertEqual(B+k,sum(d+1 for d in degrees)-1)
 def test_flat_polynomial(self):
  # P_0=1; P_1=s²; P_2=s⁴-2s³, recurrence s²(P-P').
  def step(a):
   b=[0]*(len(a)+2)
   for i,x in enumerate(a):
    b[i+2]+=x
    if i:b[i+1]-=i*x
   return b
  self.assertEqual(step([1]),[0,0,1])
  self.assertEqual(step(step([1])),[0,0,0,-2,1])
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),9)
  self.assertEqual(s.count(r'\end{proof}'),9)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
