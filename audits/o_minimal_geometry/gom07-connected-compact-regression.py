"""Finite exact diagnostics for incidence, selection boxes, path concatenation."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('07-*'))
class GOM07(unittest.TestCase):
 def test_graph_clusters(self):
  vertices=set(range(7))
  edges={(0,1),(1,3),(2,4),(4,5)}
  remaining=vertices.copy();clusters=[]
  while remaining:
   a=remaining.pop();cluster={a};front=[a]
   while front:
    x=front.pop()
    for i,j in edges:
     y=j if i==x else i if j==x else None
     if y in remaining:
      remaining.remove(y);cluster.add(y);front.append(y)
   clusters.append(frozenset(cluster))
  self.assertEqual(set(clusters),{frozenset({0,1,3}),frozenset({2,4,5}),frozenset({6})})
 def test_selection_boxes(self):
  for t in (Fraction(1,2),Fraction(1,100),Fraction(1,17)):
   a=(1,-2);x=(a[0]+t/2,a[1]-t/3)
   self.assertTrue(all(ai-t<xi<ai+t for ai,xi in zip(a,x)))
 def test_three_path_parameter_ranges(self):
  intervals=[(0,Fraction(1,3),3,0),(Fraction(1,3),Fraction(2,3),3,-1),(Fraction(2,3),1,3,-2)]
  for lo,hi,m,b in intervals:
   self.assertEqual(m*lo+b,0);self.assertEqual(m*hi+b,1)
 def test_source(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('0[1-7]-*') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),9)
  self.assertEqual(s.count(r'\end{proof}'),9)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
