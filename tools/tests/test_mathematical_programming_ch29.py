"""Exact penalty and multiplier iterations with explicit checks."""
from fractions import Fraction as F
import itertools, unittest

class PenaltyMultiplier(unittest.TestCase):
    def test_quadratic_penalty_inexact(self):
        for rho in (F(1,2),F(1),F(2),F(5),F(100)):
            x=-1/rho
            p=lambda x:x+rho*x*x/2
            self.assertNotEqual(x,0)
            for i in range(-10,11):
                t=F(i,5)
                self.assertGreaterEqual(p(t),p(x))
                self.assertEqual(p(t)-p(x),rho*(t-x)**2/2)

    def test_exact_penalty_threshold(self):
        xs=[F(i,5) for i in range(-10,11)]
        for rho in (F(3,2),F(2),F(3)):
            self.assertTrue(all(x+rho*abs(x)>0 for x in xs if x!=0))
        self.assertTrue(all(x+abs(x)==0 for x in xs if x<=0))
        self.assertTrue(all(x+F(1,2)*abs(x)<0 for x in xs if x<0))

    def test_penalty_saddle_bound(self):
        # min .5*x² subject x=1, y*=-1, threshold 1
        for rho in (F(3,2),F(2),F(3)):
            for i in range(-12,13):
                x=F(i,6);p=x*x/2+rho*abs(x-1)
                self.assertGreaterEqual(p,F(1,2)+(rho-1)*abs(x-1))
                if x!=1:self.assertGreater(p,F(1,2))

    def test_scalar_multiplier_iteration_exact(self):
        for rho,y0 in itertools.product((F(1,2),F(1),F(2),F(5)),range(-3,4)):
            y=F(y0)
            for k in range(10):
                x=(rho-y)/(1+rho);yn=y+rho*(x-1)
                self.assertEqual(yn+1,(y+1)/(1+rho))
                self.assertEqual(x-1,-(y+1)/(1+rho))
                self.assertLessEqual((yn+1)**2+rho*rho*(x-1)**2,(y+1)**2)
                self.assertGreaterEqual(x*x/2-F(1,2),x-1)
                self.assertLessEqual(x*x/2-F(1,2),-yn*(x-1))
                y=yn

    def test_dual_prox_identity(self):
        # d(y)= -y²/2-y for f(x)=x²/2, Ax=b=1.
        d=lambda y:-y*y/2-y
        for a,b in itertools.product(range(-3,4),range(1,5)):
            y=F(a);rho=F(b,2);yn=(y-rho)/(1+rho)
            for i in range(-7,8):
                cand=F(i,3)
                psi=lambda v:d(v)-(v-y)**2/(2*rho)
                self.assertGreaterEqual(psi(yn)-psi(cand),(cand-yn)**2/(2*rho))

    def test_eliminate_slack_and_multiplier_update(self):
        for g,lam,rho in itertools.product(map(F,range(-4,5)),(F(0),F(1),F(2)),(F(1,2),F(1),F(3))):
            s=max(0,-g-lam/rho)
            p=lambda t:lam*(g+t)+rho*(g+t)**2/2
            projected=max(0,lam+rho*g)
            self.assertEqual(p(s),(projected**2-lam*lam)/(2*rho))
            self.assertEqual(lam+rho*(g+s),projected)
            for i in range(10):self.assertGreaterEqual(p(F(i,2)),p(s))
            if projected==lam:self.assertLessEqual(g,0);self.assertEqual(lam*g,0)

if __name__=="__main__":
    unittest.main()
