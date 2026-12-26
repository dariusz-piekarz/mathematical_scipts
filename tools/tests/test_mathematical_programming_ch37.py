"""Exact validity checks for CG, Gomory, cover and local cuts."""
from fractions import Fraction as F
import itertools, math, unittest

class IntegerCuts(unittest.TestCase):
    def test_cg_triangle(self):
        points=[p for p in itertools.product((0,1),repeat=3) if all(p[i]+p[j]<=1 for i,j in ((0,1),(1,2),(0,2)))]
        self.assertTrue(all(sum(p)<=1 for p in points))
        z=(F(1,2),)*3
        self.assertTrue(all(z[i]+z[j]<=1 for i,j in ((0,1),(1,2),(0,2))))
        self.assertGreater(sum(z),1)

    def test_cg_rounding_general(self):
        # A two rows, u=(1/2,1/2), integer combined coefficients.
        for x,y in itertools.product(range(-3,4),repeat=2):
            if 3*x+y<=4 and x+y<=1:
                self.assertLessEqual(2*x+y,math.floor(F(5,2)))

    def test_gomory_fractional_coefficients_including_negative(self):
        frac=lambda x:x-math.floor(x)
        for a,b,x,y,z in itertools.product((F(-5,3),F(-1,2),F(2,3)),(F(-1,4),F(3,4)),range(4),range(4),range(3)):
            beta=z+a*x+b*y
            if frac(beta)>0:
                self.assertGreaterEqual(frac(a)*x+frac(b)*y,frac(beta))

    def test_gomory_example_and_mixed_counterexample(self):
        pts=[(x,s) for x,s in itertools.product(range(4),repeat=2) if 2*x+s==3]
        self.assertEqual(pts,[(0,3),(1,1)])
        self.assertTrue(all(F(1,2)*s>=F(1,2) for x,s in pts))
        self.assertEqual(F(1,2)-F(3,2)*F(1,3),0)
        self.assertLess(F(1,2)*F(1,3),F(1,2))

    def test_cover(self):
        for w in itertools.product(range(1,5),repeat=3):
            for b in range(1,7):
                points=[x for x in itertools.product((0,1),repeat=3) if sum(a*t for a,t in zip(w,x))<=b]
                for C in ((0,1),(0,2),(1,2),(0,1,2)):
                    if sum(w[i] for i in C)>b:
                        self.assertTrue(all(sum(x[i] for i in C)<=len(C)-1 for x in points))

    def test_local_cut_not_global(self):
        # At a node x1=0, x1<=0 is valid locally but not globally.
        all_pts=list(itertools.product((0,1),repeat=2))
        local=[p for p in all_pts if p[0]==0]
        self.assertTrue(all(p[0]<=0 for p in local))
        self.assertTrue(any(p[0]>0 for p in all_pts))

if __name__=="__main__":
    unittest.main()
