"""Finite exact diagnostics for Laurent-Puiseux substitutions and references."""
from pathlib import Path
from fractions import Fraction as F
import re,unittest,math
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('19-*'))
class GOM19(unittest.TestCase):
 def test_common_denominator(self):
  exponents=[F(-3,4),F(2,3),F(7,6)]
  m=math.lcm(*[e.denominator for e in exponents])
  self.assertTrue(all((m*e).denominator==1 for e in exponents))
 def test_root_renormalization(self):
  k,m,n=-3,4,5
  self.assertEqual(F(k,m*n),F(k,m)/n)
 def test_taylor_hahn_constant(self):
  coeffs={0:F(1),1:F(1),2:F(1,2),3:F(1,6)}
  self.assertEqual(coeffs[0],1)
  self.assertTrue(all(k>0 for k in coeffs if k!=0))
 def test_endpoint_inversion(self):
  self.assertEqual(-F(3,4),F(-3,4))
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),9)
  self.assertEqual(s.count(r'\end{proof}'),9)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
  targets=re.findall(r'\\atlasref\{(RGA|DA)-(\d+)::([^}]+)\}',s)
  self.assertEqual(len(targets),6)
  for code,n,label in targets:
   folder={'DA':'differential_algebra','RGA':'real_analytic_geometry'}[code]
   f=next((ROOT/'chapters/pl'/folder).glob(n+'-*'))
   self.assertIn(r'\label{'+label+'}',f.read_text())
if __name__=='__main__':unittest.main()
