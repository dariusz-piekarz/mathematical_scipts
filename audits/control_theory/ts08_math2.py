"""Reproducible checks for time-varying systems, generic finite-dimensional math."""
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from collections import Counter
rng=np.random.default_rng(2026122408); count=Counter()
def check(name,condition):
    assert condition,name
    count[name]+=1
def near(name,x,y,tol=4e-7):
    check(name,np.linalg.norm(x-y)<=tol*max(1,np.linalg.norm(x),np.linalg.norm(y)))
def adj(M):return M.conj().T
J=np.array([[0.,-1.],[1.,0.]])
def R(t):return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
nodes,weights=leggauss(40)
def qint(f,s,T):
    return sum((T-s)/2*w*f((s+T)/2+(T-s)/2*v) for v,w in zip(nodes,weights))
# Continuous LTV: exact fundamental matrix of noncommuting coefficient family.
for j in range(100):
    lam=-rng.uniform(.4,2,2)
    A=lambda t:J+R(t)@np.diag(lam)@R(t).T
    Phi=lambda t,s:R(t)@np.diag(np.exp(lam*(t-s)))@R(s).T
    B0=rng.normal(size=(2,2))+2*np.eye(2);C0=rng.normal(size=(2,2))+2*np.eye(2)
    B=lambda t:R(.3*t)@B0;C=lambda t:C0@R(-.2*t)
    s=float(rng.uniform(0,1));T=s+float(rng.uniform(.25,1.8));m=(s+T)/2
    near('transition composition',Phi(T,m)@Phi(m,s),Phi(T,s))
    near('transition inverse',Phi(T,s)@Phi(s,T),np.eye(2))
    ref=solve_ivp(lambda t,x:(A(t)@x.reshape(2,2)).ravel(),(s,T),np.eye(2).ravel(),rtol=1e-10,atol=1e-11)
    near('independent transition IVP',ref.y[:,-1].reshape(2,2),Phi(T,s))
    Wc=lambda a,b:qint(lambda r:Phi(b,r)@B(r)@B(r).T@Phi(b,r).T,a,b)
    Wo=lambda a,b:qint(lambda r:Phi(r,a).T@C(r).T@C(r)@Phi(r,a),a,b)
    wc=Wc(s,T);wo=Wo(s,T)
    check('continuous controllability Gram positive',np.linalg.eigvalsh(wc).min()>1e-9)
    check('continuous observability Gram positive',np.linalg.eigvalsh(wo).min()>1e-9)
    d=rng.normal(size=2);v=np.linalg.solve(wc,d)
    u=lambda r:B(r).T@Phi(T,r).T@v
    near('continuous energy steering',qint(lambda r:Phi(T,r)@B(r)@u(r),s,T),d)
    near('continuous minimum energy',qint(lambda r:u(r)@u(r),s,T),d@v)
    x0=rng.normal(size=2)
    iv=solve_ivp(lambda t,x:A(t)@x+B(t)@u(t),(s,T),x0,rtol=1e-10,atol=1e-11)
    near('continuous forced trajectory',iv.y[:,-1],Phi(T,s)@x0+d)
    y=lambda r:C(r)@Phi(r,s)@x0
    near('continuous reconstruction',np.linalg.solve(wo,qint(lambda r:Phi(r,s).T@C(r).T@y(r),s,T)),x0)
    eps=1e-5
    near('continuous reach Gram differential equation',(Wc(s,T+eps)-Wc(s,T-eps))/(2*eps),A(T)@wc+wc@A(T).T+B(T)@B(T).T)
    near('continuous observation Gram differential equation',-(Wo(s+eps,T)-Wo(s-eps,T))/(2*eps),A(s).T@wo+wo@A(s)+C(s).T@C(s))
    P=lambda t:R(t)@np.diag(-1/(2*lam))@R(t).T
    near('continuous converse Lyapunov differential equation',(P(s+eps)-P(s-eps))/(2*eps)+A(s).T@P(s)+P(s)@A(s),-np.eye(2))
    vv=rng.normal(size=2)
    near('continuous converse Gram integral',qint(lambda t:Phi(t,s).T@Phi(t,s),s,s+50),P(s),2e-6)
