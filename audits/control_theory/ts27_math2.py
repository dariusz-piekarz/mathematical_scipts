"""Numerical cross-checks for TS-27: residuals, Schur solvers, CARE, and comparison."""
import numpy as np
from scipy.linalg import schur,solve_sylvester,solve_continuous_lyapunov,solve_discrete_lyapunov,solve_continuous_are
from scipy.integrate import solve_ivp
from collections import Counter
rng=np.random.default_rng(2026122427); counts=Counter()
def check(n,v):
    if not v:raise AssertionError(n)
    counts[n]+=1
def norm(a):return np.linalg.norm(a,2)
def mineig(a):return np.linalg.eigvalsh((a+a.T)/2)[0]
def maxeig(a):return np.linalg.eigvalsh((a+a.T)/2)[-1]
# A triangular Sylvester solve independent of library algorithm.
for _ in range(150):
    n,m=rng.integers(1,6,size=2)
    A=rng.normal(size=(n,n));B=rng.normal(size=(m,m))
    A=A-(norm(A)+1)*np.eye(n);B=B+(norm(B)+1)*np.eye(m)
    F=rng.normal(size=(n,m)); T,U=schur(A,output='complex');S,V=schur(B,output='complex')
    H=U.conj().T@F@V;Z=np.zeros((n,m),complex)
    for i in range(n-1,-1,-1):
        for j in range(m):
            Z[i,j]=(H[i,j]-T[i,i+1:]@Z[i+1:,j]+Z[i,:j]@S[:j,j])/(T[i,i]-S[j,j])
    X=U@Z@V.conj().T
    check("Sylvester triangular residual",np.allclose(A@X-X@B,F))
    check("Sylvester library comparison",np.allclose(X,solve_sylvester(A,-B,F)))
# Continuous and discrete Lyapunov triangular solve and residual bounds.
for _ in range(180):
    n=int(rng.integers(1,6));J=rng.normal(size=(n,n));a=rng.uniform(.2,2)
    A=-a*np.eye(n)+.4*(J-J.T);Q=rng.normal(size=(n,n));Q=Q.T@Q
    T,U=schur(A,output='complex');H=-U.conj().T@Q@U;Z=np.zeros((n,n),complex)
    for i in range(n):
        for j in range(n):
            Z[i,j]=(H[i,j]-T[:i,i].conj()@Z[:i,j]-Z[i,:j]@T[:j,j])/(T[i,i].conj()+T[j,j])
    P=(U@Z@U.conj().T).real
    check("CT triangular solution",np.allclose(P,solve_continuous_lyapunov(A.T,-Q)))
    E=rng.normal(size=(n,n))*.04;E=(E+E.T)/2;Ph=P+E
    res=A.T@Ph+Ph@A+Q
    check("CT residual bound",norm(E)<=norm(res)/(2*a)+1e-10)
    F=rng.normal(size=(n,n));rho=rng.uniform(.1,.85);F*=rho/norm(F)
    T,U=schur(F,output='complex');H=U.conj().T@Q@U;Z=np.zeros((n,n),complex)
    for i in range(n):
        for j in range(n):
            rest=sum(T[k,i].conj()*Z[k,l]*T[l,j] for k in range(i+1) for l in range(j+1) if k!=i or l!=j)
            Z[i,j]=(H[i,j]+rest)/(1-T[i,i].conj()*T[j,j])
    P=(U@Z@U.conj().T).real
    check("DT triangular solution",np.allclose(P,solve_discrete_lyapunov(F.T,Q)))
    Ph=P+E;res=Ph-F.T@Ph@F-Q
    check("DT residual bound",norm(E)<=norm(res)/(1-rho*rho)+1e-10)
# Full row rank via perturbation; scaled controllability.
for _ in range(220):
    n=int(rng.integers(1,6));m=n+1
    M=np.c_[np.eye(n),rng.normal(size=n)]
    Delta=rng.normal(size=(n,m));Delta*=rng.uniform(.01,.45)/norm(Delta)
    Mh=M+Delta
    check("perturbation rank",np.linalg.svd(Mh,compute_uv=False)[-1]>norm(Delta))
    check("exact rank under perturbation",np.linalg.matrix_rank(Mh)==n)
    eps=10**rng.uniform(-8,-1)
    mat=np.array([[1.,-1.],[eps,-2*eps]])
    check("scaled rank",np.isclose(np.linalg.det(mat),-eps) and np.linalg.svd(mat,compute_uv=False)[-1]<=np.sqrt(5)*eps)
