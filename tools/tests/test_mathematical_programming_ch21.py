"""Least squares, conditioning, Tikhonov and nonlinear steps."""
from fractions import Fraction as F
import itertools, math, unittest

class LeastSquaresInverse(unittest.TestCase):
    def test_linear_fit(self):
        a,c=F(5,3),F(1,2)
        t=[-1,0,1];b=[1,2,2]
        residual=[y-a-c*x for x,y in zip(t,b)]
        self.assertEqual(residual,[F(-1,6),F(1,3),F(-1,6)])
        self.assertEqual(sum(residual),0)
        self.assertEqual(sum(x*r for x,r in zip(t,residual)),0)
        for u,v in itertools.product(range(-3,4),repeat=2):
            q=sum((r-u-v*x)**2 for r,x in zip(residual,t))
            self.assertGreaterEqual(q,sum(r*r for r in residual))

    def test_condition_and_data_perturbation(self):
        for s in (F(1),F(1,2),F(1,10),F(1,1000)):
            cond=1/s;normal_cond=1/(s*s)
            self.assertEqual(normal_cond,cond*cond)
            for a,b in itertools.product(range(-3,4),repeat=2):
                db=(F(a,100),F(b,100))
                dx=(db[0],db[1]/s)
                self.assertLessEqual(sum(x*x for x in dx),sum(v*v for v in db)/s**2)

    def test_general_tikhonov(self):
        # A=(1,1), D=(0,2): unique x=(b,0), even though A alone is rank deficient.
        for datum in range(-4,5):
            b=F(datum)
            for lam in (F(1,100),F(1),F(3)):
                self.assertGreater(4*lam,0)  # determinant of A^T A + lambda D^T D
                for a,c in itertools.product(range(-2,3),repeat=2):
                    x,y=b+F(a),F(c)
                    q=(x+y-b)**2/2+lam*(2*y)**2/2
                    self.assertEqual(q==0,a==0 and c==0)

    def test_tikhonov_filter_bound(self):
        for a,b in itertools.product(range(1,12),repeat=2):
            s=F(a,10);lam=F(b,100)
            h=s/(s*s+lam)
            self.assertLessEqual(h*h,1/(4*lam))
            self.assertLessEqual(h,1/s)
        s=F(1,1000);data=F(11,1000);lam=F(1,10000)
        self.assertEqual(data/s,11)
        self.assertEqual(s*data/(s*s+lam),F(11,101))

    def test_gauss_newton_zero_residual_local(self):
        for i in range(-10,11):
            x=F(2)+F(i,100)
            g=2*x*(x*x-4)+(x-2);B=4*x*x+1
            xn=x-g/B
            self.assertLessEqual(abs(float(xn-2)),(2/math.sqrt(17))*float((x-2)**2)+1e-14)
            self.assertEqual(xn-2,2*x*(x-2)**2/B)

    def test_lm_example(self):
        f=lambda t:((t*t-4)**2+(t-2)**2)/2
        x=F(1);J2=4*x*x+1;g=2*x*(x*x-4)+(x-2)
        gn=-g/J2;lm=-g/(J2+3)
        self.assertEqual(gn,F(7,5));self.assertEqual(lm,F(7,8))
        self.assertEqual(f(x),5)
        self.assertEqual(f(x+gn),F(1018,625));self.assertEqual(f(x+lm),F(1025,8192))
        self.assertLess(f(x+lm),f(x+gn))

    def test_lm_descent_and_limit(self):
        for a,b in itertools.product(range(-5,6),repeat=2):
            x=F(a,3);r=F(b,2);J=x;g=J*r
            if g==0:continue
            for lam in (F(1,5),F(1),F(10),F(100)):
                d=-g/(J*J+lam)
                self.assertLess(g*d,0)
                self.assertLessEqual(abs(d),abs(g)/lam)
                self.assertEqual(abs(lam*d+g),abs(g)*J*J/(J*J+lam))

if __name__=="__main__":
    unittest.main()
