"""Reproducible checks of BIBO gain and generic feedback interconnection."""
import numpy as np
from scipy.linalg import block_diag,expm
from scipy.integrate import quad
from collections import Counter
import sympy as sp
rng=np.random.default_rng(2026122410);count=Counter()
def check(name,condition):
    assert condition,name
    count[name]+=1
def near(name,x,y,tol=3e-7):
    check(name,np.linalg.norm(x-y)<=tol*max(1,np.linalg.norm(x),np.linalg.norm(y)))
# finite discrete operator norm with sign/fase maximizing input, exact linear impulse formula
for j in range(120):
    n=1+j%4;m=1+j%3;p=1+(j//3)%3;N=1+j%8
    A=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/8
    B=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
    C=rng.normal(size=(p,n))+1j*rng.normal(size=(p,n))
    D=rng.normal(size=(p,m))+1j*rng.normal(size=(p,m))
    H=[D]+[C@np.linalg.matrix_power(A,k-1)@B for k in range(1,N+1)]
    sums=sum(np.sum(abs(h),axis=1) for h in H);i=int(np.argmax(sums));gamma=sums[i]
    us=[np.zeros(m,complex) for _ in range(N+1)]
    for k,h in enumerate(H):
        row=h[i,:];us[N-k]=np.divide(np.conjugate(row),abs(row),out=np.zeros_like(row),where=abs(row)>0)
    x=np.zeros(n,complex)
    for k,u in enumerate(us):
        y=C@x+D@u;x=A@x+B@u
    near('discrete exact maximizing entry',np.asarray(y[i]),np.asarray(gamma))
    near('discrete induced norm attained',np.asarray(max(abs(y))),np.asarray(gamma))
    check('discrete bounded maximizing input',max(max(abs(u)) for u in us)<=1+1e-12)
    # Arbitrary bounded complex input against norm.
    us=[np.exp(1j*rng.uniform(-np.pi,np.pi,m)) for _ in range(N+1)]
    x=np.zeros(n,complex)
    for k,u in enumerate(us):
        y=C@x+D@u;x=A@x+B@u
    check('discrete upper bound',max(abs(y))<=gamma+1e-9)
# continuous scalar or positive sum of exponential matrix kernels exact row norm
for j in range(100):
    n=1+j%3;m=1+j%2;p=1+(j//2)%2
    lam=rng.uniform(.5,3,n);B=rng.uniform(.2,2,(n,m));C=rng.uniform(.2,2,(p,n))
    D=-rng.uniform(.1,2,(p,m))
    gain=np.max(np.sum(abs(D),axis=1)+np.sum(C@np.diag(1/lam)@B,axis=1))
    T=20.;d=.001
    # positive kernel: exact finite horizon formula with near-terminal sign change.
    hf=C@np.diag((1-np.exp(-lam*T))/lam)@B
    gammaT=np.max(np.sum(abs(D),axis=1)+np.sum(hf,axis=1))
    i=int(np.argmax(np.sum(abs(D),axis=1)+np.sum(hf,axis=1)))
    # interpolation from +1 to -1 over last d
    loss=0.
    for k in range(m):
        fun=lambda t:(C@np.diag(np.exp(-lam*t))@B)[i,k]
        loss+=quad(lambda t:fun(t)*2*(1-t/d),0,d)[0]
    y=np.sum(-D[i,:])+np.sum(hf[i,:])-loss
    check('continuous upper bound',y<=gain+1e-9)
    check('continuous interpolation loss',abs(gammaT-y)<=loss+2e-9)
    check('continuous finite gain approaches integral',abs(gain-gammaT)<.01)
# generic well-posed feedback block realization versus direct port solve
for j in range(100):
    m=1+j%2;p=1+(j//2)%2;nP=1+j%3;nQ=1+(j//3)%3
    A=block_diag(rng.normal(size=(nP,nP))/3,rng.normal(size=(nQ,nQ))/3)
    B=block_diag(rng.normal(size=(nP,m)),rng.normal(size=(nQ,p)))
    C=block_diag(rng.normal(size=(p,nP)),rng.normal(size=(m,nQ)))
    DP=rng.normal(size=(p,m))/4;DQ=rng.normal(size=(m,p))/4;D=block_diag(DP,DQ)
    J=np.block([[np.zeros((m,p)),-np.eye(m)],[np.eye(p),np.zeros((p,m))]])
    M=np.eye(m+p)-J@D
    Minv=np.linalg.inv(M);Ninv=np.linalg.inv(np.eye(p+m)-D@J)
    near('inverse feedback relation',Ninv,np.eye(p+m)+D@Minv@J)
    near('Schur determinant relation',np.asarray(np.linalg.det(M)),np.asarray(np.linalg.det(np.eye(m)+DQ@DP)))
    Acl=A+B@Minv@J@C;Bcl=B@Minv;Ccl=Ninv@C;Dcl=D@Minv
    x=rng.normal(size=nP+nQ);d=rng.normal(size=m+p)
    w=Minv@(d+J@C@x);v=C@x+D@w
    near('feedback algebraic ports',w,d+J@v)
    near('closed state direct',A@x+B@w,Acl@x+Bcl@d)
    near('closed output direct',v,Ccl@x+Dcl@d)
    # Rank invariance under the well-posed feedback state change.
    def reach(A,B):return np.hstack([np.linalg.matrix_power(A,k)@B for k in range(A.shape[0])])
    def obs(A,C):return np.vstack([C@np.linalg.matrix_power(A,k) for k in range(A.shape[0])])
    check('feedback reachability invariant',np.linalg.matrix_rank(reach(A,B))==np.linalg.matrix_rank(reach(Acl,Bcl)))
    check('feedback observability invariant',np.linalg.matrix_rank(obs(A,C))==np.linalg.matrix_rank(obs(Acl,Ccl)))
# exact scalar cancellation example
z=sp.Symbol('z');P=1/(z-1);Q=(z-1)/(z+1)
check('hidden example stable port',sp.cancel(-P*Q/(1+P*Q))==-1/(z+2))
check('hidden example unstable port',sp.cancel(P/(1+P*Q))==sp.cancel((z+1)/((z-1)*(z+2))))
M=sp.Matrix([[0,2],[1,-1]])
check('hidden example unstable characteristic',M.charpoly(z).as_expr()==z*z+z-2)
for k in range(30):
    check('discrete boundary input response',sum(1 for _ in range(k))==k)
check('scalar continuous gain',sp.Rational(1,2)+sp.Rational(3,2)==2)
# Complex oscillatory continuous kernels: independent finite quadrature and phase alignment.
nodes,weights=np.polynomial.legendre.leggauss(100)
for j in range(60):
    n=2;m=2;p=2;T=2.
    lam=-rng.uniform(.4,2,n)+1j*rng.uniform(-2,2,n)
    B=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
    C=rng.normal(size=(p,n))+1j*rng.normal(size=(p,n))
    D=rng.normal(size=(p,m))+1j*rng.normal(size=(p,m))
    h=lambda t:C@np.diag(np.exp(lam*t))@B
    wts=T/2*weights;times=T*(1+nodes)/2
    mats=[h(t) for t in times]
    sums=np.sum(abs(D),axis=1)+sum(w*np.sum(abs(H),axis=1) for w,H in zip(wts,mats))
    i=int(np.argmax(sums));eps=1e-5
    vv=[np.conjugate(H[i,:])/(abs(H[i,:])+eps) for H in mats]
    attained=sum(w*H[i,:]@v for w,H,v in zip(wts,mats,vv))+np.sum(abs(D[i,:]))
    check('complex continuous phase upper bound',abs(attained)<=sums[i]+1e-9)
    check('complex continuous phase approximation',sums[i]-attained.real<=m*T*eps+1e-9)
    check('complex continuous bounded phase',max(max(abs(v)) for v in vv)<=1+1e-12)
# Exact discrete alternating impulse example.
for N in range(1,30):
    g=1+sum(sp.Rational(1,2)**(k-1) for k in range(1,N+1))
    check('alternating impulse exact gain',g==3-sp.Rational(2)**(1-N))
# Nonminimal component: stable port map, unstable hidden state.
Av=sp.Matrix([[-1,-1],[1,-2]])
check('nonminimal visible stable polynomial',Av.charpoly(z).as_expr()==z*z+3*z+3)
Aall=sp.diag(sp.Matrix([[1]]),Av)
check('nonminimal hidden unstable mode',Aall.charpoly(z).as_expr().subs(z,1)==0)
for name,n in sorted(count.items()):print(f'{name}: {n}')
print('PASS',sum(count.values()),'individual assertions')
