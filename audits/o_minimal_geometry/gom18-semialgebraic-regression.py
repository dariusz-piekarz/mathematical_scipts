"""Finite exact diagnostics for rational exponents and polynomial comparisons."""
from pathlib import Path
from fractions import Fraction as F
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('18-*'))
class GOM18(unittest.TestCase):
 def test_root_balance(self):
  # t^2 and y^3 balance at y=t^(2/3)
  i,j,k,l=2,0,0,3
  self.assertEqual(F(k-i,j-l),F(2,3))
  self.assertEqual(i+j*F(2,3),k+l*F(2,3))
 def test_second_balance(self):
  # y²+2ty-t=0: leading terms 2ty and -t give r=0.
  self.assertEqual(F(1-1,1-0),F(0))
 def test_monotonic_dilation(self):
  for t in (F(1),F(17,5),F(100)):
   xi=3*t/2
   self.assertGreaterEqual(t/xi,F(1,2))
 def test_polynomial_exponent(self):
  for r in (F(-3),F(0),F(2,3),F(7,2)):
   n=int(r)+2
   self.assertGreater(n,r)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),10)
  self.assertEqual(s.count(r'\end{proof}'),10)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
  targets=re.findall(r'\\atlasref\{(MOD|RGA)-(\d+)::([^}]+)\}',s)
  self.assertEqual(len(targets),4)
  for code,n,label in targets:
   folder={'MOD':'model_theory','RGA':'real_analytic_geometry'}[code]
   f=next((ROOT/'chapters/pl'/folder).glob(n+'-*'))
   self.assertIn(r'\label{'+label+'}',f.read_text())
if __name__=='__main__':unittest.main()
