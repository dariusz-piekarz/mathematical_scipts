"""Derivative-free search, noisy differences, model geometry and simplex confinement."""
from fractions import Fraction as F
import itertools, math, unittest

class DerivativeFree(unittest.TestCase):
    def test_positive_spanning(self):
        for g in itertools.product(range(-3,4),repeat=3):
            m=max(abs(a) for a in g)
            self.assertGreaterEqual(3*m*m,sum(a*a for a in g))

    def test_failed_poll_exact_bound(self):
        f=lambda x,y:(x-F(1,4))**2+2*(y-F(1,4))**2
        for x,y,h in itertools.product((F(0),F(1,4),F(1,2)),(F(0),F(1,4),F(1,2)),(F(1,4),F(1,2),F(1))):
            c=F(1,8);L=F(4)
            if all(f(x+h*dx,y+h*dy)>f(x,y)-c*h*h for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))):
                g2=4*(x-F(1,4))**2+16*(y-F(1,4))**2
                self.assertLessEqual(g2,2*((c+L/2)*h)**2)

    def test_search_complexity(self):
        f=lambda x:(x-F(1,4))**2
        for eps in (F(1,8),F(1,16),F(1,32)):
            x=F(0);h=F(1);c=F(1,8);L=F(2);delta=eps/(c+L/2)
            J=0
            while F(1,2)**J>delta:J+=1
            N=int(f(x)/(c*F(1,2)**(2*J)))+J+1
            for k in range(N):
                choices=[x+h*d for d in (1,-1) if f(x+h*d)<=f(x)-c*h*h]
                if choices:x=choices[0]
                else:
                    if h<=delta:
                        self.assertLessEqual(abs(2*(x-F(1,4))),eps)
                        break
                    h/=2
            else:self.fail("no qualifying failed poll")

    def test_noisy_difference(self):
        for x,h,eta in itertools.product((F(-2),F(0),F(1,2)),(F(1,8),F(1,2),F(1)),(F(0),F(1,100),F(1,4))):
            for e0,e1 in itertools.product((-eta,eta),repeat=2):
                est=((x+h)**2+e1-x*x-e0)/h
                self.assertLessEqual(abs(est-2*x),h+2*eta/h)

    def test_affine_model(self):
        # f=x^2+2y^2 model on x0=(0,0), coordinate samples h.
        for h in (F(1,8),F(1,2),F(2)):
            b=(h,2*h);g=(F(0),F(0))
            # ||b-g||^2=5h^2; bound squared=8h^2 with L=4.
            self.assertLessEqual(sum((a-z)**2 for a,z in zip(b,g)),8*h*h)

    def test_nelder_mead_affine_confinement(self):
        pts=[(F(-1),F(0)),(F(0),F(0)),(F(1),F(0))]
        c=tuple((a+b)/2 for a,b in zip(pts[0],pts[1]))
        r=tuple(2*a-b for a,b in zip(c,pts[-1]))
        e=tuple(2*a-b for a,b in zip(r,c))
        o=tuple((a+b)/2 for a,b in zip(c,r))
        i=tuple((a+b)/2 for a,b in zip(c,pts[-1]))
        shrink=[tuple((a+b)/2 for a,b in zip(pts[0],p)) for p in pts[1:]]
        for x,y in [r,e,o,i]+shrink:
            self.assertEqual(y,0)
            self.assertGreaterEqual(x*x+(y-1)**2,1)

if __name__=="__main__":
    unittest.main()
