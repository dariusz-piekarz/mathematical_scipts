"""Finite witness checks for local finite-rank approximation and tightness."""
import unittest
from fractions import Fraction as Q
class AMM16(unittest.TestCase):
    def test_overlap_on_integer_line(self):
        centers=list(range(-30,31,3))
        for a in range(1,6):
            for x in range(-50,51):
                self.assertLessEqual(sum(abs(x-c)<3*a for c in centers),2*a+1)
    def test_partition_average(self):
        for r in (1,2,4,8):
            cells=[list(range(a,min(a+r,32))) for a in range(0,32,r)]
            self.assertEqual(sorted(x for c in cells for x in c),list(range(32)))
            for cell in cells:
                avg=Q(sum(cell),len(cell))
                self.assertTrue(all(abs(x-avg)<=r for x in cell))
                self.assertLessEqual(len(cell)*avg**2,sum(x*x for x in cell))
    def test_interpolation_parameters(self):
        for p,s,t in ((1,2,3),(2,3,6),(3,4,9)):
            theta=(Q(1,s)-Q(1,t))/(Q(1,p)-Q(1,t))
            self.assertTrue(0<theta<1)
            self.assertEqual(theta/p+(1-theta)/t,Q(1,s))
    def test_disjoint_translations(self):
        for j in range(8):
            for k in range(j+1,9):
                f={2*j:1}; g={2*k:1}
                self.assertEqual(sum(abs(f.get(x,0)-g.get(x,0))**2 for x in set(f)|set(g)),2)
if __name__ == '__main__': unittest.main()
