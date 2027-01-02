"""Exact matrix witnesses and trace gradient checks."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
def M(a,b,c):return ((a,b),(b,c))
def Aplus(A,B):return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))
def scale(a,A):return tuple(tuple(a*x for x in r) for r in A)
def sub(A,B):return Aplus(A,scale(-1,B))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def tr(A):return A[0][0]+A[1][1]
def sq(A):return mul(A,A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv(A):return scale(1/Q(det(A)),M(A[1][1],-A[0][1],A[0][0]))
def psd(A):return A[0][0]>=0 and A[1][1]>=0 and det(A)>=0
class MatrixConvexTests(unittest.TestCase):
    def test_square_operator_jensen(self):
        mats=[M(a,b,c) for a,b,c in product(range(-1,2),repeat=3)]
        for A,B in product(mats,repeat=2):
            t=Q(1,3)
            gap=sub(Aplus(scale(1-t,sq(A)),scale(t,sq(B))),sq(Aplus(scale(1-t,A),scale(t,B))))
            self.assertEqual(gap,scale(t*(1-t),sq(sub(A,B))))
            self.assertTrue(psd(gap))
    def test_inverse_operator_jensen(self):
        mats=[M(a,b,c) for a,b,c in product(range(1,4),range(-1,2),range(1,4)) if a*c>b*b]
        for A,B in product(mats,repeat=2):
            t=Q(1,2)
            gap=sub(Aplus(scale(1-t,inv(A)),scale(t,inv(B))),inv(Aplus(scale(1-t,A),scale(t,B))))
            self.assertTrue(psd(gap))
    def test_quartic_counterexample(self):
        A=M(1,-1,2);B=M(1,-1,3)
        self.assertEqual(sq(sq(A)),M(13,-21,34))
        self.assertEqual(sq(sq(B)),M(20,-48,116))
        self.assertEqual(sq(sq(Aplus(A,B))),M(260,-518,1037))
        D=sub(scale(8,Aplus(sq(sq(A)),sq(sq(B)))),sq(sq(Aplus(A,B))))
        self.assertEqual(D,M(4,-34,163))
        self.assertEqual(det(D),-504)
        self.assertEqual(4*64-2*34*8+163,-125)
    def test_trace_gradient(self):
        for a,b,c in product(range(-2,3),repeat=3):
            A=M(a,b,c);E=M(1,-2,3)
            gap=tr(sq(Aplus(A,E)))-tr(sq(A))-2*tr(mul(A,E))
            self.assertEqual(gap,tr(sq(E)))
            self.assertGreaterEqual(gap,0)
    def test_trace_basis_jensen(self):
        # rational orthogonal rotation, diagonal spectrum
        for a,b in product(range(-4,5),repeat=2):
            w=Q(9,25);z=Q(16,25)
            self.assertLessEqual((w*a+z*b)**4+(z*a+w*b)**4,a**4+b**4)
    def test_compression_and_log_integral(self):
        for a,b,c in product(range(-2,3),repeat=3):
            A=M(a,b,c)
            self.assertGreaterEqual(sq(A)[0][0]-a*a,0)
        for a in [.25,.5,1.,2.,4.]:
            for R in [10.,100.,1000.]:
                approx=math.log((a+R)/(1+R))-math.log(a)
                self.assertLessEqual(abs(approx+math.log(a)),abs(a-1)/min(a+R,1+R)+1e-14)
    def test_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:27];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'27')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        self.assertEqual(s.count(r'\int_0^{+\infty}'),2)
        for env,count in [('proof',7),('przyklad',4),('tikzpicture',0)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
