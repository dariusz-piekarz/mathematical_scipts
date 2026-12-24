"""TS-17: niezależna weryfikacja kosztów LQG i separacji."""
from collections import Counter
import math
import numpy as np
from scipy.linalg import solve_discrete_are, solve_discrete_lyapunov, block_diag
from scipy.integrate import solve_ivp, quad
import sympy as sp

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
def psd(n,shift=.0):
    X=rng.normal(size=(n,n))
    return X@X.T+shift*np.eye(n)
def filter_gain(P,C,R):
    K=np.linalg.solve(C@P@C.T+R,C@P).T
    E=np.eye(P.shape[0])-K@C
    return K,E@P@E.T+K@R@K.T
def riccati(A,B,Qc,Rc,F,N):
    n=A.shape[0];S=[None]*(N+1);L=[None]*N;M=[None]*N
    S[N]=F
    for k in range(N-1,-1,-1):
        M[k]=Rc+B.T@S[k+1]@B
        L[k]=np.linalg.solve(M[k],B.T@S[k+1]@A)
        S[k]=Qc+A.T@S[k+1]@A-L[k].T@M[k]@L[k]
        S[k]=(S[k]+S[k].T)/2
    return S,L,M
# Bezpośrednie propagowanie średnich i kowariancji (x,e^-)
# oraz kosztów przy rzeczywistym i celowo zaburzonym sprzężeniu.
for _ in range(120):
    n=int(rng.integers(1,4));m=int(rng.integers(1,3));p=int(rng.integers(1,3));N=5
    A=rng.normal(size=(n,n))*.5;B=rng.normal(size=(n,m));C=rng.normal(size=(p,n))
    Q=psd(n)*.2;R=psd(p,.5);Qc=psd(n)*.4;Rc=psd(m,.5);F=psd(n)*.5
    P0=psd(n)*.4;xbar=rng.normal(size=n)
    S,L,M=riccati(A,B,Qc,Rc,F,N)
    pminus=P0.copy();K=[];Pplus=[]
    for k in range(N):
        kk,pp=filter_gain(pminus,C,R);K.append(kk);Pplus.append(pp)
        pminus=A@pp@A.T+Q
    formula=xbar@S[0]@xbar+np.trace(S[0]@P0)
    formula+=sum(np.trace(S[k+1]@Q)+np.trace(L[k].T@M[k]@L[k]@Pplus[k]) for k in range(N))
    for variant in ["optimal","shift","other_gain"]:
        cov=np.block([[P0,P0],[P0,P0]])
        mean=np.r_[xbar,np.zeros(n)];actual=0.;penalty=0.
        for k in range(N):
            E=np.eye(n)-K[k]@C
            # xhat^+ = x-Ee^-+Kv ; u=-Lalt*xhat^++offset
            dev=rng.normal(size=m)*.2 if variant=="shift" else np.zeros(m)
            LA=L[k]+rng.normal(size=L[k].shape)*.2 if variant=="other_gain" else L[k]
            U=np.c_[-LA,LA@E];Uv=-LA@K[k]
            umean=U@mean+dev;ucov=U@cov@U.T+Uv@R@Uv.T
            actual+=mean[:n]@Qc@mean[:n]+np.trace(Qc@cov[:n,:n])+umean@Rc@umean+np.trace(Rc@ucov)
            H=np.c_[np.eye(n),-E]; Hv=K[k]
            hatmean=H@mean;hatcov=H@cov@H.T+Hv@R@Hv.T
            diff=L[k]-LA
            dmean=diff@hatmean+dev;dcov=diff@hatcov@diff.T
            penalty+=dmean@M[k]@dmean+np.trace(M[k]@dcov)
            AA=np.block([[A-B@LA,B@LA@E],[np.zeros((n,n)),A@E]])
            W=np.r_[np.eye(n),np.eye(n)]; V=np.r_[-B@LA@K[k],-A@K[k]]
            mean=AA@mean+np.r_[B@dev,np.zeros(n)]
            cov=AA@cov@AA.T+W@Q@W.T+V@R@V.T
        actual+=mean[:n]@F@mean[:n]+np.trace(F@cov[:n,:n])
        check("finite cost identity direct moments",abs(actual-formula-penalty)<1e-7*(1+abs(actual)))
        check("finite LQG minimum",actual>=formula-1e-7*(1+abs(formula)))
        if variant=="optimal":
            check("finite LQG attains minimum",abs(actual-formula)<1e-8*(1+abs(formula)))
