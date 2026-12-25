"""Exact SQP/Newton systems, merit decrease, filter and Maratos example."""
from fractions import Fraction as F
import itertools, math, unittest

def eq_sqp(x,y,eta):
    # f=(x²+y²)/2, h=y-x²-1; exact equality QP.
    h=y-x*x-1;B=1-2*eta
    dx=-x*(3+2*x*x)/(B+4*x*x)
    dy=2*x*dx-h
    unew=-y-dy
    return dx,dy,unew

class SQP(unittest.TestCase):
    def test_exact_kkt_equivalence(self):
        for x,y,eta in itertools.product((F(-1,4),F(1,2),F(0)),(F(1),F(5,4)),(F(-1),F(-3,4))):
            dx,dy,unew=eq_sqp(x,y,eta);h=y-x*x-1;B=1-2*eta
            self.assertEqual(-2*x*dx+dy,-h)
            self.assertEqual(B*dx-2*x*unew,-x)
            self.assertEqual(dy+unew,-y)
            du=unew-eta
            self.assertEqual(B*dx-2*x*du,-(x-2*x*eta))
            self.assertEqual(dy+du,-(y+eta))

    def test_local_quadratic_convergence(self):
        for a,b,c in itertools.product(range(-3,4),repeat=3):
            x=F(a,100);y=1+F(b,100);eta=-1+F(c,100)
            dx,dy,unew=eq_sqp(x,y,eta)
            old2=x*x+(y-1)**2+(eta+1)**2
            new2=(x+dx)**2+(y+dy-1)**2+(unew+1)**2
            self.assertLessEqual(new2,100*old2*old2)

    def test_merit_directional_decrease(self):
        for x,y,eta in itertools.product((F(-1,2),F(0),F(1,2)),(F(3,4),F(1),F(5,4)),(F(-1),F(-3,4))):
            dx,dy,unew=eq_sqp(x,y,eta);rho=abs(unew)+1
            h=y-x*x-1
            deriv=x*dx+y*dy-rho*abs(h)
            bound=-(1-2*eta)*dx*dx-dy*dy-(rho-abs(unew))*abs(h)
            self.assertLessEqual(deriv,bound)

    def test_maratos_example(self):
        for c,s in [(F(4,5),F(3,5)),(F(12,13),F(5,13)),(F(99,101),F(20,101))]:
            self.assertEqual(c*c+s*s,1)
            x,y=-c,s;dx,dy=-s*s,-c*s
            self.assertEqual(x*dx+y*dy,0)
            hnew=(x+dx)**2+(y+dy)**2-1
            self.assertEqual(hnew,s*s)
            self.assertEqual(dx+2*hnew,s*s) # rho=2, merit increases
            self.assertLess(dx,0)            # directional derivative

    def test_second_order_correction(self):
        x,y=F(-4,5),F(3,5);dx,dy=F(-9,25),F(-12,25)
        hnew=(x+dx)**2+(y+dy)**2-1
        cx,cy=-hnew*x/2,-hnew*y/2
        self.assertEqual(2*(x*cx+y*cy),-hnew)
        self.assertEqual((x+dx+cx)**2+(y+dy+cy)**2-1,hnew*hnew/4)

    def test_filter_alternatives(self):
        gv,gf=F(1,10),F(1,20);v,f=F(1),F(5)
        accept=lambda w,h:(w<=(1-gv)*v or h<=f-gf*v)
        self.assertTrue(accept(F(4,5),F(6)))
        self.assertTrue(accept(F(2),F(49,10)))
        self.assertFalse(accept(F(19,20),F(51,10)))

if __name__=="__main__":
    unittest.main()
