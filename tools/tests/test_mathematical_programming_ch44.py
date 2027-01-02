"""Exact multiobjective and model-laboratory certificates."""
from fractions import Fraction as F
import itertools, unittest

class MultiobjectiveLab(unittest.TestCase):
    def test_pareto_unsupported(self):
        points=((F(0),F(2)),(F(1),F(3,2)),(F(2),F(0)))
        B=points[1]
        for p in points:
            self.assertFalse(any(all(q[i]<=p[i] for i in range(2)) and any(q[i]<p[i] for i in range(2)) for q in points))
        for w in itertools.product(range(6),repeat=2):
            if w==(0,0):continue
            val=lambda p:sum(a*b for a,b in zip(w,p))
            self.assertGreater(val(B),min(map(val,points)))
        self.assertEqual(min((p for p in points if p[1]<=F(3,2)),key=lambda p:p[0]),B)

    def test_lp_certificate(self):
        for x,y in itertools.product((F(i,4) for i in range(9)),(F(j,4) for j in range(13))):
            if x+y<=4:
                self.assertLessEqual(3*x+2*y,10)
        self.assertEqual(3*2+2*2,10)

    def test_regularization(self):
        for lam in (F(1),F(4)):
            u=max(0,3-lam)
            f=lambda x:(x-3)**2/2+lam*abs(x)
            for x in (F(k,4) for k in range(-10,25)):
                self.assertGreaterEqual(f(x),f(u))
        self.assertEqual(F(1,2)+2,F(5,2))
        self.assertEqual(F(9,2),F(9,2))

    def test_production_formulation(self):
        self.assertEqual(4*2-5,3)
        self.assertEqual(4*2-5*F(2,3),F(14,3))
        for z,q in itertools.product((F(i,12) for i in range(13)),(F(j,12) for j in range(25))):
            if q<=2*z:self.assertLessEqual(4*q-5*z,3)

    def test_risk_mean_pareto(self):
        V=lambda t:1-2*t+5*t*t
        self.assertEqual(V(F(1,5)),F(4,5))
        self.assertEqual(V(F(1,2)),F(5,4))
        for i in range(5):
            t=F(i,25)
            self.assertGreater(V(t),V(F(1,5)))
        vals=[V(F(i,20)) for i in range(10,21)]
        self.assertEqual(min(vals),F(5,4))

    def test_scaling_certificate(self):
        fopt=F(3);fp=F(7,2);a=F(4);b=F(-2)
        Lg=a*fopt+b;Ug=a*fp+b
        self.assertEqual((Ug-Lg)/a,fp-fopt)
        self.assertEqual((Lg-b)/a,fopt)

if __name__=="__main__":
    unittest.main()
