"""Exact finite witness checks for coupling gluing and two-atom costs."""
import unittest
from fractions import Fraction as Q
from itertools import product
class AMM23(unittest.TestCase):
    def test_two_atom_cost(self):
        for a,b in product([Q(i,8) for i in range(9)], repeat=2):
            c01=max(b-a,0);c10=max(a-b,0);c11=min(a,b);c00=1-max(a,b)
            self.assertEqual(c10+c11,a)
            self.assertEqual(c01+c11,b)
            self.assertEqual(c01+c10,abs(a-b))
    def test_finite_glue(self):
        ab=[[Q(1,8),Q(1,4)],[Q(3,8),Q(1,4)]]
        bc=[[Q(1,8),Q(3,8)],[Q(1,4),Q(1,4)]]
        m=[sum(ab[i][j] for i in range(2)) for j in range(2)]
        gamma={(i,j,k):ab[i][j]*bc[j][k]/m[j] for i,j,k in product(range(2),repeat=3)}
        for i,j in product(range(2),repeat=2):
            self.assertEqual(sum(gamma[i,j,k] for k in range(2)),ab[i][j])
        for j,k in product(range(2),repeat=2):
            self.assertEqual(sum(gamma[i,j,k] for i in range(2)),bc[j][k])
    def test_unmatched_mass(self):
        for a,b in product([Q(i,4) for i in range(5)],repeat=2):
            self.assertEqual(1-min(a,b)-min(1-a,1-b),(abs(a-b)+abs((1-a)-(1-b)))/2)
    def test_dirac_cost(self):
        for x,y in product(range(-4,5),repeat=2):
            for p in (1,2,3):
                self.assertEqual(abs(x-y)**p,abs(y-x)**p)
if __name__ == '__main__': unittest.main()
