"""Finite exact diagnostics for Euler combinatorics."""
from pathlib import Path
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('14-*'))
class GOM14(unittest.TestCase):
 def test_interval_refinement(self):
  for k in range(20):
   self.assertEqual(k-(k+1),-1)
   self.assertEqual(k+2-(k+1),1)
 def test_two_sheets_expansion(self):
  for j in range(1,20):
   self.assertEqual((-1)**j,2*(-1)**j+(-1)**(j-1))
 def test_circle_fiber_formula(self):
  self.assertEqual(2*(-1)+2,0)
 def test_product(self):
  for i in range(6):
   for j in range(6):
    self.assertEqual((-1)**(i+j),(-1)**i*(-1)**j)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),12)
  self.assertEqual(s.count(r'\end{proof}'),12)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
