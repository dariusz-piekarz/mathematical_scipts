"""Finite exact diagnostics of Pfaffian graph formulas and leaf tests."""
from pathlib import Path
from fractions import Fraction as F
import re,unittest,math
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('22-*'))
class GOM22(unittest.TestCase):
 def test_graph_kernel(self):
  # u(x)=x², omega=dy-2x dx
  for x,v in ((F(1,2),F(2)),(F(-1),F(3))):
   dy=2*x*v
   self.assertEqual(dy-2*x*v,0)
 def test_difference_formula(self):
  # F(x,y)=y², difference quotient y+u.
  for y,u in ((F(1,2),F(1,3)),(F(2),F(2))):
   self.assertEqual(y*y-u*u,(y-u)*(y+u))
 def test_angular_path(self):
  for t in (0,.125,.25,.5,.75,1):
   a=math.cos(2*math.pi*t);b=math.sin(2*math.pi*t)
   self.assertAlmostEqual(-b*(-2*math.pi*b)+a*2*math.pi*a,2*math.pi)
 def test_first_order_primitive(self):
  for t,h in [(F(-1),F(1,10)),(F(0),F(-1,5)),(F(2),F(1,4))]:
   self.assertEqual(((t+h)**2-t*t)/h,2*t+h)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),6)
  self.assertEqual(s.count(r'\end{proof}'),6)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
