"""Reproducible generic checks of the mathematical pole-placement and separation theorems."""
import sympy as sp
import numpy as np
from scipy.linalg import expm
from collections import Counter
rng=np.random.default_rng(2026122409);count=Counter();z=sp.Symbol('z')
def check(name,condition):
    assert condition,name
    count[name]+=1
def near(name,x,y,tol=3e-7):
    check(name,np.linalg.norm(x-y)<=tol*max(1,np.linalg.norm(x),np.linalg.norm(y)))
def gram(A,B):
    return sp.Matrix.hstack(*[A**k*B for k in range(A.rows)])
def poly_mat(q,A):
    p=sp.Poly(q,z)
    return sum((p.nth(j)*A**j for j in range(p.degree()+1)),start=sp.zeros(A.rows))
def ackermann(A,b,q):
    K=gram(A,b);n=A.rows
    ell=K.inv()[n-1,:];return ell*poly_mat(q,A)
def randmat(n,m):
    return sp.Matrix(rng.integers(-2,3,(n,m)).tolist())
def desired(n):
    return sp.prod(z-int(r) for r in rng.integers(-4,3,n)).expand()
# Exact SISO designs, repeated roots and initial eigenvalues allowed.
for j in range(120):
    n=1+j%5
    # cyclic matrix with simple upper/lower shift structure, random coefficients
    A=sp.zeros(n);b=sp.zeros(n,1);b[n-1]=1
    for i in range(n-1):A[i,i+1]=1
    for i in range(n):A[n-1,i]=int(rng.integers(-2,3))
    # invertible shear changes basis without affecting controllability.
    S=sp.eye(n)
    if n>1:S[0,n-1]=int(rng.integers(-2,3))
    A=S*A*S.inv();b=S*b
    q=desired(n);k=ackermann(A,b,q);Acl=A-b*k
    check('SISO reachability',gram(A,b).rank()==n)
    check('Ackermann requested polynomial',Acl.charpoly(z).as_expr()==q)
    check('feedback invariant reach rank',gram(Acl,b).rank()==n)
    # Independent solution of determinant-coefficient linear system.
    g=(z*sp.eye(n)-A).adjugate()*b
    pol=sp.Poly(q-A.charpoly(z).as_expr(),z)
    M=sp.Matrix(n,n,lambda i,j:sp.Poly(g[j],z).nth(i))
    rhs=sp.Matrix([pol.nth(i) for i in range(n)])
    check('determinant coefficient map full rank',M.rank()==n)
    check('independent coefficient design',M.inv()*rhs==k.T)
    check('dual observer exact polynomial',(A.T-k.T*b.T).charpoly(z).as_expr()==q)
# Arbitrary reachable multiple-input cases, including non-cyclic A and b.
i=0
while i<100:
    n=2+i%4;m=2+i%2
    A=randmat(n,n);B=randmat(n,m)
    if gram(A,B).rank()!=n or B[:,0].is_zero_matrix:continue
    b=B[:,0];vs=[b];ws=[]
    for j in range(n-1):
        cand=[sp.zeros(m,1)]+[sp.eye(m)[:,l] for l in range(m)]
        v=None
        for w in cand:
            v=A*vs[-1]-B*w
            if sp.Matrix.hstack(*vs,v).rank()==j+2:break
        else:raise AssertionError('basis construction failed')
        vs.append(v);ws.append(w)
    V=sp.Matrix.hstack(*vs)
    K0=sp.Matrix.hstack(*ws,sp.zeros(m,1))*V.inv()
    H=A-B*K0; q=desired(n)
    check('MIMO reduction cyclic',gram(H,b).rank()==n)
    for k in range(n):check('basis recurrence',(H**k)*b==vs[k])
    f=ackermann(H,b,q);v=sp.eye(m)[:,0];K=K0+v*f
    check('MIMO requested polynomial',(A-B*K).charpoly(z).as_expr()==q)
    check('MIMO reach invariant',gram(A-B*K,B).rank()==n)
    i+=1
# Exact invariant inaccessible eigenvalues and separation determinant.
for j in range(100):
    n=3;A=sp.Matrix([[1,2,-1],[0,2,1],[0,0,3]])
    B=sp.Matrix([1,0,0]);K=randmat(1,n)
    poli=(A-B*K).charpoly(z).as_expr()
    check('fixed inaccessible poles',poli.subs(z,2)==0 and poli.subs(z,3)==0)
    C=randmat(1,n);L=randmat(n,1)
    A1=A-B*K;A2=A-L*C
    M=A1.row_join(B*K).col_join(sp.zeros(n).row_join(A2))
    q1=A1.charpoly(z).as_expr();q2=A2.charpoly(z).as_expr()
    check('exact separation determinant',sp.expand(M.charpoly(z).as_expr()-q1*q2)==0)
    x=randmat(n,1);xh=randmat(n,1);r=randmat(1,1);D=randmat(1,1)
    u=r-K*xh;y=C*x+D*u
    dx=A*x+B*u;dxh=A*xh+B*u+L*(y-C*xh-D*u)
    check('innovation error identity',dx-dxh==(A-L*C)*(x-xh))
    check('separation block state',(dx.col_join(dx-dxh))==M*(x.col_join(x-xh))+((B*r).col_join(sp.zeros(n,1))))
# Exact deadbeat and given double pole.
A=sp.Matrix([[1,1],[0,1]]);C=sp.Matrix([[1,0]]);L=sp.Matrix([2,1])
check('deadbeat nilpotent',(A-L*C)**2==sp.zeros(2))
for j in range(50):
    e=randmat(2,1);check('deadbeat all initial errors',(A-L*C)**2*e==sp.zeros(2,1))
# Numerical tracking/observer convergence in a fixed generic two-state model.
A=np.array([[0.,1.],[0.,0.]]);B=np.array([[0.],[1.]])
C=np.array([[1.,0.]]);K=np.array([[4.,4.]]);L=np.array([[6.],[9.]])
M=np.block([[A-B@K,B@K],[np.zeros((2,2)),A-L@C]])
for j in range(80):
    ref=float(rng.uniform(-2,2));xbar=np.array([ref,0.]);x0=rng.normal(size=2);xh0=rng.normal(size=2)
    q=np.r_[x0-xbar,x0-xh0]
    qT=expm(20*M)@q
    near('tracking state',xbar+qT[:2],xbar)
    near('tracking observer',xbar+qT[:2]-qT[2:],xbar)
    near('tracking output',C@(xbar+qT[:2]),np.array([ref]))
# Exact pedagogical reduction example.
B=sp.eye(2);A=sp.zeros(2);K0=sp.Matrix([[0,0],[-1,0]])
b=sp.Matrix([1,0]);H=A-B*K0; q=z*z+3*z+2;k=ackermann(H,b,q)
check('MIMO example basis',gram(H,b)==sp.eye(2))
check('MIMO example Ackermann',k==sp.Matrix([[3,2]]))
check('MIMO example final polynomial',(A-B*(K0+b*k)).charpoly(z).as_expr()==q)
for name,n in sorted(count.items()):print(f'{name}: {n}')
print('PASS',sum(count.values()),'individual assertions')
