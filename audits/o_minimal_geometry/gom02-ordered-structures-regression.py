"""Finite exact diagnostics for GOM-02; not a universal proof."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('02-*'))
class GOM02(unittest.TestCase):
 def test_dlo_choice_obstruction(self):
  # Terms in pure order are variables or constants, finite sample
  A=[-3,0,2];x=3
  self.assertTrue(all(y<=x for y in A+[x]))
 def test_rational_linear_elimination_witness(self):
  for a,b in product(range(-6,7),repeat=2):
   if a<b:
    c=Fraction(a+b,2)
    self.assertTrue(a<c<b)
 def test_lex_group(self):
  for n in range(1,100):
   self.assertLess((0,n),(1,0))
   self.assertEqual((Fraction(3,n)*n,Fraction(-2,n)*n),(3,-2))
 def test_references(self):
  s=P.read_text();files=list(P.parent.glob('0[12]-*'));labels={l for p in files for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
  self.assertEqual(s.count(r'\begin{proof}'),9);self.assertEqual(s.count(r'\end{proof}'),9)
  targets=re.findall(r'\\atlasref\{MOD-32::([^}]+)\}',s)
  real=next((ROOT/'chapters/pl/model_theory').glob('32-*')).read_text()
  self.assertTrue(all(r'\label{'+x+'}' in real for x in targets))
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
if __name__=='__main__':unittest.main()
