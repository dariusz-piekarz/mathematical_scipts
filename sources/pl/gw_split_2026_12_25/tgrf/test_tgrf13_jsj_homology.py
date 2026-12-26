"""Finite models for graph-of-spaces Mayer-Vietoris diagonalization and torsion."""
from random import Random
from sympy import Matrix, zeros, eye, ZZ
from sympy.matrices.normalforms import smith_normal_form

def snf_invariants(M):
    D=smith_normal_form(M,domain=ZZ)
    diag=[abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]]
    return M.rows-len(diag),tuple(a for a in diag if a>1)

def theta_matrix(A):
    f=Matrix([1,0,0]);s=[Matrix([0,1,0]),Matrix([0,0,1]),Matrix([0,-1,-1])]
    cols=[]
    for j in range(3):
        J=Matrix.hstack(f,s[j])
        cols.append((-J).col_join(J*A))
    return Matrix.hstack(*cols)

def test():
    assert snf_invariants(theta_matrix(Matrix([[1,0],[0,-1]])))==(3,())
    assert snf_invariants(theta_matrix(Matrix([[0,1],[1,0]])))==(0,(3,3))
    rng=Random(1301)
    for _ in range(1000):
        m,n=rng.randrange(1,7),rng.randrange(1,7)
        Jm=Matrix(m,n,lambda i,j:rng.randrange(-3,4))
        Jp=Matrix(m,n,lambda i,j:rng.randrange(-3,4))
        # standard MV map (a,b) -> (Jm a+Jp b,-a-b);
        # domain change (c,d)->(c-d,d), codomain (y,z)->(y+Jm z,z).
        B=Jm.row_join(Jp).col_join((-eye(n)).row_join(-eye(n)))
        P=eye(n).row_join(-eye(n)).col_join(zeros(n,n).row_join(eye(n)))
        Q=eye(m).row_join(Jm).col_join(zeros(n,m).row_join(eye(n)))
        D=Jp-Jm
        target=zeros(m,n).row_join(D).col_join((-eye(n)).row_join(zeros(n,n)))
        assert Q*B*P==target
        assert snf_invariants(B)==snf_invariants(D)
        assert 2*n-B.rank()==n-D.rank()
    print("PASS 2 theta-graph torsion models, 1000 exact Mayer–Vietoris block and Smith-form checks")
if __name__=='__main__':test()
