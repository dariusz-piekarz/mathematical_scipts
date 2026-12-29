"""Finite exact diagnostics for cubical gluing and compact-core formulas."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('15-*'))
class GOM15(unittest.TestCase):
 def test_associativity_breakpoints(self):
  for s in map(Fraction,[0,Fraction(1,2),1]):
   a=(1-s)/4+s/2;b=(1-s)/2+3*s/4
   self.assertTrue(0<a<b<1)
 def test_inverse_parameter(self):
  r=lambda t:2*t if t<=Fraction(1,2) else 2-2*t
  self.assertEqual(r(0),0);self.assertEqual(r(1),0)
  self.assertEqual(r(Fraction(1,2)),1)
 def test_core_normalization(self):
  lam=[Fraction(1,6),Fraction(1,3),Fraction(1,2)]
  keep=[0,2];w=sum(lam[i] for i in keep)
  self.assertEqual(sum(lam[i]/w for i in keep),1)
  self.assertGreater(w,0)
 def test_collar_parameters(self):
  for s in (Fraction(0),Fraction(1,3),Fraction(1)):
   t=s/2
   self.assertEqual(s-2*t,0)
   self.assertEqual((t-s/2)/(1-s/2),0)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),11)
  self.assertEqual(s.count(r'\end{proof}'),11)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
  targets=re.findall(r'\\atlasref\{TOP-(\d+)::([^}]+)\}',s)
  self.assertEqual(len(targets),2)
  for n,label in targets:
   target_file=next((ROOT/'chapters/pl/algebraic_topology').glob(n+'-*'))
   self.assertIn(r'\label{'+label+'}',target_file.read_text())
if __name__=='__main__':unittest.main()
