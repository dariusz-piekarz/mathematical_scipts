"""Exact TU, network duality, assignment and knapsack dynamic programming."""
from fractions import Fraction as F
import itertools, unittest

def det(M):
    n=len(M)
    if n==0:return 1
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(n))

class NetworkProgramming(unittest.TestCase):
    def test_tu_incidence_and_bound_rows(self):
        B=[[-1,-1,0],[1,0,-1],[0,1,1]]
        A=B+[[-v for v in r] for r in B]+[[int(i==j) for j in range(3)] for i in range(3)]+[[-int(i==j) for j in range(3)] for i in range(3)]
        for k in range(1,4):
            for rows in itertools.combinations(range(len(A)),k):
                for cols in itertools.combinations(range(3),k):
                    self.assertIn(det([[A[i][j] for j in cols] for i in rows]),(-1,0,1))

    def test_flow_dual(self):
        B=[[-1,-1,0],[1,0,-1],[0,1,1]]
        x=(1,0,1);u=(2,2,2);c=(1,5,2);p=(0,1,3);s=(0,0,0)
        b=[sum(a*v for a,v in zip(row,x)) for row in B]
        bt=[sum(B[i][j]*p[i] for i in range(3)) for j in range(3)]
        self.assertTrue(all(c[j]-bt[j]+s[j]>=0 for j in range(3)))
        self.assertEqual(sum(a*v for a,v in zip(c,x)),sum(a*v for a,v in zip(b,p))-sum(a*v for a,v in zip(u,s)))
        self.assertEqual(sum((c[j]-bt[j]+s[j])*x[j]+s[j]*(u[j]-x[j]) for j in range(3)),0)

    def test_assignment_certificate(self):
        C=((2,4,5),(3,1,4),(4,5,2));a=(2,1,2);b=(0,0,0)
        self.assertTrue(all(a[i]+b[j]<=C[i][j] for i,j in itertools.product(range(3),repeat=2)))
        optimum=min(sum(C[i][p[i]] for i in range(3)) for p in itertools.permutations(range(3)))
        self.assertEqual(optimum,sum(a)+sum(b))
        self.assertEqual(optimum,5)

    def test_triangle_matching_relaxation(self):
        x=(F(1,2),)*3
        self.assertTrue(all(x[i]+x[j]<=1 for i,j in ((0,1),(1,2),(0,2))))
        self.assertEqual(sum(x),F(3,2))
        optimum=max(sum(z) for z in itertools.product((0,1),repeat=3) if all(z[i]+z[j]<=1 for i,j in ((0,1),(1,2),(0,2))))
        self.assertEqual(optimum,1)

    def test_shortest_path_potentials(self):
        arcs=[(0,1,1),(1,2,2),(0,2,5)]
        d=(0,1,3)
        self.assertTrue(all(d[j]-d[i]<=c for i,j,c in arcs))
        self.assertEqual(d[2]-d[0],sum(c for i,j,c in arcs[:2]))

    def test_knapsack_dp_against_enumeration(self):
        for weights,values,W in (((3,2),(5,3),4),((1,2,4),(2,3,7),6),((1,3,2),(-2,4,1),5)):
            Fv=[0]*(W+1)
            for w,v in zip(weights,values):
                Fv=[Fv[c] if c<w else max(Fv[c],v+Fv[c-w]) for c in range(W+1)]
            for c in range(W+1):
                opt=max(sum(a*z for a,z in zip(values,x)) for x in itertools.product((0,1),repeat=len(weights)) if sum(w*z for w,z in zip(weights,x))<=c)
                self.assertEqual(Fv[c],opt)

if __name__=="__main__":
    unittest.main()
