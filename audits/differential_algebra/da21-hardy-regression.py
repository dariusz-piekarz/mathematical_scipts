"""Finite diagnostics for DA-21 examples, not the general Hardy-field theorems."""
from pathlib import Path
import math,re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=ROOT/'drafts/pl/differential_algebra/21-ciala-hardiego.tex'
class DA21(unittest.TestCase):
 def test_exp_log_dominance_examples(self):
  # Work with logarithm of ratio to avoid overflow and compare all three tiers.
  for a,b in [((0,5,7),(1,-5,-7)),((1,0,9),(1,1,-7)),((1,1,1),(1,1,2))]:
   d=tuple(x-y for x,y in zip(a,b))
   log_t=(10.,20.,40.) if d[0] else (100.,200.,400.)
   values=[(d[0]*math.exp(u) if d[0] else 0)+d[1]*u+d[2]*math.log(u) for u in log_t]
   self.assertTrue(all(x>y for x,y in zip(values,values[1:])))
   self.assertLess(values[-1],0)
 def test_tanh_derivation_identity(self):
  for t in (.1,.5,1,2,4):
   z=math.exp(-2*math.sqrt(2)*t);y=math.sqrt(2)*(1-z)/(1+z)
   self.assertAlmostEqual(8*z/(1+z)**2,2-y*y,places=13)
  self.assertLess(math.sqrt(2)*math.tanh(math.sqrt(2)),math.sqrt(2))
 def test_references(self):
  s=P.read_text();files=[P,next((ROOT/'drafts/pl/differential_algebra').glob('20-*')),next((ROOT/'chapters/pl/differential_algebra').glob('01-*'))]
  labels={l for p in files for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
  self.assertEqual(s.count(r'\begin{proof}'),5);self.assertEqual(s.count(r'\end{proof}'),5);self.assertEqual(s.count(r'\begin{przyklad}'),4)
if __name__=='__main__':unittest.main()
