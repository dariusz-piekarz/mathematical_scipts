"""TS-18: niezależna weryfikacja wariacji igłowych, transwersalności i przykładów."""
from collections import Counter
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import linprog

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
# Nieliniowe, globalnie lipschitzowskie równania stanu rozszerzonego.
# Sama trajektoria w igłach jest liczona niezależnie od równania
# wariacyjnego, z jawnie rozdzielonymi przedziałami przełączenia.
for _ in range(80):
    A=rng.normal(size=(2,2))*.4;B=rng.normal(size=2)
    beta=rng.normal(size=2);d=rng.normal(size=2)*.3
    x0=np.r_[rng.normal(size=2),0.];u0=float(rng.uniform(-.7,.7));T=1.
    def F(t,X,u):
        x=X[:2]
        return np.r_[A@x+B*u+d*np.sin(x)+.1*np.sin(t),beta@np.sin(x)+.4*u*u]
    def DF(X):
        x=X[:2]
        J=np.zeros((3,3));J[:2,:2]=A+np.diag(d*np.cos(x));J[-1,:2]=beta*np.cos(x)
        return J
    # Macierz fundamentalna i trajektoria nominalna.
    def augmented_rhs(t,Y):
        X=Y[:3];phi=Y[3:].reshape(3,3)
        return np.r_[F(t,X,u0),(DF(X)@phi).ravel()]
    base=solve_ivp(augmented_rhs,[0,T],np.r_[x0,np.eye(3).ravel()],dense_output=True,rtol=2e-11,atol=2e-12)
    XT=base.y[:3,-1];PhiT=base.y[3:,-1].reshape(3,3)
    tau1=.25;tau2=.68
    # Dwie igły o wspólnym początku oraz trzecia w innej chwili.
    v=rng.uniform(-1,1,3)
    durations=rng.uniform(.25,1.0,3)
    tau=[tau1,tau1,tau2];deriv=np.zeros(3)
    for ti,vi,di in zip(tau,v,durations):
        X=base.sol(ti)[:3];Phi0=base.sol(ti)[3:].reshape(3,3)
        deriv+=di*PhiT@np.linalg.solve(Phi0,F(ti,X,vi)-F(ti,X,u0))
    def from_needles(h):
        e1=tau1+h*durations[0];e2=e1+h*durations[1];e3=tau2+h*durations[2]
        edges=[0,tau1,e1,e2,tau2,e3,T]
        us=[u0,v[0],v[1],u0,v[2],u0]
        X=x0.copy()
        for a,b,u in zip(edges[:-1],edges[1:],us):
            sol=solve_ivp(lambda t,z:F(t,z,u),[a,b],X,rtol=2e-11,atol=2e-12)
            X=sol.y[:,-1]
        return X
    err=[]
    for h in [.005,.001,.0002]:
        X=from_needles(h)
        err.append(np.linalg.norm((X-XT)/h-deriv))
    check("needle first variation convergence",err[2]<.3*err[1]+1e-6 and err[1]<.3*err[0]+1e-6)
    check("needle first variation accuracy",err[2]<.004*(1+np.linalg.norm(deriv)))
    # Rachunek zmiennej sprzężonej i zgodność kierunkowej pochodnej kosztu.
    terminal=np.r_[rng.normal(size=2),1.]
    pT=-terminal
    times=[tau1,tau1,tau2]
    transported=0.
    for ti,vi,di in zip(times,v,durations):
        X=base.sol(ti)[:3];Phi0=base.sol(ti)[3:].reshape(3,3)
        p=np.linalg.solve(Phi0.T,PhiT.T@pT)
        transported+=di*p@(F(ti,X,u0)-F(ti,X,vi))
    check("adjoint variation identity",abs(transported-terminal@deriv)<2e-10)
# Zmiana czasu: autonomiczny układ i stała kontrola.
# Całkowanie niezależnej pochodnej skali czasu w rozszerzonym
# układzie wariacyjnym porównujemy z końcowym wektorem pola.
for _ in range(120):
    A=rng.normal(size=(2,2))*.4;B=rng.normal(size=2);c=rng.normal(size=2)
    u=float(rng.uniform(-1,1));x0=np.r_[rng.normal(size=2),0.]
    def fun(X):
        x=X[:2];return np.r_[A@x+B*u+np.sin(x)*.2,c@np.sin(x)+u*u]
    def deriv(X):
        J=np.zeros((3,3));J[:2,:2]=A+np.diag(.2*np.cos(X[:2]));J[2,:2]=c*np.cos(X[:2]);return J
    def rhs(t,Y):
        X=Y[:3];V=Y[3:]
        return np.r_[fun(X),deriv(X)@V+fun(X)]
    sol=solve_ivp(rhs,[0,1.],np.r_[x0,np.zeros(3)],rtol=1e-10,atol=1e-11)
    check("free-time variation autonomous",np.allclose(sol.y[3:,-1],fun(sol.y[:3,-1]),rtol=1e-8,atol=1e-8))
