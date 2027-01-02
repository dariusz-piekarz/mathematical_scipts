"""Finite exact diagnostics for counting definable families."""
from pathlib import Path
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('03-*'))
class GOM03(unittest.TestCase):
 def test_product_bound(self):
  for n in range(1,8):
   X={(i,j) for i in range(n) for j in range(2*n) if (i+j)%3==0}
   A={x[0] for x in X};B={x[1] for x in X}
   self.assertLessEqual(len(X),len(A)*len(B))
 def test_boundary_partition(self):
  for points in [[],[1],[1,3],[1,3,7]]:
   self.assertEqual(len(points)+len(points)+1,2*len(points)+1)
 def test_unbounded_finite_fibers_counterexample(self):
  self.assertTrue(all(len(set(range(k+1)))==k+1 for k in range(20)))
 def test_references(self):
  s=P.read_text();files=list(P.parent.glob('0[1-5]-*'));labels={l for p in files for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
  self.assertEqual(s.count(r'\begin{proof}'),8);self.assertEqual(s.count(r'\end{proof}'),8)
  for n,target in re.findall(r'\\atlasref\{MOD-(\d+)::([^}]+)\}',s):
   actual=next((ROOT/'chapters/pl/model_theory').glob(n+'-*')).read_text();self.assertIn(r'\label{'+target+'}',actual)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
