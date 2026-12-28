"""Finite exact diagnostics for DA-24; do not replace the universal proofs."""
from pathlib import Path
from fractions import Fraction
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/differential_algebra').glob('24-*'))
def plus(a,b): return [x+y for x,y in zip(a+[0]*max(0,len(b)-len(a)),b+[0]*max(0,len(a)-len(b)))]
def mul(a,b):
    if not a or not b: return []
    out=[Fraction(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out
def deriv(a): return [i*a[i] for i in range(1,len(a))]
def primitive(a): return [Fraction(0)]+[Fraction(x,i+1) for i,x in enumerate(a)]
class DA24(unittest.TestCase):
    def test_explicit_nonlinear_equation(self):
        # k contains rational functions of x, derivative d/dx; exact polynomials
        # suffice for this particular recurrence, not for general DH1.
        bs={1:[Fraction(0),Fraction(1)]}
        for n in range(2,12):
            rhs=[]
            for i in range(1,n): rhs=plus(rhs,mul(bs[i],bs[n-i]))
            bs[n]=primitive([-c for c in rhs])
            self.assertEqual(plus(deriv(bs[n]),rhs),[0]*len(rhs))
        self.assertEqual(deriv(bs[1]),[1])
    def test_twisted_linear_operator(self):
        # D_n=d/dx+n*x, verify coefficient of highest derivative in
        # D_n^j via recurrence A_(j+1,i)=A_(j,i-1)+(d/dx+n*x) A_(j,i).
        for n in range(1,8):
            A=[[Fraction(1)]]
            for j in range(1,7):
                B=[[] for _ in range(j+1)]
                for i,a in enumerate(A):
                    B[i]=plus(B[i],plus(deriv(a),mul(a,[0,n])))
                    B[i+1]=plus(B[i+1],a)
                A=B
                self.assertEqual(A[-1],[1])
    def test_references(self):
        s=P.read_text()
        files=list((ROOT/'chapters/pl/differential_algebra').glob('*.tex'))+list(P.parent.glob('2[0-4]-*'))
        labels={l for p in files for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
        self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
        self.assertEqual(s.count(r'\begin{proof}'),8)
        self.assertEqual(s.count(r'\end{proof}'),8)
if __name__=='__main__': unittest.main()
