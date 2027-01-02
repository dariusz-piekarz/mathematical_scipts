"""Finite exact diagnostics for asymptotic valuations, Puiseux and references."""
from pathlib import Path
from fractions import Fraction as F
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('23-*'))
class GOM23(unittest.TestCase):
 def test_valuation_sign(self):
  r,s=F(3,2),F(-2,3)
  self.assertEqual(-r-s,-(r+s))
  self.assertGreater(-s,-r)
 def test_psi_power(self):
  for r in (F(-3,4),F(2,3),F(1)):
   t=F(8)
   self.assertEqual(t*(r/t),r)
 def test_substitution_chain(self):
  # f(t)=t², g(t)=3t+1
  for t in (F(1),F(4),F(-2)):
   self.assertEqual(2*(3*t+1)*3,18*t+6)
 def test_laurent_exponents(self):
  r,m=F(-2,3),3
  self.assertEqual(r-F(1,m),F(-1))
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),11)
  self.assertEqual(s.count(r'\end{proof}'),11)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
  targets=re.findall(r'\\atlasref\{DA-(\d+)::([^}]+)\}',s)
  self.assertEqual(len(targets),9)
  for n,label in targets:
   f=next((ROOT/'chapters/pl/differential_algebra').glob(n+'-*'))
   self.assertIn(r'\label{'+label+'}',f.read_text())
if __name__=='__main__':unittest.main()
