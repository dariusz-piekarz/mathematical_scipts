"""Cross-check balanced truncation against Lyapunov solves, SVD, and independent simulation."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov, solve_discrete_lyapunov, cholesky
from scipy.integrate import solve_ivp
from collections import Counter
rng=np.random.default_rng(2026122426)
counts=Counter()
def check(name, expr):
    if not expr:raise AssertionError(name)
    counts[name]+=1
def norm(a):
    return np.linalg.norm(a,2)
def align(A,B,C,disc=False):
    if disc:
        P=solve_discrete_lyapunov(A,B@B.T)
        Q=solve_discrete_lyapunov(A.T,C.T@C)
    else:
        P=solve_continuous_lyapunov(A,-B@B.T)
        Q=solve_continuous_lyapunov(A.T,-C.T@C)
    L=cholesky(P,lower=True);N=cholesky(Q,lower=True)
    U,s,Vt=np.linalg.svd(N.T@L)
    T=L@Vt.T@np.diag(s**-.5)
    Ti=np.diag(s**-.5)@U.T@N.T
    return Ti@A@T,Ti@B,C@T,s,T,Ti,P,Q
def tf(A,B,C,s):
    return C@np.linalg.solve(s*np.eye(len(A))-A,B)
for disc in (False,True):
    for _ in range(130):
        n=int(rng.integers(2,6));r=int(rng.integers(1,n))
        J=rng.normal(size=(n,n))
        A=-np.diag(rng.uniform(.8,2,size=n))+.25*(J-J.T)
        if disc:A=A/(norm(A)*1.5)
        B=np.eye(n)+.2*rng.normal(size=(n,n))
        C=np.eye(n)+.2*rng.normal(size=(n,n))
        Ab,Bb,Cb,s,T,Ti,P,Q=align(A,B,C,disc)
        S=np.diag(s);S1=S[:r,:r]
        Ar=Ab[:r,:r];Br=Bb[:r];Cr=Cb[:,:r]
        check("balancing inverse",np.allclose(T@Ti,np.eye(n),atol=1e-10))
        check("transformed controllability gramian",np.allclose(Ti@P@Ti.T,S))
        check("transformed observability gramian",np.allclose(T.T@Q@T,S))
        check("Hankel singular values from PQ",np.allclose(np.sort(np.real(np.linalg.eigvals(P@Q))),np.sort(s*s)))
        check("retained stable",np.max(abs(np.linalg.eigvals(Ar)))<1 if disc else np.max(np.real(np.linalg.eigvals(Ar)))<0)
        if disc:
            check("discrete control inequality",np.min(np.linalg.eigvalsh(S1-Ar@S1@Ar.T-Br@Br.T))>=-1e-8)
            check("discrete observe inequality",np.min(np.linalg.eigvalsh(S1-Ar.T@S1@Ar-Cr.T@Cr))>=-1e-8)
        else:
            check("continuous retained gramian",np.allclose(solve_continuous_lyapunov(Ar,-Br@Br.T),S1))
            check("continuous retained observability",np.allclose(solve_continuous_lyapunov(Ar.T,-Cr.T@Cr),S1))
        for w in ([0,.2,1.1,2.4,3.14] if disc else [0,.5,2,5,20]):
            z=np.exp(1j*w) if disc else 1j*w
            orig=tf(A,B,C,z);new=tf(Ar,Br,Cr,z)
            check("similarity transfer invariance",np.allclose(orig,tf(Ab,Bb,Cb,z)))
            check("frequency error",norm(orig-new)<=2*sum(s[r:])+1e-8)
        if disc:
            x=np.zeros(n);xr=np.zeros(r);en=0;ey=0
            for k in range(100):
                u=rng.normal(size=n)
                en+=u@u;y=Cb@x-Cr@xr;ey+=y@y
                x=Ab@x+Bb@u;xr=Ar@xr+Br@u
            check("discrete energy error",ey<=4*sum(s[r:])**2*en+1e-9)
# One-block continuous energy identity by independent integration.
for _ in range(80):
    n=int(rng.integers(2,5))
    J=rng.normal(size=(n,n));A=-np.diag(rng.uniform(.8,2,size=n))+.2*(J-J.T)
    B=np.eye(n)+.2*rng.normal(size=(n,n));C=np.eye(n)+.2*rng.normal(size=(n,n))
    A,B,C,s,*_=align(A,B,C)
    r=n-1;Ar=A[:r,:r];Br=B[:r];Cr=C[:,:r]
    v=rng.normal(size=n);w=rng.normal(size=n)
    def rhs(t,state):
        x=state[:n];xr=state[n:n+r];u=v*np.sin(t)+w*np.cos(2*t)
        e=C@x-Cr@xr
        return np.r_[A@x+B@u,Ar@xr+Br@u,u@u,e@e]
    sol=solve_ivp(rhs,[0,8],np.zeros(n+r+2),rtol=5e-8,atol=1e-10)
    x=sol.y[:n,-1];xr=sol.y[n:n+r,-1];en,ee=sol.y[-2:,-1]
    xm=np.r_[x[:r]-xr,x[r:]];xp=np.r_[x[:r]+xr,x[r:]]
    storage=np.sum(s*xm*xm)+s[-1]**2*np.sum(xp*xp/s)
    check("one group storage cancellation",storage+ee<=4*s[-1]**2*en+1e-6)
# Repeated singular values: independent diagonal MIMO exactly balanced.
for disc in (False,True):
    A=np.diag([.25,.4,.6]) if disc else -np.diag([1.,2.,3.])
    s=np.array([2.,.4,.4]);b=np.sqrt(s*(1-np.diag(A)**2)) if disc else np.sqrt(-2*np.diag(A)*s)
    B=C=np.diag(b);r=1;Ar=A[:r,:r];Br=B[:r];Cr=C[:,:r]
    for w in np.linspace(0,3,101):
        z=np.exp(1j*w) if disc else 1j*w
        check("repeated block refined error",norm(tf(A,B,C,z)-tf(Ar,Br,Cr,z))<=.8+1e-10)
# Chapter's SISO example, analytic exact error.
A=-np.diag([1.,2.]);B=np.array([[1.],[1.]]);C=B.T
Ab,Bb,Cb,s,*_=align(A,B,C);Ar=Ab[:1,:1];Br=Bb[:1];Cr=Cb[:,:1]
check("example singular values",np.allclose(s,[(9+np.sqrt(73))/24,(9-np.sqrt(73))/24]))
check("example DC equality",np.isclose(norm(tf(A,B,C,0)-tf(Ar,Br,Cr,0)),2*s[1]))
a=-Ar[0,0];b=(Cr@Br)[0,0]
for w in np.linspace(0,5,201):
    e=norm(tf(A,B,C,1j*w)-tf(Ar,Br,Cr,1j*w))
    formula=np.sqrt((3*a-2*b-(2-b)*w*w)**2+((2*a+3-3*b)*w)**2)/np.sqrt(((2-w*w)**2+9*w*w)*(a*a+w*w))
    check("plot formula",np.isclose(e,formula) and e<=2*s[1]+1e-12)
# Independent discrete finite Hankel matrix singular values converge to infinite gramian values.
for _ in range(30):
    n=3;A=np.diag(rng.uniform(.15,.55,size=n));B=rng.normal(size=(n,2));C=rng.normal(size=(2,n))
    _,_,_,s,*_=align(A,B,C,True)
    N=20
    h=[C@np.linalg.matrix_power(A,k)@B for k in range(2*N-1)]
    H=np.block([[h[i+j] for j in range(N)] for i in range(N)])
    top=np.linalg.svd(H,compute_uv=False)
    check("finite Hankel SVD",np.allclose(top[:n],s,rtol=1e-6,atol=1e-8) and top[n]<1e-10)
for k,v in counts.items():print(k,v)
print("PASS",sum(counts.values()),"individual assertions")
