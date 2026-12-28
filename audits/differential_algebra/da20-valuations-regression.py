"""Finite arithmetic controls for the two DA-20 sample valued fields."""
from fractions import Fraction as F
from itertools import product
import re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
P=ROOT/'drafts/pl/differential_algebra/20-uporzadkowane-ciala-z-wartosciowaniem.tex'

def add(a,b):
 c=dict(a)
 for e,k in b.items(): c[e]=c.get(e,0)+k
 return {e:k for e,k in c.items() if k}
def mul(a,b):
 c={}
 for e,k in a.items():
  for f,l in b.items():
   t=tuple(x+y for x,y in zip(e,f));c[t]=c.get(t,0)+k*l
 return {e:k for e,k in c.items() if k}
def val(a):
 return tuple(-e for e in max(a)) if a else None
class DA20(unittest.TestCase):
 def test_lexicographic_valuation(self):
  exponents=list(product(range(-1,2),repeat=2))
  polys=[{e:1} for e in exponents]+[{e:1,f:-1} for i,e in enumerate(exponents) for f in exponents[i+1:]]
  for a,b in product(polys,repeat=2):
   self.assertEqual(val(mul(a,b)),tuple(i+j for i,j in zip(val(a),val(b))))
   c=add(a,b)
   if c:
    self.assertGreaterEqual(val(c),min(val(a),val(b)))
    if val(a)!=val(b):self.assertEqual(val(c),min(val(a),val(b)))
 def test_rational_residue(self):
  a={(1,):2,(0,):1};b={(1,):1,(0,):-1};diff=add(a,{e:-2*k for e,k in b.items()});self.assertEqual(diff,{(0,):3});self.assertEqual(tuple(i-j for i,j in zip(val(diff),val(b))),(1,));self.assertEqual(F(a[max(a)],b[max(b)]),2)
 def test_rank_two_coarsening(self):
  for i,j in product(range(-4,5),repeat=2):
   v=(-i,-j);w=-i
   if v>=(0,0): self.assertGreaterEqual(w,0)
   if i==0: self.assertEqual(w,0)
  self.assertEqual(val({(0,1):1}),(0,-1))
  self.assertEqual(val({(-1,0):1}),(1,0))
 def test_source_reference_structure(self):
  s=P.read_text();labels=re.findall(r'\\label\{([^}]+)\}',s);self.assertEqual(len(labels),len(set(labels)));self.assertEqual(s.count(r'\begin{proof}'),11);self.assertEqual(s.count(r'\end{proof}'),11)
  other=(ROOT/'chapters/pl/differential_algebra/01-ciala-rozniczkowe-derywacje-i-rozszerzenia.tex').read_text();alllabels=set(labels)|set(re.findall(r'\\label\{([^}]+)\}',other));self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-alllabels)
  self.assertIn('ap:def:discrete-valuation',(ROOT/'chapters/pl/commutative_algebra/15-pierscienie-z-wartosciowaniem-dyskretnym-dedekinda-i-normalnosc.tex').read_text())
if __name__=='__main__':unittest.main()
