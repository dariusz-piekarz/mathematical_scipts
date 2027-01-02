"""Finite exact diagnostics for DA-26 Hahn convolution and small series."""
from pathlib import Path
from fractions import Fraction
from itertools import product
from math import factorial
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/differential_algebra').glob('26-*'))
def mul(a,b,N=20):
    c={}
    for i,x in a.items():
        for j,y in b.items():
            if i+j<N:c[i+j]=c.get(i+j,0)+x*y
    return {i:x for i,x in c.items() if x}
class DA26(unittest.TestCase):
    def test_geometric_inverse(self):
        for h in [{1:1,2:2},{2:3},{1:-1,4:2}]:
            s={0:1}; power={0:1}; neg={i:-x for i,x in h.items()}
            for _ in range(1,20):
                power=mul(power,neg)
                for i,x in power.items():s[i]=s.get(i,0)+x
            self.assertEqual(mul({0:1,**h},s),{0:1})
    def test_exponential_identity(self):
        for a,b in product(range(-2,3),repeat=2):
            A={n:Fraction(a**n,factorial(n)) for n in range(16)}
            B={n:Fraction(b**n,factorial(n)) for n in range(16)}
            self.assertEqual(mul(A,B,16),{n:x for n in range(16) if (x:=Fraction((a+b)**n,factorial(n)))})
    def test_references(self):
        s=P.read_text();files=list((ROOT/'chapters/pl/differential_algebra').glob('*.tex'))+list(P.parent.glob('2[0-6]-*'))
        labels={l for p in files for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
        self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
        self.assertEqual(s.count(r'\begin{proof}'),9)
        self.assertEqual(s.count(r'\end{proof}'),9)
if __name__=='__main__': unittest.main()