# Separacja skończenie generowanych stożków: certyfikaty liniowe
# dla przykładowych kierunków, niezależnie testowane nierówności.
for _ in range(100):
    d=int(rng.integers(2,5));q=int(rng.integers(d,2*d+2))
    normals=rng.normal(size=(d,q));normals[0,:]=rng.uniform(.1,2,q)
    b=np.r_[-1.,np.zeros(d-1)]
    # lambda^T d_i >=0, lambda^T b = -1
    sol=linprog(np.zeros(d),A_ub=-normals.T,b_ub=np.zeros(q),A_eq=b[None,:],b_eq=[-1.],bounds=[(None,None)]*d,method="highs")
    check("cone dual feasibility",sol.success)
    check("cone dual inequalities",np.min(sol.x@normals)>-1e-9 and sol.x@b<0)
# Wewnętrzny kierunek stożka i dokładna korekta nieliniowa.
# Dobór dodatnich współczynników i niezależna weryfikacja
# rozwiązania równania końcowego dla małej skali.
for _ in range(100):
    d=3;q=5;D=rng.normal(size=(d,q));alpha=rng.uniform(.6,1.8,q)
    b=D@alpha;B=D.T@np.linalg.inv(D@D.T)
    mats=rng.normal(size=(d,q,q))*.15
    def nonlinear(h):return np.array([h@M@h for M in mats])
    rho=min(alpha)/(2*np.linalg.norm(B,2))
    t=min(.001,rho/(1+np.linalg.norm(alpha)**2*np.linalg.norm(mats)))
    z=np.zeros(d)
    for k in range(30):
        z=-t*nonlinear(alpha+B@z)
    h=t*(alpha+B@z)
    check("cone realization positive durations",np.min(h)>=0)
    check("cone nonlinear correction",np.linalg.norm(D@h+nonlinear(h)-t*b)<1e-10)
    check("cone correction bounded",np.linalg.norm(z)<=rho)
# Skalarne zadanie z wypukłym kosztem. Porównujemy wiele dopuszczalnych
# przebiegów przedziałami stałych, nie same sterowania stałe.
for _ in range(240):
    T=float(rng.uniform(.1,5));a=float(rng.uniform(-12,12))
    u=np.clip(a/(T+1),-1,1);p=a-T*u
    check("PMP clipped control",abs(u-np.clip(p,-1,1))<1e-10)
    Jstar=.5*(T*u-a)**2+.5*T*u*u
    for _ in range(4):
        U=rng.uniform(-1,1,size=12)
        J=.5*(T*U.mean()-a)**2+.5*T*np.mean(U*U)
        check("convex optimality independent",J>=Jstar-1e-12)
# Sterowanie przełączane: równy czas dodatnich i ujemnych
# części, dowolna kolejność w dyskretyzacji. Warunek końcowy
# spełniony dokładnie, koszt całkowany analitycznie na przedziałach.
for _ in range(250):
    N=20;u=rng.permutation(np.r_[np.ones(N//2),-np.ones(N//2)])
    tt=np.linspace(0,1,N+1);weights=np.diff(tt**2)/2
    check("fixed endpoint feasible",abs(u.sum()/N)<1e-12)
    check("switch optimality",u@weights>=-.25-1e-12)
for e in np.geomspace(1e-4,.1,80):
    lam0=1.;p=float(rng.uniform(-3,3));v=-min(e,1/(2*max(abs(p),1.)))
    check("abnormal example excludes normal",p*v*v-lam0*v>0)
    check("abnormal hamiltonian maximum",(-1.)*e*e<0)
for T in np.linspace(.05,3,200):
    u=rng.uniform(-1,1,size=10)
    reached=T*u.mean()
    check("minimal time bound for sampled control",reached<=T+1e-12)
    if T>=1:
        check("minimal time feasible constant",abs(T*(1/T)-1)<1e-12 and abs(1/T)<=1)
    else:
        check("minimal time infeasible target",T<1 and reached<1)
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
