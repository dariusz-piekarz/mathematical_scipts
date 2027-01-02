"""Exact low-dimensional SDP representation and optimal certificates."""
from fractions import Fraction as F
import itertools, unittest

def matmul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def traceprod(A,B):return sum(A[i][j]*B[j][i] for i in range(len(A)) for j in range(len(A)))

class SemidefiniteProgramming(unittest.TestCase):
    def test_triangle_relaxation(self):
        for x in itertools.product((-1,1),repeat=3):
            value=sum(F(1-x[i]*x[j],2) for i in range(3) for j in range(i+1,3))
            self.assertLessEqual(value,2)
        X=[[F(1) if i==j else -F(1,2) for j in range(3)] for i in range(3)]
        S=[[F(1,2) for j in range(3)] for i in range(3)]
        C=[[F(0) if i==j else F(1,2) for j in range(3)] for i in range(3)]
        y=[-F(1,2)]*3
        self.assertEqual([[C[i][j]-(y[i] if i==j else 0) for j in range(3)] for i in range(3)],S)
        self.assertEqual(matmul(S,X),[[0]*3 for _ in range(3)])
        self.assertEqual(traceprod(C,X),sum(y))
        self.assertEqual(F(3,2)-traceprod(C,X)/2,F(9,4))
        for x in itertools.product(range(-3,4),repeat=3):
            self.assertGreaterEqual(sum(x[i]*X[i][j]*x[j] for i in range(3) for j in range(3)),0)
            self.assertGreaterEqual(sum(x[i]*S[i][j]*x[j] for i in range(3) for j in range(3)),0)

    def test_lifting(self):
        Q=[[F(2),F(-1)],[F(-1),F(4)]];c=[F(3),F(-2)];g=F(5)
        C=[[g,c[0]/2,c[1]/2],[c[0]/2,*Q[0]],[c[1]/2,*Q[1]]]
        for x in itertools.product(range(-3,4),repeat=2):
            v=(1,*x);Y=[[i*j for j in v] for i in v]
            val=sum(x[i]*Q[i][j]*x[j] for i in range(2) for j in range(2))+sum(a*b for a,b in zip(c,x))+g
            self.assertEqual(traceprod(C,Y),val)
            self.assertEqual(Y[0][0],1)

    def test_schur_scalar(self):
        for a,b,t in itertools.product(range(1,6),range(-5,6),range(-3,7)):
            psd=t>=0 and a*t>=b*b
            self.assertEqual(psd,t>=F(b*b,a))

    def test_eigenvalue_dual(self):
        F0=[[0,-2],[-2,0]]
        Z=[[F(1,2),F(1,2)],[F(1,2),F(1,2)]]
        self.assertEqual(Z[0][0]+Z[1][1],1)
        self.assertEqual(-traceprod(F0,Z),2)
        X=[[2,-2],[-2,2]]
        self.assertEqual(matmul(Z,X),[[0,0],[0,0]])
    def test_operator_norm_scalar(self):
        for a,t in itertools.product(range(-6,7),repeat=2):
            self.assertEqual(t>=abs(a),t>=0 and t*t>=a*a)

    def test_complementarity_rank_one(self):
        for x,y in itertools.product(range(-3,4),repeat=2):
            u=(x,y);v=(-y,x)
            X=[[a*b for b in u] for a in u];S=[[a*b for b in v] for a in v]
            self.assertEqual(traceprod(X,S),0)
            self.assertEqual(matmul(X,S),[[0,0],[0,0]])

if __name__=='__main__':
    unittest.main()
