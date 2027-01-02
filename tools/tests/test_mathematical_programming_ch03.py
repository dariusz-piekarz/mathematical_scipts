"""Numerical and exact algebra support for PRMO-03."""
from fractions import Fraction as F
import itertools, math, unittest

class Conditioning(unittest.TestCase):
    def test_residual_bounds_diagonal(self):
        for d in (F(1),F(1,2),F(1,10),F(1,1000)):
            k=1/d
            for a,b in itertools.product(range(-5,6),repeat=2):
                eh=(F(a,7),F(b,7))
                r2=eh[0]**2+d*d*eh[1]**2
                b2=1+d*d
                e2=eh[0]**2+eh[1]**2
                self.assertLessEqual(r2/(b2*k*k),e2/2)
                self.assertLessEqual(e2/2,k*k*r2/b2)

    def test_backward_error_construction(self):
        for a,b in itertools.product(range(-4,5),repeat=2):
            A=(1.,.1); x=(float(a),float(b)); rhs=(1.,.1)
            r=tuple(rhs[i]-A[i]*x[i] for i in range(2))
            rn=math.hypot(*r); xn=math.hypot(*x); bn=math.hypot(*rhs)
            den=xn+bn
            eta=rn/den
            if xn==0:
                self.assertAlmostEqual(eta,1)
                continue
            E=[[r[i]*x[j]/(den*xn) for j in range(2)] for i in range(2)]
            d=[-bn*r[i]/den for i in range(2)]
            for i in range(2):
                self.assertAlmostEqual(sum(E[i][j]*x[j] for j in range(2))-d[i],r[i])
            self.assertAlmostEqual(math.hypot(*d),eta*bn)
            # Frobenius norm equals operator norm for this rank-one matrix.
            self.assertAlmostEqual(math.sqrt(sum(v*v for row in E for v in row)),eta)

    def test_quadratic_certificate(self):
        for mu,L in ((F(1),F(1)),(F(1),F(100)),(F(1,10),F(3))):
            for a,b in itertools.product(range(-8,9),repeat=2):
                x,y=F(a,3),F(b,3)
                err2=x*x+y*y
                gap=(mu*x*x+L*y*y)/2
                grad2=mu**2*x*x+L**2*y*y
                self.assertLessEqual(mu*err2/2,gap)
                self.assertLessEqual(gap,L*err2/2)
                self.assertLessEqual(grad2/(2*L),gap)
                self.assertLessEqual(gap,grad2/(2*mu))

    def test_scaling(self):
        for a,b in itertools.product(range(-10,11),repeat=2):
            u,v=F(a,3),F(b,3)
            x,y=u,v/10
            self.assertEqual((x*x+100*y*y)/2,(u*u+v*v)/2)

    def test_rounding_products(self):
        for k in range(1,8):
            for u in (F(0),F(1,100),F(1,2*k)):
                for signs in itertools.product((-1,0,1),repeat=k):
                    product=math.prod(1+s*u for s in signs)
                    self.assertLessEqual(abs(product-1),k*u/(1-k*u))

    def test_bit_length(self):
        a=2
        for k in range(11):
            self.assertEqual(a.bit_length(),2**k+1)
            a*=a

    def test_scaled_constraint(self):
        for k in range(1,20):
            a=F(1,10**k)
            self.assertEqual(max(a*(1-0),0),a)
            self.assertEqual(max(1-0,0),1)

if __name__=='__main__':
    unittest.main()
