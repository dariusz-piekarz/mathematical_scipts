"""Finite exact diagnostics; they do not prove the mathematical theorems."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('04-*'))
class GOM04(unittest.TestCase):
 def test_triples(self):
  for a,b in [(-3,4),(1,2),(Fraction(1,7),Fraction(2,7))]:
   e=Fraction(b-a)/5
   x,y,z=a+e,a+2*e,a+4*e
   self.assertTrue(a<x<y<z<b and z-y>y-x)
   z=a+3*e
   self.assertTrue(a<x<y<z<b and z-y==y-x)
 def test_absolute_value_extrema(self):
  grid=[Fraction(i,10) for i in range(-20,31)]
  self.assertEqual(min(map(abs,grid)),0)
  self.assertEqual(max(map(abs,grid)),3)
 def test_local_order_reversal(self):
  grid=list(range(10))
  for sign in (-1,1):
   vals=[sign*x**3 for x in grid]
   self.assertTrue(all(sign*(vals[j]-vals[i])>0 for i in grid for j in grid if i<j))
 def test_reference_and_structure(self):
  s=P.read_text()
  labels={l for p in P.parent.glob('0[1-4]-*') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
  self.assertEqual(s.count(r'\begin{proof}'),9)
  self.assertEqual(s.count(r'\end{proof}'),9)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
