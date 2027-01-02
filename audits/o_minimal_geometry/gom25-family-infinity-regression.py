"""Finite exact diagnostics for uniform thresholds and radial products."""
from pathlib import Path
from fractions import Fraction as F
import re,unittest,math
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('25-*'))
class GOM25(unittest.TestCase):
 def test_family_nonuniform(self):
  for t in (F(2),F(20),F(100)):
   a=1/t
   self.assertEqual(1+1/(a*t),2)
 def test_threshold_order(self):
  # e=1/t, threshold h_eps=1+1/eps for eps<1
  h=lambda eps:1+1/eps
  self.assertGreaterEqual(h(F(1,10)),h(F(1,2)))
 def test_radial_compactification(self):
  for x,y in ((3.,4.),(-1.,7.),(0.,0.)):
   d=math.sqrt(1+x*x+y*y);u,v=x/d,y/d
   e=math.sqrt(1-u*u-v*v)
   self.assertAlmostEqual(u/e,x);self.assertAlmostEqual(v/e,y)
 def test_parallel_links(self):
  for r in (2.,3.,5.):
   points=[(r,0.),(math.sqrt(r*r-1),1.)]
   self.assertNotEqual(*points)
   for x,y in points:self.assertAlmostEqual(math.hypot(x,y),r)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),7)
  self.assertEqual(s.count(r'\end{proof}'),7)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
