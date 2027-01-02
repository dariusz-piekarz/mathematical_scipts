"""Finite exact diagnostics for cylindrical stacks and source references."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('05-*'))
class GOM05(unittest.TestCase):
 def test_two_curves_stack_counts(self):
  samples=[-1,0,Fraction(1,2),1,2]
  counts=[2*len({x,x*x})+1 for x in samples]
  self.assertEqual(counts,[5,3,5,3,5])
  self.assertEqual(sum(counts),21)
 def test_open_cell_types(self):
  for dim in range(1,7):
   from itertools import product
   for typ in product([0,1],repeat=dim):
    self.assertEqual(sum(typ)==dim,all(typ))
    if not all(typ): self.assertLess(sum(typ),dim)
 def test_fiber_bound_and_empty_extremes(self):
  fibers=[set(),{1},{1,2,3},{-10,3}]
  self.assertEqual(max(map(len,fibers)),3)
  for fiber in fibers:
   if not fiber: continue
   self.assertTrue(all(min(fiber)<=v<=max(fiber) for v in fiber))
 def test_stack_membership(self):
  xs=[-2,-1,0,1,2]
  for x in xs:
   endpoints=sorted({x,x*x})
   for y in range(-4,6):
    graph=[b for b in endpoints if y==b]
    gaps=sum((i==0 or endpoints[i-1]<y) and (i==len(endpoints) or y<endpoints[i]) for i in range(len(endpoints)+1))
    self.assertEqual(len(graph)+gaps,1)
 def test_reference_structure(self):
  s=P.read_text()
  labels=[l for p in P.parent.glob('0[1-5]-*') for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
  self.assertEqual(len(labels),len(set(labels)))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-set(labels))
  self.assertEqual(s.count(r'\begin{proof}'),15)
  self.assertEqual(s.count(r'\end{proof}'),15)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
  from collections import Counter
  self.assertEqual(Counter(re.findall(r'\\begin\{([^}]+)\}',s)),Counter(re.findall(r'\\end\{([^}]+)\}',s)))
if __name__=='__main__':unittest.main()
