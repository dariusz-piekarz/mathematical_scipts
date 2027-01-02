"""Gradient descent exact and numerical inequalities."""
from fractions import Fraction as F
import math,itertools,unittest

def f(x,y):return (x*x+4*y*y)/2
class GradientMethods(unittest.TestCase):
    def test_exact_line_search(self):
        x,y=F(1),F(1,4)
        for k in range(12):
            g=(x,4*y);alpha=(g[0]**2+g[1]**2)/(g[0]**2+4*g[1]**2)
            self.assertEqual(alpha,F(2,5))
            self.assertEqual(f(x,y),F(5,8)*F(9,25)**k)
            x,y=x-alpha*g[0],y-alpha*g[1]

    def test_fixed_step_descent(self):
        L=F(4)
        for a,b,i in itertools.product(range(-3,4),range(-3,4),range(1,8)):
            x,y=F(a,3),F(b,3);step=F(i,16)
            xp,yp=x-step*x,y-step*4*y
            self.assertLessEqual(f(xp,yp),f(x,y)-step*(1-L*step/2)*(x*x+16*y*y))

    def test_convex_telescope(self):
        for a,b in itertools.product(range(-5,6),repeat=2):
            x,y=F(a,2),F(b,2);alpha=F(1,4)
            x1,y1=x-alpha*x,y-alpha*4*y
            self.assertLessEqual(f(x1,y1),(x*x+y*y-x1*x1-y1*y1)/(2*alpha))

    def test_strong_rate(self):
        for a,b in itertools.product(range(-5,6),repeat=2):
            x,y=F(a),F(b)
            g2=x*x+16*y*y
            self.assertGreaterEqual(g2,2*f(x,y))
            self.assertLessEqual(f(F(3,4)*x,F(0)),F(3,4)*f(x,y))

    def test_armijo_backtracking(self):
        for a,b in itertools.product(range(-5,6),repeat=2):
            if a==0 and b==0:continue
            x,y=F(a),F(b);alpha=F(2);beta=F(1,2);c1=F(1,4);L=F(4)
            g2=x*x+16*y*y
            while f(x-alpha*x,y-alpha*4*y)>f(x,y)-c1*alpha*g2:alpha*=beta
            self.assertGreaterEqual(alpha,min(F(2),2*beta*(1-c1)/L))

    def test_wolfe(self):
        # phi(t)= (1-t)^2, derivative at 0=-2.
        c1=F(1,4);c2=F(3,4);a=1-c1
        self.assertLessEqual((1-a)**2,1-2*c1*a)
        self.assertLessEqual(abs(-2*(1-a)),2*c2)

if __name__=='__main__':
    unittest.main()
