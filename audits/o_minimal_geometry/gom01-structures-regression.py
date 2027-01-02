"""Finite exact diagnostics, not a proof of o-minimality."""
from fractions import Fraction
from pathlib import Path
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/o_minimal_geometry').glob('01-*'))
class GOM01(unittest.TestCase):
 def test_piecewise_order_automorphism(self):
  a,p,q,b=map(Fraction,(-5,-2,3,7))
  def f(x):
   if x<a or x>b:return x
   if x<=p:return a+(q-a)*(x-a)/(p-a)
   return q+(b-q)*(x-p)/(b-p)
  self.assertEqual((f(a),f(p),f(b)),(a,q,b))
  xs=[Fraction(i,10) for i in range(-70,90)]
  self.assertTrue(all(f(x)<f(y) for x,y in zip(xs,xs[1:])))
 def test_references(self):
  s=P.read_text();labels=set(re.findall(r'\\label\{([^}]+)\}',s))
  self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
  self.assertEqual(s.count(r'\begin{proof}'),6);self.assertEqual(s.count(r'\end{proof}'),6)
  self.assertNotRegex(s,r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
 def test_exact_crossref(self):
  self.assertIn(r'\label{thm:mod-qe-rcf}',next((ROOT/'chapters/pl/model_theory').glob('32-*')).read_text())
if __name__=='__main__':unittest.main()
