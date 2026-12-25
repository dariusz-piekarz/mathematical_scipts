"""Exact column pricing and Benders certificate checks."""
from fractions import Fraction as F
import itertools, unittest

class Decomposition(unittest.TestCase):
    def test_dw_reconstruction(self):
        for k in range(11):
            a=F(k,10);b=1-a
            x1=2*a;x2=2*b
            self.assertEqual(x1+x2,2)
            self.assertEqual(x1+3*x2,2*a+6*b)

    def test_dw_reduced_cost(self):
        # vertex columns 0 and 2, costs 1 and 3.
        def reduced(pi,a1,a2):
            return ((-a1,2*(1-pi)-a1),(-a2,2*(3-pi)-a2))
        r=reduced(F(3),F(0),F(0))
        self.assertEqual((r[0][0],r[1][1]),(0,0))
        self.assertEqual(r[0][1],-4)
        r=reduced(F(1),F(0),F(4))
        self.assertGreaterEqual(min(r[0]),0)
        self.assertEqual(r[1][1],0)
        self.assertEqual(r[1][0],-4)
        self.assertGreaterEqual(min(sum(reduced(F(1),F(0),F(0)),())),0)

    def test_dw_full_optimality(self):
        vals=[F(k,5)+3*(2-F(k,5)) for k in range(11)]
        self.assertEqual(min(vals),2)
        self.assertEqual(2*F(1),min(vals))

    def test_benders_optimality(self):
        for y in (0,1):
            phi=3*(2-y)
            for p in (F(0),F(1),F(3)):
                self.assertLessEqual(p*(2-y),phi)
            self.assertEqual(3*(2-y),phi)
        self.assertEqual(min(4*y+3*(2-y) for y in (0,1)),6)

    def test_farkas_feasibility(self):
        # A=(1,-1)^T, w=(1,1)^T
        self.assertEqual(1-1,0)
        self.assertGreater(2-1,0)
        self.assertLessEqual(2-3-1,0)
        for y in (0,1):
            feasible=any(x>=2-3*y and -x>=-1 for x in range(4))
            self.assertEqual(feasible,1-3*y<=0)

    def test_benders_small_master(self):
        vals={y:4*y+3*(2-y) for y in (0,1)}
        U=vals[0]
        master=min((4*y+max(0,6-3*y),y) for y in (0,1))
        self.assertEqual(master,(U,0))

if __name__=="__main__":
    unittest.main()