# Hamiltonian spectral graph and Newton--Kleinman.
for _ in range(140):
    n=int(rng.integers(1,5));A=rng.normal(size=(n,n))*.5
    B=np.eye(n);R=np.eye(n);S=np.eye(n)
    C=rng.normal(size=(n,n));Q=np.eye(n)+C.T@C
    Pref=solve_continuous_are(A,B,Q,R)
    H=np.block([[A,-S],[-Q,-A.T]]);J=np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]])
    check("Hamiltonian identity",np.allclose(H.T@J+J@H,0))
    T,U,dim=schur(H,output='real',sort='lhp')
    check("stable spectral subspace dimension",dim==n)
    U=U[:,:n];U1=U[:n];U2=U[n:]
    P=np.linalg.solve(U1.T,U2.T).T
    check("Hamiltonian graph CARE",np.allclose(P,Pref,atol=1e-8))
    check("Hamiltonian graph isotropic",np.allclose(U.T@J@U,0,atol=1e-8))
    # A-S P0 Hurwitz by construction, no exact Riccati solution used in initialization.
    P=(norm(A)+2)*np.eye(n)
    old=None
    for j in range(30):
        Ac=A-S@P
        if np.max(np.real(np.linalg.eigvals(Ac)))>=0:raise AssertionError("iteration stability")
        Pnew=solve_continuous_lyapunov(Ac.T,-(Q+P@S@P))
        delta=Pnew-P
        res=A.T@Pnew+Pnew@A-Pnew@S@Pnew+Q
        if not np.allclose(res,-delta@S@delta,atol=1e-7):raise AssertionError("Newton residual identity")
        if mineig(Pnew)<=0:raise AssertionError("positive iterate")
        if old is not None and maxeig(Pnew-P)>1e-8:raise AssertionError("monotonicity")
        old=P;P=Pnew
        if norm(delta)<1e-10:break
    check("Newton stability and monotonicity",np.max(np.real(np.linalg.eigvals(A-S@P)))<0)
    check("Newton CARE residual",norm(A.T@P+P@A-P@S@P+Q)<1e-7)
    check("Newton comparison to independent CARE",np.allclose(P,Pref,atol=1e-8))
# Arbitrary stable gain initialization identity.
for _ in range(140):
    n=int(rng.integers(1,5));A=rng.normal(size=(n,n))*.25;B=np.eye(n);Q=np.eye(n);K=(norm(A)+1)*np.eye(n)
    Ac=A-B@K;P=solve_continuous_lyapunov(Ac.T,-(Q+K.T@K))
    res=A.T@P+P@A-P@P+Q
    check("policy initialization residual",np.allclose(res,-(K-P).T@(K-P)))
    check("policy initialization stability",np.max(np.real(np.linalg.eigvals(A-P)))<0)
# Scalar comparison and integral regulator independent numerical solution.
for _ in range(250):
    k=rng.uniform(0,8);t=rng.uniform(0,8)
    check("LQR optimal cost",(1+k*k)/(2*(1+k))>=np.sqrt(2)-1-1e-12)
    step=(1-np.exp(-(1+k)*t))/(1+k)
    check("bounded scalar step",0<=step<=1/(1+k))
for k in [0,np.sqrt(2)-1,2]:
    sol=solve_ivp(lambda t,x: 1-(1+k)*x,[0,8],[0],rtol=1e-9,atol=1e-10,t_eval=np.linspace(0,8,121))
    check("step numerical",np.allclose(sol.y[0],(1-np.exp(-(1+k)*sol.t))/(1+k),atol=1e-8))
sol=solve_ivp(lambda t,x: [1-2*x[0]-x[1],x[0]],[0,8],[0,0],rtol=1e-9,atol=1e-10,t_eval=np.linspace(0,8,121))
t=sol.t
check("integral state",np.allclose(sol.y[0],t*np.exp(-t),atol=1e-8))
check("integral accumulated state",np.allclose(sol.y[1],1-(1+t)*np.exp(-t),atol=1e-8))
check("integral input",np.allclose(-sol.y[0]-sol.y[1],-1+np.exp(-t),atol=1e-8))
for k,v in counts.items():print(k,v)
print("PASS",sum(counts.values()),"individual assertions")
