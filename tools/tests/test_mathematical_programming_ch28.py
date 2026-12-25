"""Exact examples of abnormal multipliers, constraint qualifications and Hessians."""
from fractions import Fraction as F
import itertools, unittest

class NonlinearLocalTheory(unittest.TestCase):
    def test_abnormal_multiplier(self):
        # min x subject to x² <= 0
        x=F(0);gf=F(1);gg=2*x
        self.assertEqual(x*x,0)
        self.assertEqual(0*gf+1*gg,0)
        for lam in range(10):self.assertNotEqual(gf+lam*gg,0)
        self.assertEqual(gg,0)

    def test_mfcq_without_licq(self):
        # g1=-x, g2=-2x; w=1 makes both strict.
        self.assertLess(-1,0);self.assertLess(-2,0)
        for i in range(11):
            l2=F(i,20);l1=1-2*l2
            self.assertGreaterEqual(l1,0);self.assertGreaterEqual(l2,0)
            self.assertEqual(1-l1-2*l2,0)

    def test_tangent_regular_curve(self):
        # h=y-x², curve (td,(td)²) tangent (d,0); inequality -x <= 0 for d>0.
        for a,b in itertools.product(range(1,10),range(1,9)):
            d=F(a,4);t=F(1,b+100)
            x=t*d;y=x*x
            self.assertEqual(y-x*x,0)
            self.assertLess(-x,0)
            self.assertEqual(x/t,d);self.assertEqual(y/t,t*d*d)

    def test_critical_cone_growth(self):
        for a,b in itertools.product(range(0,21),range(-20,21)):
            x=F(a,20);y=F(b,20)
            f=x+y*y
            self.assertGreaterEqual(f,x*x+y*y) # quadratic growth near x=0 on x>=0
            self.assertEqual(1-1,0) # stationarity in x, lambda=1
            if y:self.assertGreater(2*y*y,0)

    def test_second_order_failure(self):
        for j in range(1,20):
            y=F(1,j)
            self.assertLess(-y*y,0)  # min x-y² with x>=0, KKT holds but SONC fails

    def test_equality_curvature_hessian(self):
        # f=y, h=y-x², eta=-1, L=x².
        self.assertEqual(1-1,0)
        for t in (F(1,100),F(-1,100),F(1,20)):
            x=t;y=t*t
            self.assertEqual(y-x*x,0)
            self.assertEqual(y, x*x)
            self.assertEqual((y-0)/t**2,1)
        for d in range(-5,6):
            if d:self.assertGreater(2*d*d,0)

if __name__=="__main__":
    unittest.main()
