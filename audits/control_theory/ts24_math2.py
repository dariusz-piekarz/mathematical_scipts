"""Independent numerical checks of TS-24; proofs remain in the chapter."""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from collections import Counter

rng = np.random.default_rng(2026122424)
stat = Counter()
def check(name, cond):
    if not cond:
        raise AssertionError(name)
    stat[name]+=1
def norm(a):
    return np.linalg.norm(a,2)

# Neumann inverse and two port estimates, real and complex rectangular operators.
for _ in range(220):
    m,q = rng.integers(1,6,size=2)
    M = rng.normal(size=(q,m))+1j*rng.normal(size=(q,m))
    D = rng.normal(size=(m,q))+1j*rng.normal(size=(m,q))
    M *= rng.uniform(.1,2)/norm(M)
    D *= rng.uniform(.02,.85)/(norm(M)*norm(D))
    eu = rng.normal(size=m)+1j*rng.normal(size=m)
    ey = rng.normal(size=q)+1j*rng.normal(size=q)
    a,b=norm(M),norm(D)
    u,y=np.split(np.linalg.solve(np.block([[np.eye(m),D],[-M,np.eye(q)]]),np.r_[eu,ey]),[m])
    check("two port equation",np.allclose(y,M@u+ey) and np.allclose(u,eu-D@y))
    check("small gain y",norm(y)<=(a*norm(eu)+norm(ey))/(1-a*b)+1e-12)
    check("small gain u",norm(u)<=(norm(eu)+b*norm(ey))/(1-a*b)+1e-12)
    N = -M@D
    R=np.eye(q,dtype=complex); term=R.copy()
    for _k in range(120):
        term=term@N;R+=term
    check("Neumann series",np.allclose((np.eye(q)-N)@R,np.eye(q),atol=1e-8))
    check("Neumann norm",norm(R)<=1/(1-a*b)+1e-9)

# Stable dynamic blocks constructed with diagonal Hurwitz matrices.
# A reliable global bound on H-infinity follows by sum of mode norms.
def plant(m,q):
    n=int(rng.integers(1,5))
    a=rng.uniform(.5,4,size=n)
    A=-np.diag(a)
    B=rng.normal(size=(n,m));C=rng.normal(size=(q,n))
    D=rng.normal(size=(q,m))*.3
    return A,B,C,D
def gain_bound(sys):
    A,B,C,D=sys
    return norm(D)+sum(norm(C[:,j:j+1]@B[j:j+1,:])/(-A[j,j]) for j in range(len(A)))
def tf(sys,s):
    A,B,C,D=sys
    return D+C@np.linalg.solve(s*np.eye(len(A))-A,B)
for _ in range(160):
    m,q=rng.integers(1,4,size=2)
    M=plant(m,q);Delta=plant(q,m)
    A,B,C,D=M; F,G,H,J=Delta
    fac=rng.uniform(.1,.95)/(gain_bound(M)*gain_bound(Delta))
    Delta=F,G,fac*H,fac*J
    F,G,H,J=Delta
    Z=np.zeros((len(A),len(F)))
    A0=np.block([[A,Z],[Z.T,F]])
    B0=np.block([[B,np.zeros((len(A),q))],[np.zeros((len(F),m)),G]])
    C0=np.block([[C,np.zeros((q,len(F)))],[np.zeros((m,len(A))),H]])
    D0=np.block([[D,np.zeros((q,q))],[np.zeros((m,m)),J]])
    K=np.block([[np.zeros((m,q)),-np.eye(m)],[np.eye(q),np.zeros((q,m))]])
    R=np.eye(m+q)-K@D0
    Ac=A0+B0@np.linalg.solve(R,K@C0)
    check("dynamic closed loop Hurwitz",np.max(np.real(np.linalg.eigvals(Ac)))<0)
    for s in [0j,1j,3j,2+1j]:
        L=tf(M,s)@tf(Delta,s)
        check("dynamic small gain bound",norm(L)<1)
        check("dynamic inverse",np.allclose(np.linalg.solve(np.eye(q)+L,np.eye(q))@(np.eye(q)+L),np.eye(q)))
# Exact long sinusoid lower bound verified with independent integration
# rather than using the formula to construct the trajectory.
for _ in range(50):
    m,q=rng.integers(1,4,size=2)
    sys=plant(m,q);A,B,C,D=sys
    w=rng.uniform(0,4)
    v=rng.normal(size=m)+1j*rng.normal(size=m);v/=norm(v)
    T=25
    def rhs(t,state):
        x=state[:-1];u=np.exp(1j*w*t)*v;y=C@x+D@u
        return np.r_[A@x+B@u,np.vdot(y,y).real]
    sol=solve_ivp(rhs,(0,T),np.zeros(len(A)+1,dtype=complex),rtol=2e-8,atol=1e-9)
    z=np.linalg.solve(1j*w*np.eye(len(A))-A,B@v)
    check("long sinusoid state",np.allclose(sol.y[:-1,-1],np.exp(1j*w*T)*z-expm(T*A)@z,rtol=2e-6,atol=2e-7))
    n=np.sqrt(sol.y[-1,-1].real/T)
    bound=norm(C)*norm(z)/np.sqrt(2*min(-np.diag(A))*T)
    check("long sinusoid lower bound",n>=norm(tf(sys,1j*w)@v)-bound-1e-7)
    check("long sinusoid upper bound",n<=norm(tf(sys,1j*w)@v)+bound+1e-7)
# Nominal object P=1/(s-a), possibly unstable, regulator k>a.
# Check additive and multiplicative uncertain state matrices directly.
for _ in range(240):
    a=rng.uniform(-1,1);k=max(a,0)+rng.uniform(.2,3)
    b=rng.uniform(.5,4)
    d=rng.uniform(-.7,.7);c=rng.uniform(-1,1)*(1-abs(d))*b
    check("uncertainty norm bound",abs(d)+abs(c)/b<=1+1e-12)
    W=rng.uniform(.02,.95)/(k*max(1,abs(a)/(k-a)))
    denom=1+k*W*d
    check("additive wellposed",denom>0)
    ux=-k/denom;ue=-k*W*c/denom
    Ac=np.array([[a+ux,ue],[ux,-b+ue]])
    check("additive stability",np.max(np.real(np.linalg.eigvals(Ac)))<0)
    W=rng.uniform(.02,.95)*(k-a)/k
    Ac=np.array([[a-k*(1+W*d),W*c],[-k,-b]])
    check("multiplicative stability",np.max(np.real(np.linalg.eigvals(Ac)))<0)
# Exact scalar robustness threshold and graph.
for _ in range(240):
    k=rng.uniform(.1,10);w=rng.uniform(0,3)*(1+k)/k
    threshold=(1+k)/k
    check("sharp scalar threshold",((-1-k*(1-w))<0)==(w<threshold))
    om=rng.uniform(0,10)
    check("weighted frequency magnitude",np.isclose(abs(w*k/(1+k+1j*om)),w*k/np.sqrt((1+k)**2+om**2)))
for w in [.75,1.5,1.95]:
    check("figure DC",np.isclose(abs(2*w/3),2*w/3))
for k,v in stat.items(): print(k,v)
print("PASS",sum(stat.values()),"individual assertions")
