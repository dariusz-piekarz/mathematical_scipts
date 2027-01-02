"""Interior-point identities and conservative neighborhood estimates."""
from fractions import Fraction as F
import itertools, math, unittest
from tools.tests.test_mathematical_programming_ch06 import solve,dot,matvec

def direction(A,x,s,tau):
    n=len(x);m=len(A)
    ratio=[x[i]/s[i] for i in range(n)]
    w=[tau-x[i]*s[i] for i in range(n)]
    rhs=[-sum(A[k][j]*w[j]/s[j] for j in range(n)) for k in range(m)]
    M=[[sum(A[k][j]*ratio[j]*A[l][j] for j in range(n)) for l in range(m)] for k in range(m)]
    dy=solve(M,rhs)
    ds=[-dot([A[k][j] for k in range(m)],dy) for j in range(n)]
    dx=[(w[j]-x[j]*ds[j])/s[j] for j in range(n)]
    return dx,dy,ds

class InteriorPoint(unittest.TestCase):
    def test_exact_short_step(self):
        A=[[1,1,1,1]];x=[F(1)]*4;s=[F(i) for i in (8,9,10,11)]
        y=[F(-8)];b=[4];c=[0,1,2,3]
        for k in range(24):
            mu=dot(x,s)/4
            self.assertLessEqual(sum((a*d-mu)**2 for a,d in zip(x,s)),(mu/4)**2)
            tau=F(15,16)*mu
            dx,dy,ds=direction(A,x,s,tau)
            self.assertEqual(matvec(A,dx),[0]);self.assertEqual(dot(dx,ds),0)
            for i in range(4):
                self.assertEqual(s[i]*dx[i]+x[i]*ds[i],tau-x[i]*s[i])
                self.assertLessEqual(abs(dx[i]),x[i]/2)
                self.assertLessEqual(abs(ds[i]),s[i]/2)
            # Fractions grow superlinearly; exercise the proof for first three steps.
            x=[a+d for a,d in zip(x,dx)];s=[a+d for a,d in zip(s,ds)];y=[y[0]+dy[0]]
            self.assertTrue(all(v>0 for v in x+s))
            self.assertEqual(matvec(A,x),b)
            self.assertEqual([y[0]+v for v in s],c)
            self.assertEqual(dot(x,s)/4,tau)
            self.assertLessEqual(sum((a*d-tau)**2 for a,d in zip(x,s)),(tau/4)**2)
            if k==2:break

    def test_long_step_exact(self):
        A=[[1,1,1,1]];x=[F(1)]*4;s=[F(i) for i in (1,2,3,4)]
        gamma=F(1,4);sigma=F(1,2);mu=dot(x,s)/4
        alpha=min(F(1),gamma/16,sigma*(1-gamma)*gamma/32)
        dx,dy,ds=direction(A,x,s,sigma*mu)
        xp=[a+alpha*d for a,d in zip(x,dx)]
        sp=[a+alpha*d for a,d in zip(s,ds)]
        mup=dot(xp,sp)/4
        self.assertEqual(mup,(1-alpha*(1-sigma))*mu)
        self.assertTrue(all(v>0 for v in xp+sp))
        self.assertTrue(all(a*d>=gamma*mup for a,d in zip(xp,sp)))

    def test_update_formula(self):
        for x,s,dx,ds in itertools.product(range(1,5),range(1,5),range(-2,3),range(-2,3)):
            tau=x*s+s*dx+x*ds
            for alpha in (F(1,4),F(1,2),F(1)):
                self.assertEqual((x+alpha*dx)*(s+alpha*ds),(1-alpha)*x*s+alpha*tau+alpha*alpha*dx*ds)

    def test_short_step_bound(self):
        for n in range(1,1000):
            sigma=1-1/(8*math.sqrt(n))
            self.assertGreaterEqual(sigma,7/8)
            self.assertLessEqual(3/32,sigma/4)
            self.assertLessEqual(sigma,math.exp(-1/(8*math.sqrt(n))))

    def test_path_example(self):
        for mu in (.0001,.001,.01,.1,.25,.5,1,2.5,5,10):
            # stable reciprocal formula for s1
            s1=2*mu/(math.sqrt(1+4*mu*mu)+1-2*mu)
            s2=1+s1;x1=mu/s1;x2=mu/s2
            self.assertGreater(s1,0);self.assertGreater(x2,0)
            self.assertAlmostEqual(x1+x2,1)
            self.assertAlmostEqual(x1*s1,mu)
            self.assertAlmostEqual(x2*s2,mu)
            self.assertAlmostEqual(x2+s1,2*mu)
            self.assertAlmostEqual(x2,2*mu/(1+2*mu+math.sqrt(1+4*mu*mu)))

if __name__=='__main__':
    unittest.main()
