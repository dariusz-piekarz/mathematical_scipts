"""Cone barriers, local estimates and exact Newton certificates."""
from fractions import Fraction as F
import itertools, math, unittest
from tools.tests.test_mathematical_programming_ch06 import solve,dot

class ConeBarriers(unittest.TestCase):
    def test_soc_mixed_derivative(self):
        for h in itertools.product(range(-2,3),repeat=3):
            for v in itertools.product(range(-2,3),repeat=3):
                hh=2*sum(a*a for a in h);vv=2*sum(a*a for a in v)
                tv=-4*(h[0]*sum(a*a for a in v)+2*v[0]*dot(h[1:],v[1:]))
                self.assertLessEqual(tv*tv,4*hh*vv*vv)
    def test_soc_dual_support_and_dikin(self):
        for a,b,c in itertools.product(range(-5,6),repeat=3):
            if a>=0 and a*a>=b*b+c*c:
                self.assertLessEqual(2*(a*a+b*b+c*c),4*a*a)
            h=(F(a,10),F(b,10),F(c,10))
            if 2*dot(h,h)<1:
                self.assertGreater(1+h[0],0)
                self.assertGreater((1+h[0])**2,h[1]**2+h[2]**2)
    def test_log_homogeneous(self):
        x=[F(1),F(2),F(3)]
        grad=[-1/v for v in x]
        self.assertEqual(-dot(x,grad),len(x))
        self.assertEqual(sum(v*v/(v*v) for v in x),len(x))
        for z in itertools.product(range(4),repeat=3):
            local2=sum((F(a)/b)**2 for a,b in zip(z,x))
            support=sum(F(a)/b for a,b in zip(z,x))
            self.assertLessEqual(local2,support**2)
    def test_primal_path_following(self):
        x=[F(1)]*4;c=[F(0),F(1),F(2),F(3)];t=F(1,100)
        def newton(x,t):
            g=[t*c[i]-1/x[i] for i in range(4)]
            M=[[F(i==j)/x[i]**2 for j in range(4)]+[1] for i in range(4)]
            M.append([1,1,1,1,0])
            sol=solve(M,[-v for v in g]+[0])
            h=sol[:-1]
            return h,sum((h[i]/x[i])**2 for i in range(4))
        for _ in range(3):
            h,lam2=newton(x,t)
            self.assertLessEqual(lam2,F(1,64))
            t*=F(33,32)
            h,lam2=newton(x,t)
            self.assertLessEqual(lam2,F(1,16))
            x=[a+b for a,b in zip(x,h)]
            self.assertEqual(sum(x),4)
            self.assertTrue(all(v>0 for v in x))
            h,lam2=newton(x,t)
            self.assertLessEqual(lam2,F(1,64))
            r=[-h[i]/x[i]**2 for i in range(4)]
            y1=t*c[0]-1/x[0]-r[0]
            self.assertTrue(all(t*c[i]-1/x[i]-r[i]==y1 for i in range(4)))
            s=[(1/x[i]+r[i])/t for i in range(4)]
            self.assertTrue(all(v>=0 for v in s))
            self.assertEqual([y1/t+v for v in s],c)
            self.assertLessEqual(dot(s,x),(4+F(2,8))/t)
    def test_sdp_central_path(self):
        for mu in (.001,.01,.1,.25,.5,1,2,5):
            a=2*mu/(math.sqrt(1+4*mu*mu)+1-2*mu)
            x1=mu/a;x2=mu/(1+a)
            self.assertAlmostEqual(x1+x2,1)
            self.assertAlmostEqual(x2+a,2*mu)
            self.assertGreater(a,0)
    def test_short_step_constants(self):
        for nu in range(1,1001):
            eta=1/(16*math.sqrt(nu))
            self.assertLessEqual(1/8+eta*(1/8+math.sqrt(nu)),1/4)
            self.assertLess(1/9,1/8)
            self.assertGreaterEqual(math.log1p(eta),eta/2)
if __name__=='__main__':
    unittest.main()
