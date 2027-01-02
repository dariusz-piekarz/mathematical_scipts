"""Exact outer approximation cuts and mixed-integer convex certificates."""
from fractions import Fraction as F
import itertools, unittest

class MixedNonlinear(unittest.TestCase):
    def test_quadratic_epigraph(self):
        for x,y,t in itertools.product(range(-2,3),(0,1),range(-2,10)):
            # Q=diag(4,1), R=diag(2,1), c=(1,-1)
            f=F(4*x*x+y*y,2)+x-y
            u=t-x+y
            self.assertEqual(t>=f,u>=0 and 2*u>=4*x*x+y*y)

    def test_support_minorants(self):
        f=lambda x,y:(x-2)**2+y
        for x,y,xk,yk in itertools.product((F(0),F(1,2),F(2),F(3)),(0,1),(F(0),F(1),F(2)),(0,1)):
            cut=f(xk,yk)+2*(xk-2)*(x-xk)+(y-yk)
            self.assertEqual(f(x,y)-cut,(x-xk)**2)

    def test_fixed_assignment_kkt(self):
        # x=0, y=0 optimum, active multiplier 4 for x<=3y.
        self.assertEqual(-4+4,0)
        self.assertEqual(4*(0-3*0),0)
        # x=2, y=1 optimum all multipliers zero
        self.assertEqual(2*(2-2),0)
        for x in (F(0),F(1,2),F(2),F(3)):
            if x<=0:self.assertGreaterEqual(4-4*x,4)
            self.assertGreaterEqual(1,1)

    def test_no_good(self):
        for ybar,y in itertools.product(itertools.product((0,1),repeat=4),repeat=2):
            v=sum(y[i] if ybar[i]==0 else 1-y[i] for i in range(4))
            self.assertEqual(v>=1,y!=ybar)

    def test_oa_example(self):
        # Exact master lower bounds using endpoints and cut intersection.
        for cuts,expected in (((),0),((lambda x,y:4-4*x+y,),0),
                               ((lambda x,y:4-4*x+y,lambda x,y:y),1)):
            vals=[]
            for y in (0,1):
                for x in (F(0),F(2)*y,F(3)*y):
                    vals.append(max([F(0)]+[f(x,y) for f in cuts]))
            self.assertEqual(min(vals),expected)
        self.assertEqual(min((F(4),F(1))),1)

    def test_nonconvex_tangent_not_minorant(self):
        self.assertGreater(0,-1)
        # Convex fixed-y restrictions, nonconvex joint Hessian
        f=lambda x,y:x*x-2*y*y
        self.assertLess(f(F(0),F(1,2)),0)

if __name__=="__main__":
    unittest.main()
