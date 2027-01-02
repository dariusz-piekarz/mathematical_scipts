"""Exact finite checks of transition identities and cotangent norms."""
import unittest
from fractions import Fraction as Q
from itertools import product
def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
class AMM13(unittest.TestCase):
    def test_inverse_transitions(self):
        for k in range(-5,6):
            A=[[Q(1),Q(k)],[Q(0),Q(2)]]
            B=[[Q(1),-Q(k,2)],[Q(0),Q(1,2)]]
            self.assertEqual(mm(A,B),[[1,0],[0,1]])
            self.assertEqual(mm(B,A),[[1,0],[0,1]])
    def test_cocycle(self):
        for k,j in product(range(-4,5),repeat=2):
            A=[[1,k],[0,1]]; B=[[1,j],[0,1]]
            self.assertEqual(mm(B,A),[[1,k+j],[0,1]])
    def test_l_infty_dual(self):
        for a,b in product(range(-5,6),repeat=2):
            self.assertEqual(max(abs(a*x+b*y) for x,y in product((-1,1),repeat=2)),abs(a)+abs(b))
    def test_noninjective_chart(self):
        for x in (-5,-2,2,5):
            for h in (Q(1,10),Q(-1,10)):
                s=1 if x>0 else -1
                self.assertEqual(abs(x+h)-abs(x),s*h)
if __name__=='__main__':unittest.main()
