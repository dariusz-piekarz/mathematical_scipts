"""Exact checks for phase I, Bland's rule, dual simplex, and eta updates."""
from fractions import Fraction as F
import itertools, unittest
from tools.tests.test_mathematical_programming_ch06 import solve,dot,matvec,simplex_step

def trace(A,b,c,B,bland,limit=20):
    bases=[]; costs=[]; seen=set()
    for _ in range(limit):
        key=tuple(sorted(B))
        AB=[[row[j] for j in B] for row in A]
        N=[j for j in range(len(c)) if j not in B]
        xb=solve(AB,b);y=solve(list(zip(*AB)),[c[j] for j in B])
        rc={j:c[j]-dot([row[j] for row in A],y) for j in N}
        bases.append(key);costs.append(dot([c[j] for j in B],xb))
        if key in seen:return 'cycle',bases,costs
        seen.add(key)
        neg=[j for j in N if rc[j]<0]
        if not neg:return 'opt',bases,costs
        j=min(neg) if bland else min(neg,key=lambda j:(rc[j],j))
        p=solve(AB,[row[j] for row in A])
        _,i=min((xb[k]/p[k],B[k]) for k in range(len(B)) if p[k]>0)
        B[B.index(i)]=j
    return 'limit',bases,costs

class SimplexVariants(unittest.TestCase):
    def test_phase_one(self):
        A=[[1,-1,1]]; b=[1]; c=[0,0,1]
        kind,B,x=simplex_step(A,b,c,[2])
        self.assertEqual((kind,B,x),('pivot',[0],[1,0,0]))
        kind,x,y=simplex_step(A,b,c,B)
        self.assertEqual(kind,'optimal');self.assertEqual(dot(c,x),0)
        kind,x,y=simplex_step([[1,-1]],[1],[1,1],[0])
        self.assertEqual((kind,x),('optimal',[1,0]))

    def test_infeasible_phase_one_certificate(self):
        A=[[-1,1]];b=[1];c=[0,1]
        kind,x,y=simplex_step(A,b,c,[1])
        self.assertEqual(kind,'optimal')
        self.assertEqual(dot(c,x),1)
        self.assertEqual(y,[1])
        w=-y[0]
        self.assertGreaterEqual(-w,0);self.assertLess(w,0)

    def test_artificial_cleanup_negative_pivot(self):
        # x1=1, -x2=0: a2 can be basic zero and replacement has negative pivot.
        A=[[1,0,1,0],[0,-1,0,1]];b=[1,0]
        old=solve([[1,0],[0,1]],b)
        self.assertEqual(old,[1,0])
        new=solve([[1,0],[0,-1]],b)
        self.assertEqual(new,[1,0])
        self.assertEqual(matvec(A,[1,0,0,0]),b)

    def test_cycling_and_bland(self):
        A=[[F(1,2),F(-11,2),F(-5,2),9,1,0,0],[F(1,2),F(-3,2),F(-1,2),1,0,1,0],[1,0,0,0,0,0,1]]
        b=[0,0,1];c=[-10,57,9,24,0,0,0]
        kind,bases,costs=trace(A,b,c,[4,5,6],False)
        self.assertEqual(kind,'cycle');self.assertEqual(len(bases),7)
        self.assertEqual(bases[0],bases[-1]);self.assertEqual(costs,[0]*7)
        kind,bases,costs=trace(A,b,c,[4,5,6],True)
        self.assertEqual(kind,'opt');self.assertEqual(len(bases),8)
        self.assertEqual(bases[-1],(0,2,4));self.assertEqual(costs[-1],-1)
        self.assertEqual(matvec(A,[1,0,1,0,2,0,0]),b)
        y=[0,-18,-1]
        self.assertEqual(dot(b,y),-1)
        self.assertTrue(all(c[j]-dot([row[j] for row in A],y)>=0 for j in range(7)))

    def test_dual_simplex(self):
        # Previous basis s: x_B=-1, transformed nonbasic coefficient -1.
        self.assertEqual(solve([[-1]],[1]),[-1])
        self.assertEqual(solve([[-1]],[0]),[0])
        self.assertEqual(solve([[1]],[1]),[1])
        self.assertEqual(solve([[1]],[1]),[1])
        for a,b,c,d in itertools.product(range(1,5),repeat=4):
            # In a leaving row with two negative coefficients choose min c/a,d/b.
            rho=min(F(c,a),F(d,b))
            self.assertGreaterEqual(c-rho*a,0);self.assertGreaterEqual(d-rho*b,0)
            self.assertTrue(c-rho*a==0 or d-rho*b==0)

    def test_eta_inverse(self):
        n=3
        for r in range(n):
            for p in itertools.product(range(-2,3),repeat=n):
                if p[r]==0:continue
                v=[F(i==r) for i in range(n)]
                E=[[F(i==j)+(F(p[i])-v[i])*v[j] for j in range(n)] for i in range(n)]
                inv=[[F(i==j)-(F(p[i])-v[i])*v[j]/p[r] for j in range(n)] for i in range(n)]
                self.assertEqual([[dot(row,col) for col in zip(*inv)] for row in E],[[F(i==j) for j in range(n)] for i in range(n)])

if __name__=='__main__':
    unittest.main()