# Stacjonarna kowariancja rozwiązana wprost i średni koszt.
for _ in range(120):
    n=int(rng.integers(1,4));m=n;p=n
    A=rng.normal(size=(n,n))*.55;B=np.eye(n);C=np.eye(n)
    Q=psd(n)*.4;R=psd(p,.7);Qc=psd(n,.4);Rc=psd(m,.6)
    S=solve_discrete_are(A,B,Qc,Rc);P=solve_discrete_are(A.T,C.T,Q,R)
    M=Rc+B.T@S@B;L=np.linalg.solve(M,B.T@S@A)
    K,PP=filter_gain(P,C,R);E=np.eye(n)-K@C
    AA=np.block([[A-B@L,B@L@E],[np.zeros((n,n)),A@E]])
    Nw=np.r_[np.eye(n),np.eye(n)];Nv=np.r_[-B@L@K,-A@K]
    Om=Nw@Q@Nw.T+Nv@R@Nv.T
    cov=solve_discrete_lyapunov(AA,Om)
    check("separation spectrum",np.max(abs(np.linalg.eigvals(AA)))<1)
    check("stationary block covariance",np.allclose(cov[n:,n:],P,atol=2e-8,rtol=2e-8))
    U=np.c_[-L,L@E];Uv=-L@K
    cost=np.trace(Qc@cov[:n,:n])+np.trace(Rc@(U@cov@U.T+Uv@R@Uv.T))
    formula=np.trace(S@Q)+np.trace(L.T@M@L@PP)
    check("stationary average cost",abs(cost-formula)<1e-8*(1+abs(formula)))
# Ciągłe równania Riccatiego i niezależna propagacja
# rozszerzonego procesu (x,e) z kosztem jako dodatkową składową.
for _ in range(60):
    n=int(rng.integers(1,3));p=int(rng.integers(1,3));m=int(rng.integers(1,3));T=float(rng.uniform(.25,1.3))
    A=rng.normal(size=(n,n))*.4;B=rng.normal(size=(n,m));C=rng.normal(size=(p,n))
    Q=psd(n)*.25;R=psd(p,.7);Qc=psd(n)*.4;Rc=psd(m,.6);F=psd(n)*.3;P0=psd(n)*.3
    xbar=rng.normal(size=n);Hr=B@np.linalg.solve(Rc,B.T);Ho=C.T@np.linalg.solve(R,C)
    def ss(t,z):
        S=z.reshape(n,n);return -(A.T@S+S@A-S@Hr@S+Qc).ravel()
    def pp(t,z):
        P=z.reshape(n,n);return (A@P+P@A.T+Q-P@Ho@P).ravel()
    Ssol=solve_ivp(ss,[T,0],F.ravel(),dense_output=True,rtol=2e-10,atol=2e-11)
    Psol=solve_ivp(pp,[0,T],P0.ravel(),dense_output=True,rtol=2e-10,atol=2e-11)
    def gains(t):
        S=Ssol.sol(t).reshape(n,n);P=Psol.sol(t).reshape(n,n)
        L=np.linalg.solve(Rc,B.T@S);K=np.linalg.solve(R,C@P).T
        return S,P,L,K
    J0=np.block([[P0,P0],[P0,P0]]);mean0=np.r_[xbar,np.zeros(n)]
    d=2*n
    def rhs(t,z):
        S,P,L,K=gains(t)
        cov=z[:d*d].reshape(d,d);mean=z[d*d:d*d+d]
        J=np.block([[A-B@L,B@L],[np.zeros((n,n)),A-K@C]])
        Nw=np.r_[np.eye(n),np.eye(n)];Nv=np.r_[np.zeros((n,p)),-K]
        Om=Nw@Q@Nw.T+Nv@R@Nv.T
        U=np.c_[-L,L];um=U@mean
        cost=mean[:n]@Qc@mean[:n]+np.trace(Qc@cov[:n,:n])+um@Rc@um+np.trace(Rc@U@cov@U.T)
        return np.r_[(J@cov+cov@J.T+Om).ravel(),J@mean,cost]
    sol=solve_ivp(rhs,[0,T],np.r_[J0.ravel(),mean0,0.],rtol=2e-9,atol=2e-10)
    cov=sol.y[:d*d,-1].reshape(d,d);mean=sol.y[d*d:d*d+d,-1]
    direct=sol.y[-1,-1]+mean[:n]@F@mean[:n]+np.trace(F@cov[:n,:n])
    S0=Ssol.sol(0).reshape(n,n)
    def integrand(t):
        S,P,L,K=gains(t);return np.trace(S@Q)+np.trace(L.T@Rc@L@P)
    formula=xbar@S0@xbar+np.trace(S0@P0)+quad(integrand,0,T,epsabs=1e-8)[0]
    check("continuous exact cost direct covariance",abs(direct-formula)<3e-7*(1+abs(formula)))
    check("continuous error covariance",np.allclose(cov[n:,n:],Psol.y[:,-1].reshape(n,n),atol=2e-7,rtol=2e-7))
