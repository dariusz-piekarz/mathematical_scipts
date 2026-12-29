"""Finite exact diagnostics for cone parameterizations and links."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('12-*'))
class GOM12(unittest.TestCase):
 def test_radial_round_trip(self):
  a=(Fraction(1,2),Fraction(-3,4));r=Fraction(5)
  ell=(a[0]+3,a[1]+4)
  for t in (Fraction(1,3),Fraction(2),r):
   x=tuple(ai+t/r*(li-ai) for ai,li in zip(a,ell))
   self.assertEqual(sum((xi-ai)**2 for xi,ai in zip(x,a)),t*t)
   self.assertEqual(tuple(ai+r/t*(xi-ai) for ai,xi in zip(a,x)),ell)
 def test_moving_centers_radius(self):
  for r in (1,2,4):
   for t in range(1,r+1):
    for rp in (3,7):
     self.assertEqual(Fraction(t,r)*rp,Fraction(rp,r)*t)
 def test_cross_link(self):
  for r in (1,2,3):
   points={(r,0),(-r,0),(0,r),(0,-r)}
   self.assertEqual(len(points),4)
   self.assertTrue(all(x*y==0 and x*x+y*y==r*r for x,y in points))
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),7)
  self.assertEqual(s.count(r'\end{proof}'),7)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
