"""Exact certificate checks for the linear duality chapter."""
from fractions import Fraction as F
import itertools, unittest

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def matvec(A,x): return [dot(row,x) for row in A]
def trans(A): return list(zip(*A))

class LinearAlternatives(unittest.TestCase):
    def test_farkas_certificate_projection(self):
        A=[[1,0],[1,1]]; b=[2,1]; y=[-1,1]
        self.assertEqual(matvec(trans(A),y),[0,1])
        self.assertEqual(dot(b,y),-1)
        p=[F(3,2),F(3,2)]; d=[p[0]-b[0],p[1]-b[1]]
        self.assertEqual([2*v for v in d],y)
        for u,v in itertools.product(range(11),repeat=2):
            z=matvec(A,[F(u,5),F(v,5)])
            self.assertGreaterEqual(dot(d,z),0)
            self.assertLessEqual(dot([-v for v in d],[z[i]-p[i] for i in range(2)]),0)

    def test_gordan(self):
        self.assertEqual(matvec([[1,-2]],[2,1]),[0])
        self.assertEqual(matvec(trans([[1,2]]),[1]),[1,2])
        for a,b in itertools.product(range(8),repeat=2):
            if a+b:
                self.assertGreater(a+2*b,0)

    def test_weak_duality_and_gap(self):
        A=[[1,2,1],[0,1,1]]
        c=[1,4,2]
        for x in itertools.product(range(5),repeat=3):
            b=matvec(A,x)
            for y in itertools.product(range(-3,4),repeat=2):
                slack=[c[i]-v for i,v in enumerate(matvec(trans(A),y))]
                if min(slack)<0: continue
                gap=dot(c,x)-dot(b,y)
                self.assertEqual(gap,dot(slack,x))
                self.assertGreaterEqual(gap,0)
                self.assertEqual(gap==0,all(a*b==0 for a,b in zip(slack,x)))

    def test_resource_dual(self):
        A=[[1,2],[2,1]]; b=[4,4];c=[1,1]
        x=[F(4,3),F(4,3)]; y=[F(1,3),F(1,3)]
        self.assertEqual(matvec(A,x),b)
        self.assertEqual(matvec(trans(A),y),c)
        self.assertEqual(dot(c,x),F(8,3))
        self.assertEqual(dot(b,y),F(8,3))

    def test_free_variable_unboundedness(self):
        for t in range(101):
            x,z=t,1-t
            self.assertGreaterEqual(x,0)
            self.assertEqual(x+z,1)
            self.assertEqual(x+2*z,2-t)
        self.assertGreater(2,1)

    def test_strong_duality_contradiction_witness(self):
        # If t>0, the Farkas vector gives a feasible primal point u/t.
        A=[[1,1]]; b=[2]; c=[1,3]
        for t in range(1,11):
            for u1 in range(2*t+1):
                u=[F(u1),F(2*t-u1)]
                self.assertEqual(matvec(A,u),[2*t])
                self.assertEqual(matvec(A,[v/t for v in u]),b)
                self.assertGreaterEqual(dot(c,u),2*t)
        # t=0 and negative cost gives a genuine feasible decreasing ray.
        A=[[1,0]]; b=[1]; c=[0,-1]; x0=[1,0]; u=[0,1]
        self.assertEqual(matvec(A,u),[0])
        self.assertLess(dot(c,u),0)
        for t in range(10):
            x=[x0[i]+t*u[i] for i in range(2)]
            self.assertEqual(matvec(A,x),b)
            self.assertEqual(dot(c,x),-t)

    def test_infeasible_primal_dual_ray(self):
        A=[[1]]; b=[-1]; c=[0]; w=[1]; y0=[0]
        self.assertGreaterEqual(matvec(trans(A),w)[0],0)
        self.assertLess(dot(b,w),0)
        for t in range(10):
            y=[y0[0]-t*w[0]]
            self.assertLessEqual(matvec(trans(A),y)[0],c[0])
            self.assertEqual(dot(b,y),t)

if __name__=='__main__':
    unittest.main()
