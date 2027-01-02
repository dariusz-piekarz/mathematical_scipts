"""Reproducible mathematical supplements for TS-05; not a substitute for proofs."""
import collections
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov
import sympy as sp

rng=np.random.default_rng(2026122405); count=collections.Counter()
def check(name,condition):
    assert condition,name
    count[name]+=1
def near(name,x,y,tol=2e-8):
    check(name,np.linalg.norm(x-y)<=tol*max(1,np.linalg.norm(x),np.linalg.norm(y)))
z=sp.Symbol('z')
def companion(p,q):
    p=sp.Poly(p,z); q=sp.Poly(q,z); n=p.degree()
    A=sp.zeros(n); B=sp.zeros(n,1); B[n-1]=1
    for j in range(n-1): A[j,j+1]=1
    for j in range(n): A[n-1,j]=-p.nth(j)
    C=sp.Matrix(1,n,[q.nth(j) for j in range(n)])
    return A,B,C
def rank_pair(A,B,C):
    n=A.rows
    K=sp.Matrix.hstack(*[A**k*B for k in range(n)])
    O=sp.Matrix.vstack(*[C*A**k for k in range(n)])
    return K.rank(),O.rank()
# Companion exact checks, including common factors, repeated roots, constant function.
for j in range(120):
    n=1+j%5
    roots=[int(r) for r in rng.integers(-3,4,n)]
    p=sp.prod(z-r for r in roots).expand()
    if j%7==0:q=sp.Integer(0)
    elif j%3==0 and n>=2:q=(z-roots[0])*sum(int(c)*z**k for k,c in enumerate(rng.integers(-2,3,n-1)))
    else:q=sum(int(c)*z**k for k,c in enumerate(rng.integers(-2,3,n)))
    q=sp.expand(q)
    A,B,C=companion(p,q)
    check('companion characteristic polynomial',A.charpoly(z).as_expr()==p)
    check('companion eigenvector relation',((z*sp.eye(n)-A)*sp.Matrix([z**k for k in range(n)])).applyfunc(sp.expand)==sp.Matrix([0]*(n-1)+[p]))
    rc,ro=rank_pair(A,B,C)
    check('companion controllable',rc==n)
    g=sp.gcd(sp.Poly(p,z),sp.Poly(q,z)).degree()
    check('companion observability rank and cancellation',ro==n-g)
    for point in (5,6,-5):
        check('exact resolvent', (C*(point*sp.eye(n)-A).inv()*B)[0]==q.subs(z,point)/p.subs(z,point))
