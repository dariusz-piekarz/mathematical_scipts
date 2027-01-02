"""Exact unimodular Schur complements and graph elimination."""
from random import Random
from itertools import permutations
from sympy import Matrix, eye, zeros, diag, ZZ
from sympy.matrices.normalforms import smith_normal_form

def invariants(M):
    D=smith_normal_form(M,domain=ZZ)
    d=[abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]]
    return M.rows-len(d),tuple(a for a in d if a>1)

def sequential(Q,order,r):
    remaining=list(range(Q.rows));A=Q.copy()
    for x in order:
        i=remaining.index(x);d=A[i,i]
        if d==0:return None
        keep=[j for j in range(len(remaining)) if j!=i]
        l=A.extract(keep,[i]);A=A.extract(keep,keep)-l*l.T/d
        remaining.remove(x)
    assert remaining==list(range(r,Q.rows))
    return A

def test():
    rng=Random(1601);orders=0;linking=0
    for _ in range(500):
        r=rng.randrange(1,5);s=rng.randrange(1,5)
        U=eye(r)
        if r>1:
            for j in range(4):
                a,b=rng.sample(range(r),2)
                U[:,a]=U[:,a]+rng.choice([-1,1])*U[:,b]
        A=U.T*diag(*[rng.choice([-1,1]) for _ in range(r)])*U
        B=Matrix(s,s,lambda i,j:rng.randrange(-3,4));B=B+B.T
        C=Matrix(r,s,lambda i,j:rng.randrange(-3,4))
        Q=A.row_join(C).col_join(C.T.row_join(B))
        S=B-C.T*A.inv()*C
        P=eye(r).row_join(-A.inv()*C).col_join(zeros(s,r).row_join(eye(s)))
        assert P.det()==1 and P.T*Q*P==diag(A,S)
        assert Q.det()==A.det()*S.det()
        assert invariants(Q)==invariants(S)
        if Q.det():
            x=Matrix([rng.randrange(-2,3) for _ in range(r+s)])
            y=Matrix([rng.randrange(-2,3) for _ in range(r+s)])
            newx,newy=P.T*x,P.T*y
            assert (x.T*Q.inv()*y)==(newx.T*diag(A,S).inv()*newy)
            linking+=1
        for perm in permutations(range(r)):
            out=sequential(Q,perm,r)
            if out is not None:
                assert out==S
                orders+=1
    assert sequential(Matrix([[-2,1],[1,-2]]),[0],1)==Matrix([[-3]])/2
    print(f"PASS 500 exact block congruences, {orders} admissible elimination orders, {linking} linking-form equalities")
if __name__=='__main__':test()
