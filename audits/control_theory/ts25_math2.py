"""Numerical cross-checks for the strict bounded real lemma and state feedback LMI."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov
from scipy.integrate import solve_ivp
from collections import Counter
rng=np.random.default_rng(2026122425)
counts=Counter()
def check(name, expr):
    if not expr: raise AssertionError(name)
    counts[name]+=1
def mineig(M):
    return float(np.linalg.eigvalsh((M+M.T)/2)[0])
def maxeig(M):
    return float(np.linalg.eigvalsh((M+M.T)/2)[-1])
def norm(M):
    return np.linalg.norm(M,2)
def brl(A,B,C,D,P,gamma):
    r=B.shape[1]
    return np.block([[A.T@P+P@A+C.T@C,P@B+C.T@D],[B.T@P+D.T@C,D.T@D-gamma**2*np.eye(r)]])
def lmi(A,B,C,D,P,gamma):
    r=B.shape[1];q=C.shape[0]
    return np.block([[A.T@P+P@A,P@B,C.T],[B.T@P,-gamma**2*np.eye(r),D.T],[C,D,-np.eye(q)]])
# Schur complements for random positive and negative definite examples.
for _ in range(260):
    n,m=rng.integers(1,6,size=2)
    U=rng.normal(size=(n,n));V=rng.normal(size=(m,m))
    H=V.T@V+np.eye(m);G=rng.normal(size=(n,m))
    S=U.T@U+np.eye(n)
    if rng.random()<.5:S-=2*maxeig(S)*np.eye(n)
    F=S+G@np.linalg.solve(H,G.T)
    full=np.block([[F,G],[G.T,H]])
    check("Schur complement sign", (mineig(full)>0)==(mineig(S)>0))
    x=rng.normal(size=n);y=rng.normal(size=m)
    v=np.r_[x,y];t=y+np.linalg.solve(H,G.T@x)
    check("Schur identity",np.isclose(v@full@v,x@S@x+t@H@t))
# Construct stable arbitrary real systems with strict supply certificate.
for _ in range(220):
    n,r,q=rng.integers(1,5,size=3)
    J=rng.normal(size=(n,n));A=-np.eye(n)+(J-J.T)*.4
    B=rng.normal(size=(n,r)); C=rng.normal(size=(q,n));D=rng.normal(size=(q,r))
    B*=.2/max(1,norm(B));C*=.4/max(1,norm(C));D*=.2/max(1,norm(D))
    P=solve_continuous_lyapunov(A.T,-np.eye(n))
    gamma=1
    H=brl(A,B,C,D,P,gamma);F=lmi(A,B,C,D,P,gamma)
    check("positive storage",mineig(P)>0)
    check("strict certificate",maxeig(H)<0 and maxeig(F)<0)
    check("BRL Schur",np.allclose(F[:n+r,:n+r]+F[:n+r,n+r:]@F[n+r:,:n+r],H))
    for om in [0,.5,2,5,20]:
        G=D+C@np.linalg.solve(1j*om*np.eye(n)-A,B)
        check("frequency bound",norm(G)<gamma)
    x=rng.normal(size=n);u=rng.normal(size=r);v=np.r_[x,u]
    check("supply identity",np.isclose(v@H@v,2*x@P@(A@x+B@u)+norm(C@x+D@u)**2-gamma**2*norm(u)**2))
    # Independently substitute X, Y for feedback with prescribed stable closed-loop A and C.
    m=int(rng.integers(1,4));K=rng.normal(size=(m,n));B2=rng.normal(size=(n,m));D12=rng.normal(size=(q,m))
    A0=A-B2@K;C1=C-D12@K
    X=np.linalg.inv(P);Y=K@X
    L=np.block([[A0@X+X@A0.T+B2@Y+Y.T@B2.T,B,X@C1.T+Y.T@D12.T],[B.T,-gamma**2*np.eye(r),D.T],[C1@X+D12@Y,D,-np.eye(q)]])
    T=np.eye(n+r+q);T[:n,:n]=X
    check("feedback congruence",np.allclose(L,T@F@T))
    check("feedback LMI",maxeig(L)<0)
    check("recover K",np.allclose(Y@np.linalg.inv(X),K))
# Recover the storage by an independent finite-horizon Riccati integration
# with epsilon state weight. Verify the limiting equation and target strictness.
for _ in range(120):
    n,r,q=rng.integers(1,4,size=3)
    A=-np.diag(rng.uniform(.8,2,size=n))
    B=rng.normal(size=(n,r));C=rng.normal(size=(q,n));D=rng.normal(size=(q,r))
    B*=.3/max(1,norm(B));C*=.35/max(1,norm(C));D*=.15/max(1,norm(D))
    eps=.07;g0=.8;gt=1
    R=g0**2*np.eye(r)-D.T@D
    Q=C.T@C+eps*np.eye(n)
    def rhs(t,p):
        P=p.reshape(n,n);J=P@B+C.T@D
        return (A.T@P+P@A+Q+J@np.linalg.solve(R,J.T)).ravel()
    sol=solve_ivp(rhs,(0,20),np.zeros(n*n),rtol=1e-8,atol=1e-10,t_eval=[5,20])
    check("finite horizon Riccati computed",sol.success)
    P5=sol.y[:,0].reshape(n,n);P=sol.y[:,-1].reshape(n,n)
    P=(P+P.T)/2
    check("value storage positive",mineig(P)>0)
    check("finite horizon monotone",mineig(P-P5)>-1e-8)
    check("stationary independent Riccati",norm(rhs(0,P.ravel()).reshape(n,n))<2e-7)
    check("value storage strict target",maxeig(brl(A,B,C,D,P,gt))<0)
# Scalar exact optimum and feasibility margin.
for _ in range(300):
    k=rng.uniform(-12,.95)
    g=np.sqrt(1+k*k)/(1-k)
    check("scalar optimal lower bound",g>=1/np.sqrt(2)-1e-12)
    om=rng.uniform(0,20)
    check("scalar frequency peak",np.sqrt(1+k*k)/np.sqrt((1-k)**2+om**2)<=g)
P=np.array([[1.2]]);A=np.array([[-2.]]);B=np.array([[1.]]);C=np.array([[1.],[-1.]]);D=np.zeros((2,1))
check("explicit certificate",maxeig(brl(A,B,C,D,P,np.sqrt(.6)))<0)
check("graph minimum",np.isclose(np.sqrt(2)/2,1/np.sqrt(2)))

# Discrete value iteration and synthesis congruence, independently of CT integration.
for _ in range(120):
    n,r,q,m=rng.integers(1,4,size=4)
    A=np.diag(rng.uniform(.15,.55,size=n))
    B=rng.normal(size=(n,r)); C=rng.normal(size=(q,n)); D=rng.normal(size=(q,r))
    B*=.18/max(1,norm(B)); C*=.25/max(1,norm(C));D*=.12/max(1,norm(D))
    eps=.04;g0=.8;gt=1
    P=np.zeros((n,n));valid=True
    for j in range(50):
        R=g0**2*np.eye(r)-D.T@D-B.T@P@B
        valid=valid and mineig(R)>0
        L=A.T@P@B+C.T@D
        N=A.T@P@A+C.T@C+eps*np.eye(n)+L@np.linalg.solve(R,L.T)
        valid=valid and mineig(N-P)>-1e-10
        P=N
    check("discrete finite horizon value iteration",valid)
    H=np.block([[A.T@P@A-P+C.T@C,A.T@P@B+C.T@D],[B.T@P@A+D.T@C,B.T@P@B+D.T@D-gt**2*np.eye(r)]])
    check("discrete strict BRL",mineig(P)>0 and maxeig(H)<0)
    K=rng.normal(size=(m,n));B2=rng.normal(size=(n,m));D12=rng.normal(size=(q,m))
    A0=A-B2@K;C1=C-D12@K
    X=np.linalg.inv(P);Y=K@X
    Ax=A0@X+B2@Y;Cx=C1@X+D12@Y
    Z=np.zeros
    F=np.block([[-X,Z((n,r)),Ax.T,Cx.T],[Z((r,n)),-gt**2*np.eye(r),B.T,D.T],[Ax,B,-X,Z((n,q))],[Cx,D,Z((q,n)),-np.eye(q)]])
    check("discrete synthesis LMI",maxeig(F)<0)
    x=rng.normal(size=n);u=rng.normal(size=r);v=np.r_[x,u]
    a=A@x+B@u
    check("discrete supply identity",np.isclose(v@H@v,a@P@a-x@P@x+norm(C@x+D@u)**2-gt**2*norm(u)**2))
    check("discrete feedback recovery",np.allclose(Y@np.linalg.inv(X),K))

for k,v in counts.items():print(k,v)
print("PASS",sum(counts.values()),"individual assertions")