# Exact examples.
phi=(1+sp.sqrt(5))/2
check("golden ratio average cost",sp.simplify(2*phi-1-sp.sqrt(5))==0)
check("one step cost",sp.Rational(1,8)+sp.Rational(13,8)==sp.Rational(7,4))
for T in np.linspace(.1,5,60):
    check("continuous scalar cost",abs(quad(lambda t:1+np.tanh(t),0,T)[0]-(T+np.log(np.cosh(T))))<1e-10)
# Stacjonarny ciągły LQG: niezależna metoda CARE i Lyapunova.
from scipy.linalg import solve_continuous_are, solve_continuous_lyapunov
for _ in range(90):
    n=int(rng.integers(1,4));A=rng.normal(size=(n,n))*.45
    B=C=np.eye(n);Q=psd(n,.3);R=psd(n,.5);Qc=psd(n,.4);Rc=psd(n,.6)
    S=solve_continuous_are(A,B,Qc,Rc)
    P=solve_continuous_are(A.T,C.T,Q,R)
    L=np.linalg.solve(Rc,B.T@S);K=np.linalg.solve(R,C@P).T
    D=np.block([[A-B@L,B@L],[np.zeros((n,n)),A-K@C]])
    Nw=np.r_[np.eye(n),np.eye(n)];Nv=np.r_[np.zeros((n,n)),-K]
    Om=Nw@Q@Nw.T+Nv@R@Nv.T
    cov=solve_continuous_lyapunov(D,-Om)
    check("continuous separation Hurwitz",np.max(np.linalg.eigvals(D).real)<0)
    check("continuous stationary error covariance",np.allclose(cov[n:,n:],P,atol=2e-8,rtol=2e-8))
    U=np.c_[-L,L]
    actual=np.trace(Qc@cov[:n,:n])+np.trace(Rc@U@cov@U.T)
    expected=np.trace(S@Q)+np.trace(L.T@Rc@L@P)
    check("continuous stationary average cost",abs(actual-expected)<1e-8*(1+abs(expected)))
    H=C.T@np.linalg.solve(R,C)
    def f(t,z):
        Z=z.reshape(n,n);return (A@Z+Z@A.T+Q-Z@H@Z).ravel()
    decay=-np.max(np.linalg.eigvals(A-K@C).real)
    horizon=max(20.,20./decay)
    for P0 in [np.zeros((n,n)),np.eye(n)*5]:
        sol=solve_ivp(f,[0,horizon],P0.ravel(),rtol=2e-9,atol=2e-10)
        Pend=sol.y[:,-1].reshape(n,n)
        check("continuous Riccati convergence",np.allclose(Pend,P,atol=2e-6,rtol=2e-6))
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