# Discrete time-varying systems: arbitrary noncommuting and sometimes singular A.
for j in range(120):
    n=2;m=1+j%2;p=1+(j//2)%2;N=2+j%5
    AA=[rng.normal(size=(n,n))/2 for _ in range(N)]
    BB=[rng.normal(size=(n,m)) for _ in range(N)]
    CC=[rng.normal(size=(p,n)) for _ in range(N)]
    if j%5==0:AA[0][1,:]=0
    if j%11==0:BB=[np.zeros((n,m)) for _ in range(N)]
    def Phi(k,l):
        P=np.eye(n)
        for t in range(l,k):P=AA[t]@P
        return P
    L=np.hstack([Phi(N,k+1)@BB[k] for k in range(N)])
    O=np.vstack([CC[k]@Phi(k,0) for k in range(N)])
    Wc=L@L.T;Wo=O.T@O
    check('discrete Gram image rank',np.linalg.matrix_rank(Wc,tol=1e-8)==np.linalg.matrix_rank(L,tol=1e-8))
    check('discrete observation Gram kernel rank',np.linalg.matrix_rank(Wo,tol=1e-8)==np.linalg.matrix_rank(O,tol=1e-8))
    w=np.zeros((n,n))
    for k in range(N):w=AA[k]@w@AA[k].T+BB[k]@BB[k].T
    near('discrete reach recursion',w,Wc)
    w=np.zeros((n,n))
    for k in reversed(range(N)):w=CC[k].T@CC[k]+AA[k].T@w@AA[k]
    near('discrete observe recursion',w,Wo)
    u=rng.normal(size=N*m);d=L@u
    v=np.linalg.pinv(Wc)@d;ustar=L.T@v
    near('discrete energy steering',L@ustar,d)
    near('discrete minimum norm independent',ustar,np.linalg.lstsq(L,d,rcond=None)[0])
    near('discrete minimal energy value',np.asarray(ustar@ustar),np.asarray(d@v))
    x0=rng.normal(size=n)
    x=x0.copy()
    for k in range(N):x=AA[k]@x+BB[k]@u[k*m:(k+1)*m]
    near('discrete forced trajectory',x,Phi(N,0)@x0+d)
    if np.linalg.matrix_rank(O)==n:
        near('discrete state reconstruction',np.linalg.solve(Wo,O.T@(O@x0)),x0)
    # Independent rotating stable product for converse Lyapunov identity.
    r=rng.uniform(.15,.85,2);j0=j%8
    Ap=R(j0+1)@np.diag(r)@R(j0).T
    P=lambda k:R(k)@np.diag(1/(1-r*r))@R(k).T
    near('discrete converse Lyapunov equation',P(j0)-Ap.T@P(j0+1)@Ap,np.eye(2))
# Counterexamples to frozen-time rank tests.
for T in np.linspace(.1,2.5,50):
    s=.2;T=s+T;e1=np.array([1.,0.])
    L=lambda t:R(T-t)@R(t)@e1
    O=lambda t:e1@R(-t)@R(t-s)
    Wc=qint(lambda t:np.outer(L(t),L(t)),s,T)
    Wo=qint(lambda t:np.outer(O(t),O(t)),s,T)
    near('rotating reach counterexample',Wc,(T-s)*np.outer(R(T)@e1,R(T)@e1))
    near('rotating observation counterexample',Wo,(T-s)*np.outer(R(s)@e1,R(s)@e1))
    check('rotating rank one reach',np.linalg.matrix_rank(Wc,tol=1e-9)==1)
    check('rotating rank one observe',np.linalg.matrix_rank(Wo,tol=1e-9)==1)
    check('frozen pair rank two',np.linalg.matrix_rank(np.column_stack([R(T)@e1,J@R(T)@e1]))==2)
    W=qint(lambda t:np.outer(np.array([1,t]),np.array([1,t])),0,T)
    near('growing rank exact Gram',W,np.array([[T,T*T/2],[T*T/2,T**3/3]]))
    near('growing rank determinant',np.asarray(np.linalg.det(W)),np.asarray(T**4/12))
# Singular continuous Gramian: exact reachable line and optimal energy.
for j in range(50):
    s=float(rng.uniform(0,1));T=s+float(rng.uniform(.15,2));gamma=float(rng.normal())
    e1=np.array([1.,0.]);d=gamma*R(T)@e1;u=gamma/(T-s)
    near('singular continuous reach',qint(lambda r:R(T-r)@R(r)@e1*u,s,T),d)
    near('singular continuous minimal energy',qint(lambda r:u*u,s,T),gamma*gamma/(T-s))
for name,n in sorted(count.items()):print(f'{name}: {n}')
print('PASS',sum(count.values()),'individual assertions')
