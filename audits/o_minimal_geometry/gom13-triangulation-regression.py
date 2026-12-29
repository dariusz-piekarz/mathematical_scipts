"""Finite exact diagnostics for barycentric coning and sheet interpolation."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('13-*'))
class GOM13(unittest.TestCase):
 def test_barycentric_boundary_coning(self):
  for lambdas in [(Fraction(1,2),Fraction(1,3),Fraction(1,6)),(0,Fraction(1,2),Fraction(1,2))]:
   d=len(lambdas)-1
   t=1-(d+1)*min(lambdas)
   mu=[(l-Fraction(1-t,d+1))/t for l in lambdas]
   self.assertEqual(sum(mu),1);self.assertEqual(min(mu),0)
   self.assertEqual(tuple(Fraction(1-t,d+1)+t*m for m in mu),tuple(lambdas))
 def test_subdivision_preserves_strict_order(self):
  for w in (Fraction(1,10),Fraction(1,2),Fraction(9,10)):
   # two sheets equal at original outside endpoints, differ at barycentre
   interp_low=w*0+(1-w)*0
   interp_high=w*0+(1-w)*Fraction(1,4)
   self.assertLess(interp_low,interp_high)
 def test_vertical_interpolation(self):
  for lo,hi,a,b in [(0,2,1,6),(Fraction(1,3),Fraction(3,4),0,1)]:
   for q in (0,Fraction(1,3),1):
    x=lo+q*(hi-lo)
    y=a+Fraction(x-lo,hi-lo)*(b-a)
    self.assertEqual(y,a+q*(b-a))
    self.assertEqual(lo+Fraction(y-a,b-a)*(hi-lo),x)
 def test_sign_cells(self):
  # x-y separates the two triangle interiors and the diagonal
  self.assertEqual({(x>y)-(x<y) for x,y in [(0,0),(0,1),(1,0)]},{-1,0,1})
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),11)
  self.assertEqual(s.count(r'\end{proof}'),11)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
  prior=next(P.parent.glob('11-*')).read_text()
  self.assertIn(r'\ref{gom:thm:definable-triangulation}',prior)
if __name__=='__main__':unittest.main()
