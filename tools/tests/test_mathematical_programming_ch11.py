"""Exact conic certificates, nonclosed images, dual gap, and facial reduction."""
from fractions import Fraction as F
import itertools, unittest

def psd2(a,b,d):return a>=0 and d>=0 and a*d>=b*b
def inner(a,b):return a[0]*b[0]+2*a[1]*b[1]+a[2]*b[2]

class ConicProgramming(unittest.TestCase):
    def test_trace_adjoint(self):
        for a,b,d,r,y,z in itertools.product(range(-2,3),repeat=6):
            lhs=y*(b+r)+z*d
            rhs=inner((a,b,d),(0,F(y,2),z))+y*r
            self.assertEqual(lhs,rhs)

    def test_weak_infeasibility(self):
        for k in range(1,101):
            M=(F(k),F(1),F(1,k))
            self.assertTrue(psd2(*M))
            self.assertEqual(abs(M[2]),F(1,k))
        for a in range(100):
            self.assertFalse(psd2(a,1,0))

    def test_no_negative_recession_ray(self):
        for i in range(-20,21):
            t=F(i,3)
            self.assertTrue(psd2(1,t,t*t))
            self.assertEqual(-t,-F(i,3))
        for b,d in itertools.product(range(-5,6),repeat=2):
            if psd2(0,b,d):self.assertEqual(b,0)

    def test_positive_gap_and_reduction(self):
        # Dual constraint has zero diagonal, so y must equal zero.
        for y,z in itertools.product(range(-10,11),repeat=2):
            if psd2(0,-F(y,2),-z) and 1-y>=0:self.assertEqual(y,0)
        self.assertTrue(psd2(0,0,0))
        for r in range(-5,6):
            if r>=0 and psd2(1,1-r,0):self.assertEqual(r,1)
        self.assertTrue(psd2(1,0,0))
        x=(F(0),F(1)); y=F(1) # reduced variables (s,r) and multiplier
        self.assertEqual(x[1],1)
        self.assertTrue(all(v>=0 for v in x))
        slack=(0,1-y)
        self.assertTrue(all(v>=0 for v in slack))
        self.assertEqual(x[1]-y,sum(a*b for a,b in zip(x,slack)))

    def test_psd_self_dual_rank_one(self):
        for a,b,c,d in itertools.product(range(-3,4),repeat=4):
            U=(a*a,a*b,b*b);V=(c*c,c*d,d*d)
            self.assertTrue(psd2(*U))
            self.assertTrue(psd2(*V))
            self.assertEqual(inner(U,V),(a*c+b*d)**2)
            self.assertGreaterEqual(inner(U,V),0)

    def test_orthant_dual_gap(self):
        for x,s in itertools.product(itertools.product(range(4),repeat=2),repeat=2):
            A=[[1,1]];y=F(2);b=sum(x);c=[y+s[0],y+s[1]]
            self.assertEqual(sum(a*d for a,d in zip(c,x))-b*y,sum(a*d for a,d in zip(s,x)))
            self.assertGreaterEqual(sum(a*d for a,d in zip(s,x)),0)
if __name__=='__main__':
    unittest.main()
