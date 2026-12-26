"""TS-16: niezależna weryfikacja filtru dyskretnego i ciągłego."""
from collections import Counter
import math
import numpy as np
from scipy.linalg import block_diag, solve_discrete_are, expm
from scipy.integrate import solve_ivp

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
def gain(P,C,R):
    return np.linalg.solve(C@P@C.T+R,C@P).T
def update(P,C,R):
    K=gain(P,C,R)
    I=np.eye(P.shape[0])
    PP=(I-K@C)@P@(I-K@C).T+K@R@K.T
    return K,PP
# Zestaw wszystkich pomiarów jako liniowy obraz stanu początkowego
# i szumów. Porównujemy ze zwykłą regresją gaussowską dla pełnej
# macierzy kowariancji (nie z innym filtrem rekurencyjnym).
for _ in range(120):
    n=int(rng.integers(1,4));p=int(rng.integers(1,4));N=5
    A=rng.normal(size=(n,n))*.55; C=rng.normal(size=(p,n))
    P0=rng.normal(size=(n,n));P0=P0@P0.T
    if rng.random()<.25:P0[-1,:]=0;P0[:,-1]=0
    Q0=rng.normal(size=(n,n));Q=Q0@Q0.T*.2
    R0=rng.normal(size=(p,p));R=R0@R0.T+.4*np.eye(p)
    # primitive = [x0,w0,...,wN-2,v0,...,vN-1], all centered
    D=n*N+p*N; cov=block_diag(P0,*([Q]*(N-1)),*([R]*N))
    X=np.zeros((n,D)); X[:,:n]=np.eye(n)
    xs=[];ys=[]
    for k in range(N):
        Y=C@X;Y[:,n*N+k*p:n*N+(k+1)*p]+=np.eye(p)
        xs.append(X.copy());ys.append(Y.copy())
        if k+1<N:
            X=A@X;X[:,(k+1)*n:(k+2)*n]+=np.eye(n)
    z=rng.multivariate_normal(np.zeros(D),cov,check_valid="raise")
    P=P0.copy(); estimate=np.zeros(n); predicted_maps=[]
    Epred=np.zeros((n,D)); all_innov=[]
    for k in range(N):
        K,PP=update(P,C,R)
        H=np.concatenate(ys[:k+1],axis=0)
        Sbig=H@cov@H.T; cross=xs[k]@cov@H.T
        Kbatch=np.linalg.solve(Sbig,cross.T).T
        batch_cov=xs[k]@cov@xs[k].T-cross@Kbatch.T
        check("batch vs filter covariance",np.allclose(PP,batch_cov,atol=2e-8,rtol=2e-8))
        check("Joseph vs subtractive",np.allclose(PP,P-K@C@P,atol=2e-10,rtol=2e-10))
        check("posterior covariance PSD",np.linalg.eigvalsh(PP).min()>-1e-10)
        y=ys[k]@z; est=estimate+K@(y-C@estimate)
        check("batch vs filter estimate",np.allclose(est,Kbatch@H@z,atol=2e-8,rtol=2e-8))
        innov=ys[k]-C@Epred
        check("innovation covariance",np.allclose(innov@cov@innov.T,C@P@C.T+R,atol=2e-9,rtol=2e-9))
        if all_innov:
            check("innovation cross covariance",np.max(abs(innov@cov@np.concatenate(all_innov,axis=0).T))<2e-8)
        all_innov.append(innov)
        Epost=Epred+K@innov
        e=xs[k]-Epost
        check("posterior orthogonality",np.max(abs(e@cov@H.T))<2e-8)
        L=K+rng.normal(size=K.shape)
        extra=(np.eye(n)-L@C)@P@(np.eye(n)-L@C).T+L@R@L.T-PP
        check("Loewner optimal correction",np.linalg.eigvalsh(extra).min()>-1e-9)
        P=A@PP@A.T+Q;estimate=A@est;Epred=A@Epost
