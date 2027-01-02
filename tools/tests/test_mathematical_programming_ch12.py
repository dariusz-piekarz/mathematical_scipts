"""Exact quadratic identities, KKT systems and active-set steps."""
from fractions import Fraction as F
import itertools, unittest
from tools.tests.test_mathematical_programming_ch06 import solve,dot,matvec

def f(Q,c,x):return dot(x,matvec(Q,x))/2+dot(c,x)

class QuadraticProgramming(unittest.TestCase):
    def test_unconstrained_semidefinite(self):
        Q=[[F(2),F(0)],[F(0),F(0)]];c=[-4,0];star=[F(2),F(0)]
        self.assertEqual(matvec(Q,star),[4,0])
        for a,b in itertools.product(range(-5,6),repeat=2):
            x=[F(a,2),F(b,2)]
            self.assertEqual(f(Q,c,x)-f(Q,c,star),(x[0]-2)**2)
        for t in range(10):
            self.assertEqual(f(Q,[-4,-1],[F(2),F(t)]),-4-t)

    def test_reduced_indefinite_hessian(self):
        Q=[[-2,0],[0,4]];c=[0,0]
        self.assertEqual(dot([1,1],matvec(Q,[1,1])),2)
        for a in range(-25,26):
            y=F(a,7);x=1+y
            self.assertEqual(f(Q,c,[x,y]),(y-1)**2-2)
        self.assertEqual(solve([[-2,0,1],[0,4,-1],[1,-1,0]],[0,0,1]),[2,1,4])

    def test_active_set_example(self):
        x=[F(0),F(0)];d=[F(2),F(1)]
        step=F(2,3)
        x=[u+step*v for u,v in zip(x,d)]
        self.assertEqual(x,[F(4,3),F(2,3)])
        d1,d2,lam=solve([[1,0,1],[0,1,1],[1,1,0]],[F(2,3),F(1,3),0])
        d=[d1,d2]
        self.assertEqual(d,[F(1,6),-F(1,6)])
        g=[x[0]-2,x[1]-1]
        self.assertEqual([d[i]+g[i]+lam for i in range(2)],[0,0])
        x=[u+v for u,v in zip(x,d)]
        self.assertEqual(x,[F(3,2),F(1,2)])
        self.assertEqual(sum((u-v)**2 for u,v in zip(x,[2,1]))/2,F(1,4))
        self.assertEqual([x[0]-2+lam,x[1]-1+lam],[0,0])

    def test_step_descent(self):
        for a,b in itertools.product(range(-4,5),repeat=2):
            d=[F(a,3),F(b,3)]
            if d==[0,0]:continue
            Q=[[2,0],[0,1]];x=[F(0),F(0)];c=[-2*d[0],-d[1]]
            q=dot(d,matvec(Q,d))
            for t in (F(1,4),F(1,2),F(1)):
                self.assertEqual(f(Q,c,[t*v for v in d])-f(Q,c,x),(-t+t*t/2)*q)
                self.assertLess((-t+t*t/2)*q,0)

    def test_saddle_system_positive_reduced(self):
        for a,b in itertools.product(range(1,5),repeat=2):
            Q=[[a,0],[0,b]]
            x1,x2,nu=solve([[a,0,1],[0,b,1],[1,1,0]],[0,0,1])
            self.assertEqual(x1+x2,1)
            self.assertEqual(a*x1+nu,0);self.assertEqual(b*x2+nu,0)

if __name__=='__main__':
    unittest.main()
