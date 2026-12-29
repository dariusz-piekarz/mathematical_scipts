"""Finite exact diagnostics for logarithmic derivative and value normalization."""
from pathlib import Path
from fractions import Fraction as F
import re,unittest,math
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('24-*'))
class GOM24(unittest.TestCase):
 def test_dilation(self):
  a,b=F(1,2),F(2)
  for t in (F(50),F(100)):
   self.assertEqual(t*a/t,a)
   self.assertGreaterEqual(t*min(a,1),t/2)
 def test_shape_of_scale(self):
  # f(t)=exp(t²); scale a=1/(2t)
  for t in (10.,50.,100.):
   x=0.7;a=1/(2*t)
   log_ratio=(t+x*a)**2-t*t
   self.assertAlmostEqual(log_ratio,x+x*x/(4*t*t),places=9)
 def test_power_derivative(self):
  r=F(5,2);c=F(3)
  self.assertEqual(c*r*(r-1),F(45,4))
 def test_value_order(self):
  a,b=F(2),F(1,2)
  self.assertLess(-(a-b),0)
  self.assertGreater(-(-a),-(-b))
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),8)
  self.assertEqual(s.count(r'\end{proof}'),8)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
  targets=re.findall(r'\\atlasref\{DA-(\d+)::([^}]+)\}',s)
  self.assertEqual(len(targets),1)
  for n,label in targets:
   f=next((ROOT/'chapters/pl/differential_algebra').glob(n+'-*'))
   self.assertIn(r'\label{'+label+'}',f.read_text())
if __name__=='__main__':unittest.main()
