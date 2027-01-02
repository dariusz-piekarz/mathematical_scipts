"""Exact scenario, CVaR, SAA and L-shaped checks."""
from fractions import Fraction as F
import itertools, unittest

class StochasticProgramming(unittest.TestCase):
    def test_scenario_equivalent(self):
        for x in (F(0),F(1),F(2),F(3),F(4)):
            recourse=[max(F(0),d-x) for d in (1,3)]
            hs=3*x+2*sum(recourse)
            self.assertEqual(hs,(3*x+4*recourse[0]+3*x+4*recourse[1])/2)

    def test_newsvendor_information(self):
        H=lambda x:3*x+2*max(0,1-x)+2*max(0,3-x)
        vals=[H(F(k,10)) for k in range(41)]
        self.assertEqual(min(vals),7)
        self.assertEqual(H(1),7)
        ev=H(2);pi=F(3)*(1+3)/2
        self.assertEqual((H(1)-pi,ev-H(1)),(1,1))

    def test_cvar_quantile(self):
        losses=(F(3),F(11));alpha=F(1,2)
        phi=lambda eta:eta+sum(max(0,z-eta) for z in losses)/(2*(1-alpha))
        for eta in range(3,12):self.assertEqual(phi(F(eta)),11)
        self.assertGreater(phi(F(2)),11)
        self.assertGreater(phi(F(12)),11)

    def test_cvar_lp_and_convexity_scalar(self):
        def risk(losses,alpha):
            return min(eta+sum(max(0,z-eta) for z in losses)/(len(losses)*(1-alpha)) for eta in losses)
        for x,y,t in itertools.product((F(0),F(1),F(3)),(F(0),F(2),F(3)),(F(1,3),F(1,2))):
            z=lambda v:(v*v,(v-2)**2)
            a=F(1,2)
            self.assertLessEqual(risk(z(t*x+(1-t)*y),a),t*risk(z(x),a)+(1-t)*risk(z(y),a))

    def test_saa_uniform_bound(self):
        # finite scenarios with sample frequencies deterministic examples
        for n1,n2 in ((3,2),(4,4),(1,9),(10,1)):
            N=n1+n2
            def H(x):return F(1,2)*x*x+F(1,2)*(x-1)**2
            def Hn(x):return (n1*x*x+n2*(x-1)**2)/N
            for i in range(11):
                x=F(i,10)
                self.assertLessEqual(abs(Hn(x)-H(x)),abs(F(n1,N)-F(1,2)))

    def test_l_shaped_cuts(self):
        # x in [0,2], y>=0, W=(1,-1) for shortage relation y-z=D-x
        for x in (F(0),F(1),F(2)):
            for d in (1,3):
                Q=4*max(0,d-x)
                self.assertGreaterEqual(Q,4*(d-x))
                self.assertGreaterEqual(Q,0)

if __name__=="__main__":
    unittest.main()