# finite rational matrix realization and minimal dimension from Hankel.
for j in range(50):
    m=1+j%3;p=1+(j//3)%2
    inputs=[]; outputs=[]; blocks=[]; g=sp.zeros(p,m)
    for i in range(p):
        for k in range(m):
            if rng.random()<.35:continue
            den=(z-int(rng.integers(-3,1)))**int(rng.integers(1,3))
            num=sp.Integer(int(rng.integers(1,4)))
            a,b,c=companion(den,num)
            blocks.append(a);inputs.append((k,b));outputs.append((i,c))
            g[i,k]=num/den
    if not blocks:
        check('zero state direct term',g==sp.zeros(p,m))
        continue
    A=sp.diag(*blocks); N=A.rows; B=sp.zeros(N,m); C=sp.zeros(p,N); offset=0
    for a,(k,b),(i,c) in zip(blocks,inputs,outputs):
        d=a.rows; B[offset:offset+d,k]=b; C[i,offset:offset+d]=c;offset+=d
    for point in (2,3):
        check('matrix direct sum realization',C*(point*sp.eye(N)-A).inv()*B==g.subs(z,point))
    reach,obs=rank_pair(A,B,C)
    O=sp.Matrix.vstack(*[C*A**k for k in range(N)])
    K=sp.Matrix.hstack(*[A**k*B for k in range(N)])
    H=O*K;d=H.rank()
    check('matrix minimal dimension bounds',0<d<=min(reach,obs))
    # independent finite rank-realization from TS-04
    P,Q=H.rank_decomposition()
    L=(P.T*P).inv()*P.T; R=Q.T*(Q*Q.T).inv()
    Ar=L*O*A*K*R; Br=Q[:,:m]; Cr=P[:p,:]
    check('minimal matrix rank',rank_pair(Ar,Br,Cr)==(d,d))
    for point in (2,3):
        check('minimal transfer preserved',Cr*(point*sp.eye(d)-Ar).inv()*Br==g.subs(z,point))
    # Every eigenvalue of minimal realization appears in reduced denominator of some entry.
    for eig in Ar.eigenvals():
        check('minimal matrix pole',any(sp.denom(sp.cancel(g[i,k])).subs(z,eig)==0 for i in range(p) for k in range(m)))

# numerical: independently compute exact piecewise constant propagation and transforms.
def cmat(*shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
nodes,weights=np.polynomial.legendre.leggauss(28)
for j in range(110):
    n=1+j%4;m=1+j%3;p=1+(j//3)%3
    U=np.linalg.qr(cmat(n,n))[0]
    lam=-rng.uniform(.5,2,n)+1j*rng.uniform(-1,1,n)
    A=U@np.diag(lam)@U.conj().T
    B=cmat(n,m); C=cmat(p,n); D=cmat(p,m); x0=cmat(n); u=cmat(m)
    T=float(rng.uniform(.25,1.5)); E=expm(T*A)
    exact=E@x0+np.linalg.solve(A,(E-np.eye(n)))@B@u
    quad=E@x0+sum(T*w/2*expm(T*(1-v)/2*A)@B@u for v,w in zip(nodes,weights))
    near('variation of constants',quad,exact)
    G=lambda s:D+C@np.linalg.solve(s*np.eye(n)-A,B)
    s=complex(rng.uniform(2,5),rng.uniform(-1,1))
    # integrate x(t), y(t) on [0,T] and tail analytic after u ceases
    def state(t): return expm(t*A)@x0+np.linalg.solve(A,expm(t*A)-np.eye(n))@B@u
    Ut=(1-np.exp(-s*T))/s*u
    Ynum=sum(T*w/2*np.exp(-s*T*(1+v)/2)*(C@state(T*(1+v)/2)+D@u) for v,w in zip(nodes,weights))
    Ynum+=np.exp(-s*T)*C@np.linalg.solve(s*np.eye(n)-A,exact)
    near('Laplace initial state plus transfer',Ynum,G(s)@Ut+C@np.linalg.solve(s*np.eye(n)-A,x0))
    near('Laplace zero-state transfer',Ynum-C@np.linalg.solve(s*np.eye(n)-A,x0),G(s)@Ut)
    # Discrete model (stable matrix and finite input)
    Ad=expm(A*T)
    inp=[cmat(m) for _ in range(5)]
    x=x0.copy(); ys=[]
    for k in range(90):
        uk=inp[k] if k<len(inp) else np.zeros(m)
        ys.append(C@x+D@uk)
        if k<6:
            pred=np.linalg.matrix_power(Ad,k)@x0+sum((np.linalg.matrix_power(Ad,k-1-l)@B@inp[l] for l in range(k)),start=np.zeros(n,dtype=complex))
            near('discrete variation',x,pred)
        x=Ad@x+B@uk
    zz=2.2+.8j
    UZ=sum(u*zz**(-k) for k,u in enumerate(inp)); YZ=sum(y*zz**(-k) for k,y in enumerate(ys))
    GZ=D+C@np.linalg.solve(zz*np.eye(n)-Ad,B)
    near('Z transform initial plus transfer',YZ,GZ@UZ+zz*C@np.linalg.solve(zz*np.eye(n)-Ad,x0))
    near('Laurent resolvent',GZ,D+sum(C@np.linalg.matrix_power(Ad,k)@B*zz**(-k-1) for k in range(60)))
    # Lyapunov-based estimate in source
    P=solve_continuous_lyapunov(A.conj().T,-np.eye(n)); eigen=np.linalg.eigvalsh(P)
    M=np.sqrt(eigen[-1]/eigen[0]); alpha=1/(2*eigen[-1])
    check('exponential decay bound',np.linalg.norm(E,2)<=M*np.exp(-alpha*T)+1e-10)
    bound=M*np.linalg.norm(C,2)*np.exp(-alpha*T)*np.linalg.norm(x0)+(np.linalg.norm(D,2)+M*np.linalg.norm(C,2)*np.linalg.norm(B,2)/alpha)*np.linalg.norm(u)
    check('continuous bounded response',np.linalg.norm(C@exact+D@u)<=bound+1e-10)
    # direct impulse outputs against H
    x=np.zeros(n,dtype=complex)
    for k in range(4):
        uk=u if k==0 else np.zeros(m)
        expected=D@u if k==0 else C@np.linalg.matrix_power(Ad,k-1)@B@u
        near('discrete impulse',C@x+D@uk,expected)
        x=Ad@x+B@uk

# Exact discrete step example: both recurrence and convolution.
x=sp.Rational(0)
for k in range(25):
    y=2*x+1
    hsum=1+sum(2*sp.Rational(1,2)**(l-1) for l in range(1,k+1))
    check('discrete step exact',y==5-4*sp.Rational(1,2)**k==hsum)
    x=x/2+1
check('discrete step DC gain',1+2/(1-sp.Rational(1,2))==5)
for name,n in sorted(count.items()):print(f'{name}: {n}')
print('PASS',sum(count.values()),'individual assertions')
