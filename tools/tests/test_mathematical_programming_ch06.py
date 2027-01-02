"""Exact simplex updates, ratio tests, and dual certificates."""
from fractions import Fraction as F
import itertools, unittest

def solve(A,b):
    M=[[F(v) for v in row]+[F(rhs)] for row,rhs in zip(A,b)]
    n=len(M)
    for j in range(n):
        k=next(k for k in range(j,n) if M[k][j])
        M[j],M[k]=M[k],M[j]
        p=M[j][j];M[j]=[v/p for v in M[j]]
        for k in range(n):
            if k!=j:
                p=M[k][j];M[k]=[a-p*b for a,b in zip(M[k],M[j])]
    return [row[-1] for row in M]

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def matvec(A,x):return [dot(row,x) for row in A]

def simplex_step(A,b,c,B):
    n=len(c);N=[i for i in range(n) if i not in B]
    AB=[[row[j] for j in B] for row in A]
    xb=solve(AB,b);y=solve(list(zip(*AB)),[c[j] for j in B])
    rc=[c[j]-dot([row[j] for row in A],y) for j in N]
    x=[F(0)]*n
    for j,v in zip(B,xb):x[j]=v
    if all(v>=0 for v in rc):return 'optimal',x,y
    j=N[min(range(len(N)),key=lambda i:rc[i])]
    p=solve(AB,[row[j] for row in A])
    d=[F(0)]*n;d[j]=1
    for i,v in zip(B,p):d[i]=-v
    if all(v<=0 for v in p):return 'unbounded',x,d
    _,i=min((xb[k]/p[k],k) for k in range(len(B)) if p[k]>0)
    t=xb[i]/p[i]
    newB=list(B);newB[i]=j
    return 'pivot',newB,[a+t*b for a,b in zip(x,d)]

class Simplex(unittest.TestCase):
    def test_tableau_example(self):
        A=[[1,1,1,0,0],[1,0,0,1,0],[0,1,0,0,1]]
        b=[4,2,3];c=[-3,-2,0,0,0]
        B=[2,3,4]
        kind,B,x=simplex_step(A,b,c,B)
        self.assertEqual(kind,'pivot');self.assertEqual(x,[2,0,2,0,3])
        self.assertEqual(dot(c,x),-6)
        kind,B,x=simplex_step(A,b,c,B)
        self.assertEqual(kind,'pivot');self.assertEqual(x,[2,2,0,0,1])
        self.assertEqual(dot(c,x),-10)
        kind,x,y=simplex_step(A,b,c,B)
        self.assertEqual(kind,'optimal');self.assertEqual(y,[-2,-1,0])
        self.assertEqual(dot(c,x),dot(b,y))
        self.assertEqual(matvec(A,x),b)

    def test_degenerate_optimum(self):
        A=[[1,1]];b=[0];c=[0,-1]
        kind,B,x=simplex_step(A,b,c,[0])
        self.assertEqual((kind,B,x),('pivot',[1],[0,0]))
        kind,x,y=simplex_step(A,b,c,B)
        self.assertEqual((kind,x,y),('optimal',[0,0],[-1]))

    def test_unbounded(self):
        kind,x,d=simplex_step([[1,-1]],[1],[0,-1],[0])
        self.assertEqual((kind,x,d),('unbounded',[1,0],[1,1]))
        self.assertEqual(matvec([[1,-1]],d),[0])
        self.assertLess(dot([0,-1],d),0)

    def test_ratio_feasibility_and_descent(self):
        for a,b,p,q in itertools.product(range(1,6),repeat=4):
            A=[[1,0,p],[0,1,q]];rhs=[a,b];c=[0,0,-1]
            kind,B,x=simplex_step(A,rhs,c,[0,1])
            self.assertEqual(kind,'pivot')
            self.assertTrue(all(v>=0 for v in x))
            self.assertEqual(matvec(A,x),rhs)
            self.assertEqual(x[2],min(F(a,p),F(b,q)))
            self.assertLess(dot(c,x),0)
            AB=[[row[i] for i in B] for row in A]
            self.assertEqual(solve(AB,rhs),[x[i] for i in B])

if __name__=='__main__':
    unittest.main()
