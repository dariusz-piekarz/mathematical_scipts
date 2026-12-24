"""Reproducible checks of finite and infinite LQR identities (generic math)."""
import collections
import numpy as np
from scipy.linalg import solve_discrete_are, solve_continuous_are, expm
from scipy.integrate import solve_ivp
rng=np.random.default_rng(2026122406); count=collections.Counter()
def check(name,condition):
    assert condition,name
    count[name]+=1
def near(name,x,y,tol=2e-7):
    check(name,np.linalg.norm(x-y)<=tol*max(1,np.linalg.norm(x),np.linalg.norm(y)))
def adj(x): return x.conj().T
def cmat(*shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
def pd(n):
    X=cmat(n,n)
    return adj(X)@X+np.eye(n)
# compare backward recursion to direct minimization of stacked finite quadratic
for j in range(110):
    n=1+j%4;m=1+j%3;N=1+j%6
    A=cmat(n,n)/4;B=cmat(n,m)/2;Q=pd(n);R=pd(m)
    if j%2:F=pd(n)
    else:F=np.zeros((n,n))
    x0=cmat(n)
    P=F.copy();Ks=[]
    for k in range(N):
        M=R+adj(B)@P@B
        K=np.linalg.solve(M,adj(B)@P@A)
        P=Q+adj(A)@P@A-adj(A)@P@B@K
        check('finite discrete positive',np.linalg.eigvalsh(P).min()>-1e-8)
        Ks.append(K)
    H=np.zeros((N*m,N*m),complex); c=np.zeros(N*m,complex); direct=0
    for k in range(N+1):
        Ax=np.linalg.matrix_power(A,k)@x0
        L=np.zeros((n,N*m),complex)
        for l in range(k):
            L[:,l*m:(l+1)*m]=np.linalg.matrix_power(A,k-1-l)@B
        W=Q if k<N else F
        H+=adj(L)@W@L;c+=adj(L)@W@Ax;direct+=adj(Ax)@W@Ax
        if k<N:H[k*m:(k+1)*m,k*m:(k+1)*m]+=R
    opt=-np.linalg.solve(H,c)
    cost=direct-adj(c)@np.linalg.solve(H,c)
    near('finite discrete direct value',np.asarray(cost),np.asarray(adj(x0)@P@x0))
    x=x0; us=[]
    for K in Ks[::-1]:
        u=-K@x;us.extend(u);x=A@x+B@u
    near('finite discrete whole optimizer',np.array(us),opt)
# stable infinite horizon, independently solved algebraic equations and terminal DRE.
for j in range(100):
    n=1+j%3;m=1+j%2
    U=np.linalg.qr(cmat(n,n))[0]
    lam=-rng.uniform(.5,2,n)+1j*rng.uniform(-1,1,n)
    A=U@np.diag(lam)@adj(U);Ad=expm(A)
    B=cmat(n,m)/2;Q=pd(n);R=pd(m);x=cmat(n);u=cmat(m)
    Pd=solve_discrete_are(Ad,B,Q,R); M=R+adj(B)@Pd@B
    K=np.linalg.solve(M,adj(B)@Pd@Ad);Ac=Ad-B@K
    near('DARE algebraic residual',Pd,Q+adj(Ad)@Pd@Ad-adj(Ad)@Pd@B@K)
    check('DARE closed loop stable',max(abs(np.linalg.eigvals(Ac)))<1)
    near('DARE closed loop identity',Pd,Q+adj(K)@R@K+adj(Ac)@Pd@Ac)
    v=Ad@x+B@u
    near('DARE completion of square',np.asarray(adj(x)@Q@x+adj(u)@R@u+adj(v)@Pd@v-adj(x)@Pd@x),np.asarray(adj(u+K@x)@M@(u+K@x)))
    D=np.zeros((n,n),complex)
    for k in range(80):
        D=Q+adj(Ad)@D@Ad-adj(Ad)@D@B@np.linalg.solve(R+adj(B)@D@B,adj(B)@D@Ad)
    near('DARE recursion convergence',D,Pd)
    Pc=solve_continuous_are(A,B,Q,R);G=B@np.linalg.solve(R,adj(B)); Kc=np.linalg.solve(R,adj(B)@Pc);Acc=A-B@Kc
    near('CARE algebraic residual',adj(A)@Pc+Pc@A-Pc@G@Pc+Q,np.zeros((n,n)))
    check('CARE closed loop stable',max(np.linalg.eigvals(Acc).real)<0)
    near('CARE closed loop identity',adj(Acc)@Pc+Pc@Acc,-Q-adj(Kc)@R@Kc)
    d=A@x+B@u
    near('CARE completion of square',np.asarray(adj(x)@Q@x+adj(u)@R@u+2*np.real(adj(x)@Pc@d)),np.asarray(adj(u+Kc@x)@R@(u+Kc@x)))
    T=float(rng.uniform(.25,1.5));F=pd(n) if j%2 else np.zeros((n,n))
    def fun(t,y):
        S=y.reshape(n,n)
        return (adj(A)@S+S@A-S@G@S+Q).ravel()
    sol=solve_ivp(fun,(0,T),F.astype(complex).ravel(),rtol=1e-10,atol=1e-11,dense_output=True)
    check('DRE numerical solution',sol.success)
    S=sol.y[:,-1].reshape(n,n)
    near('DRE Hermitian',S,adj(S));check('DRE nonnegative',np.linalg.eigvalsh(S).min()>-1e-8)
    # Independent Hamiltonian block exponential for finite horizon
    E=expm(T*np.block([[-A,G],[Q,adj(A)]]))
    U1=E[:n,:n]+E[:n,n:]@F;V1=E[n:,:n]+E[n:,n:]@F
    near('DRE Hamiltonian finite terminal',S,np.linalg.solve(U1.T,V1.T).T)
    # Exact finite terminal cost along time-dependent optimal trajectory
    def state(t,y):
        xx=y[:n]
        St=sol.sol(T-t).reshape(n,n)
        uu=-np.linalg.solve(R,adj(B)@St@xx)
        dx=A@xx+B@uu
        ell=(adj(xx)@Q@xx+adj(uu)@R@uu).real
        return np.r_[dx,ell]
    tr=solve_ivp(state,(0,T),np.r_[x,0.0],rtol=1e-9,atol=1e-10)
    xe=tr.y[:n,-1]
    near('DRE exact optimal terminal cost',np.asarray(tr.y[-1,-1]+adj(xe)@F@xe),np.asarray(adj(x)@S@x))
    # Stable trajectory accumulation verifies infinite cost on large horizon.
    for Mcl,Psol,Ksol,dis in [(Ac,Pd,K,True),(Acc,Pc,Kc,False)]:
        Qcl=Q+adj(Ksol)@R@Ksol
        if dis:
            xx=x.copy(); cost=0.0
            for k in range(100):cost+=(adj(xx)@Qcl@xx).real;xx=Mcl@xx
        else:
            from scipy.linalg import solve_continuous_lyapunov
            W=solve_continuous_lyapunov(adj(Mcl),-Qcl)
            cost=adj(x)@W@x
        near('infinite closed loop cost',np.asarray(cost),np.asarray(adj(x)@Psol@x))
# scalar formulas and terminal monotonicity counterexample
for t in np.linspace(0,4,50):
    e=np.exp(-4*t); s=3*(1-e)/(3+e)
    near('scalar CARE DRE derivative',np.asarray(48*e/(3+e)**2),np.asarray(3-2*s-s*s))
    w=np.tanh(t);sf=(2+w)/(1+2*w)
    near('terminal DRE scalar derivative',np.asarray(-3*(1-w*w)/(1+2*w)**2),np.asarray(1-sf*sf))
    xx=complex(t,1);uu=complex(-.3,t)
    near('terminal discrete completed square',np.asarray(abs(xx)**2+abs(uu)**2+2*abs(xx+uu)**2),np.asarray(5/3*abs(xx)**2+3*abs(uu+2/3*xx)**2))
# Cross-Riccati identity independently checked for arbitrary Hermitian P1,P2.
for j in range(80):
    n=1+j%4;m=1+j%3
    A=cmat(n,n)/2;B=cmat(n,m)/2;Q=pd(n);R=pd(m)
    P1=pd(n);P2=pd(n);D=P1-P2
    M1=R+adj(B)@P1@B; M2=R+adj(B)@P2@B
    K1=np.linalg.solve(M1,adj(B)@P1@A); K2=np.linalg.solve(M2,adj(B)@P2@A)
    f1=Q+adj(A)@P1@A-adj(A)@P1@B@K1
    f2=Q+adj(A)@P2@A-adj(A)@P2@B@K2
    near('discrete two-solution identity map',f1-f2,adj(A-B@K1)@D@(A-B@K2))
# Exact branch checks in scalar examples.
import sympy as sp
for p0 in (sp.Rational(1),-sp.Rational(7,8)):
    check('DARE scalar roots',p0==sp.Rational(7,8)+p0/(4*(1+p0)))
    a0=sp.Rational(1,2)-p0/(2*(1+p0))
    check('DARE scalar stabilizing branch',(abs(a0)<1)==(p0>0))
for p0 in (sp.Rational(1),sp.Rational(-3)):
    check('CARE scalar roots',-2*p0-p0*p0+3==0)
    check('CARE scalar stabilizing branch',(-1-p0<0)==(p0>0))
for name,n in sorted(count.items()):print(f'{name}: {n}')
print('PASS',sum(count.values()),'individual assertions')
