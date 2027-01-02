"""Finite exact diagnostics for Hardt model patterns, not mathematical proofs."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('11-*'))
class GOM11(unittest.TestCase):
 def test_standard_face_supports(self):
  points=[(1,0,0),(Fraction(1,2),Fraction(1,2),0),(0,0,1)]
  supports=[frozenset(i for i,v in enumerate(p) if v>0) for p in points]
  self.assertEqual(supports,[frozenset({0}),frozenset({0,1}),frozenset({2})])
  self.assertTrue(all(sum(p)==1 and min(p)>=0 for p in points))
 def test_first_witness_partition(self):
  cover=[{0,1,2},{2,3,4},{4,5}]
  used=set();parts=[]
  for s in cover:
   parts.append(s-used);used|=s
  self.assertEqual(used,set(range(6)))
  self.assertTrue(all(not(parts[i]&parts[j]) for i in range(len(parts)) for j in range(i)))
 def test_square_models(self):
  for x in [-3,-2,-1,1,2,3]:
   b=x*x;e=1 if x>0 else -1
   self.assertEqual(e*abs(x),x);self.assertGreater(b,0)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('*.tex') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),9)
  self.assertEqual(s.count(r'\end{proof}'),9)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
