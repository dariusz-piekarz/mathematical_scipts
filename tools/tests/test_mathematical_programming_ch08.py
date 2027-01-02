"""Exact sensitivity and parametric LP checks."""
from fractions import Fraction as F
import itertools, unittest
from tools.tests.test_mathematical_programming_ch06 import solve,dot,matvec

def vertices(t):
    # Intersections of the five boundary lines u=0,v=0,u=2,v=3,u+v=t.
    lines=[(1,0,0),(0,1,0),(1,0,2),(0,1,3),(1,1,t)]
    points=set()
    for (a,b,r),(c,d,s) in itertools.combinations(lines,2):
        det=a*d-b*c
        if not det:continue
        u=F(d*r-b*s,det);v=F(a*s-c*r,det)
        if 0<=u<=2 and 0<=v<=3 and u+v<=t:points.add((u,v))
    return points

class ParametricLP(unittest.TestCase):
    def test_rhs_piecewise(self):
        for i in range(-10,81):
            t=F(i,10);P=vertices(t)
            if t<0:self.assertFalse(P);continue
            val=max(3*u+2*v for u,v in P)
            expect=3*t if t<=2 else (2*t+2 if t<=5 else F(12))
            self.assertEqual(val,expect)

    def test_cost_piecewise(self):
        P=vertices(F(4))
        for i in range(-50,51):
            a=F(i,10)
            val=max(a*u+2*v for u,v in P)
            expect=F(6) if a<=0 else (a+6 if a<=2 else 2*a+4)
            self.assertEqual(val,expect)
        self.assertEqual({p for p in P if 2*p[1]==6},{(0,3),(1,3)})
        self.assertEqual({p for p in P if 2*p[0]+2*p[1]==8},{(1,3),(2,2)})

    def test_basis_rhs_range(self):
        A=[[1,1,1,0,0],[1,0,0,1,0],[0,1,0,0,1]]
        B=[0,1,4];N=[2,3];c=[-3,-2,0,0,0]
        M=[[row[j] for j in B] for row in A]
        y=solve(list(zip(*M)),[c[j] for j in B])
        self.assertEqual(y,[-2,-1,0])
        for i in range(81):
            t=F(i,10);b=[t,2,3];x=solve(M,b)
            self.assertEqual(all(v>=0 for v in x),2<=t<=5)
            if 2<=t<=5:self.assertEqual(dot([c[j] for j in B],x),-2*t-2)
        self.assertTrue(all(c[j]-dot([r[j] for r in A],y)>=0 for j in N))

    def test_basis_cost_range(self):
        A=[[1,1,1,0,0],[1,0,0,1,0],[0,1,0,0,1]]
        B=[0,1,4];N=[2,3];M=[[r[j] for j in B] for r in A]
        for i in range(-30,61):
            a=F(i,10);c=[-a,-2,0,0,0]
            y=solve(list(zip(*M)),[c[j] for j in B])
            r=[c[j]-dot([row[j] for row in A],y) for j in N]
            self.assertEqual(all(v>=0 for v in r),a>=2)

    def test_joint_perturbation(self):
        # Scalar A=1 and b,c change together on the same basis.
        for i in range(-10,11):
            t=F(i,10)
            self.assertEqual((3+t)*(2+2*t),6+8*t+2*t*t)

    def test_support_prices(self):
        for i,j in itertools.product(range(0,61),repeat=2):
            t=F(i,10);r=F(j,10)
            def w(x):return min(3*x,2*x+2,F(12))
            slope=3 if t<=2 else (2 if t<=5 else 0)
            self.assertLessEqual(w(r),w(t)+slope*(r-t))

if __name__=='__main__':
    unittest.main()
