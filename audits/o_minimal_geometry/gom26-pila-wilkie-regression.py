"""Finite exact diagnostics of the determinant bound, degree sums and height."""
from fractions import Fraction as F
from pathlib import Path
import math,re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('26-*'))
def height(x):return max(abs(x.numerator),x.denominator)
class GOM26(unittest.TestCase):
 def test_height_transform(self):
  for x in (F(-4,7),F(4,7),F(0),F(10,3)):
   y=(1+x/(1+abs(x)))/2
   self.assertTrue(0<y<1)
   self.assertLessEqual(height(y),4*height(x))
 def test_determinant_lower(self):
  # Three rational points and degree-one monomials in two variables.
  a,b,c=F(1,2),F(1,3),F(1,5)
  pts=[(0,0),(a,b),(b,c)]
  det=a*c-b*b
  D,n,M,T=1,2,3,5
  self.assertNotEqual(det,0)
  self.assertGreaterEqual(abs(det),F(1,T**(n*D*M)))
 def test_degree_sum(self):
  # In one variable the first M distinct degrees are 0,...,M-1.
  for D in (2,10,50):
   M=math.comb(2+D,2);b=M*(M-1)//2
   self.assertEqual(b,sum(range(M)))
   self.assertLessEqual(F(D*M,b),F(2*D,M-1))
 def test_grid_size(self):
  for delta in (F(1,3),F(2,7),F(1,10)):
   L=math.ceil(1/delta)
   self.assertLessEqual(F(1,L),delta)
   self.assertLessEqual(L,2/delta)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),8)
  self.assertEqual(s.count(r'\end{proof}'),8)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