# Stacjonarna DARE: niezależny algorytm Schura oraz zbieżność
# z dwóch różnych warunków początkowych.
for _ in range(90):
    n=int(rng.integers(1,4));A=rng.normal(size=(n,n))*.55
    C=np.eye(n);Q=np.eye(n)*.4;R=np.eye(n)*1.3
    Pstar=solve_discrete_are(A.T,C.T,Q,R)
    K,PP=update(Pstar,C,R)
    check("dual DARE residual",np.allclose(Pstar,A@PP@A.T+Q,atol=1e-9,rtol=1e-9))
    check("dual error stable",max(abs(np.linalg.eigvals(A@(np.eye(n)-K@C))))<1)
    for P0 in [np.zeros((n,n)),np.eye(n)*20]:
        P=P0
        for k in range(160):
            _,PP=update(P,C,R);P=A@PP@A.T+Q
        check("DARE convergence any initial",np.allclose(P,Pstar,atol=2e-8,rtol=2e-8))
# Niezależny rozkład prawdopodobieństwa: przykład niegaussowski.
x=np.array([1.,-1.,1.,-1.]);v=np.array([2.,2.,-2.,-2.]);y=x+v
check("nonGaussian affine mse",abs(np.mean((x-y/5)**2)-.8)<1e-12)
lut={3:1,1:-1,-1:1,-3:-1}
check("nonGaussian conditional mse",np.mean((x-np.array([lut[t] for t in y]))**2)==0)
# Ciągłe równanie Riccatiego: niezależne rozwiązanie przez
# wykładniczą macierz hamiltonowską dla ilorazu Y X^{-1},
# następnie kowariancja rozszerzonego procesu (e,I).
for _ in range(60):
    n=int(rng.integers(1,4));p=int(rng.integers(1,3));T=float(rng.uniform(.25,1.4))
    A=rng.normal(size=(n,n))*.45;C=rng.normal(size=(p,n));G=rng.normal(size=(n,n))*.4
    Q=G@G.T;R=np.eye(p)*float(rng.uniform(.4,2));P0=np.eye(n)*float(rng.uniform(0,2))
    H=C.T@np.linalg.solve(R,C)
    M=np.block([[-A.T,H],[Q,A]])
    def f(t,z):
        P=z.reshape(n,n);return (A@P+P@A.T+Q-P@H@P).ravel()
    sol=solve_ivp(f,[0,T],P0.ravel(),dense_output=True,rtol=1e-10,atol=1e-11)
    E=expm(T*M)@np.r_[np.eye(n),P0]
    X=E[:n];Y=E[n:]
    Pexact=np.linalg.solve(X.T,Y.T).T
    P=sol.y[:,-1].reshape(n,n)
    check("continuous Riccati block solution",np.allclose(P,Pexact,rtol=2e-8,atol=2e-8))
    check("continuous Riccati PSD",np.linalg.eigvalsh(P).min()>-1e-9)
    Rhalf=np.linalg.cholesky(R)
    def joint_rhs(t,z):
        P=sol.sol(t).reshape(n,n); K=np.linalg.solve(R,C@P).T
        J=np.block([[A-K@C,np.zeros((n,p))],[C,np.zeros((p,p))]])
        noise=np.block([[G,-K@Rhalf],[np.zeros((p,n)),Rhalf]])
        cov=z.reshape(n+p,n+p)
        return (J@cov+cov@J.T+noise@noise.T).ravel()
    J0=block_diag(P0,np.zeros((p,p)))
    joint=solve_ivp(joint_rhs,[0,T],J0.ravel(),rtol=2e-10,atol=2e-11)
    J=joint.y[:,-1].reshape(n+p,n+p)
    check("Kalman Bucy error covariance",np.allclose(J[:n,:n],P,atol=2e-8,rtol=2e-8))
    check("Kalman Bucy innovation orthogonality",np.max(abs(J[:n,n:]))<2e-8)
    check("Kalman Bucy innovation covariance",np.allclose(J[n:,n:],T*R,atol=2e-8,rtol=2e-8))
for t in np.linspace(0,5,120):
    check("continuous scalar tanh",abs((1-np.tanh(t)**2)-1/np.cosh(t)**2)<1e-12)
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
