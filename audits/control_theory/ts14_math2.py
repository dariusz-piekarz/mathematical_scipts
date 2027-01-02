"""TS-14: niezależna weryfikacja ZOH, kolizji widmowych i sprzężenia próbkowanego."""
from collections import Counter
import math
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov
from scipy.integrate import quad_vec, solve_ivp

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
def zoh(A,B,h):
    n,m=B.shape
    M=np.block([[A,B],[np.zeros((m,n)),np.zeros((m,m))]])
    E=expm(h*M)
    return E[:n,:n],E[:n,n:]
def ctr(A,B):
    return np.concatenate([np.linalg.matrix_power(A,k)@B for k in range(A.shape[0])],axis=1)
def obs(C,A):
    return np.concatenate([C@np.linalg.matrix_power(A,k) for k in range(A.shape[0])],axis=0)
def rank(M,tol=1e-8):
    return np.linalg.matrix_rank(M,tol=tol)
# Dokładny model: całka adaptacyjna niezależna od wykładniczej
# macierzy blokowej i rozwiązanie równania na pojedynczym kroku.
for _ in range(160):
    n=int(rng.integers(1,5)); m=int(rng.integers(1,4)); h=float(rng.uniform(.05,1.3))
    A=rng.normal(size=(n,n))*.5; B=rng.normal(size=(n,m))
    if rng.random()<.30:
        A[-1,:]=0. # macierz osobliwa
    Ah,Bh=zoh(A,B,h)
    exact,err=quad_vec(lambda t:expm(t*A)@B,0,h,epsabs=1e-11,epsrel=1e-11)
    check("block exponential Ah",np.allclose(Ah,expm(h*A),atol=2e-12,rtol=2e-12))
    check("block exponential Bh",np.allclose(Bh,exact,atol=2e-11,rtol=2e-11))
    check("identity A Bh",np.allclose(A@Bh,(Ah-np.eye(n))@B,atol=2e-11,rtol=2e-11))
    x0=rng.normal(size=n);u=rng.normal(size=m)
    sol=solve_ivp(lambda t,x:A@x+B@u,[0,h],x0,rtol=1e-10,atol=1e-11)
    check("independent continuous integration",np.allclose(sol.y[:,-1],Ah@x0+Bh@u,atol=1e-9,rtol=1e-9))
    r=float(rng.uniform(0,h))
    Ar,Br=zoh(A,B,r)
    Arest,Brest=zoh(A,B,h-r)
    check("inter-sample semigroup",np.allclose(Arest@(Ar@x0+Br@u)+Brest@u,Ah@x0+Bh@u,atol=1e-11,rtol=1e-11))
    if abs(np.linalg.det(A))>.02:
        check("inverse formula",np.allclose(np.linalg.solve(A,(Ah-np.eye(n))@B),Bh,atol=1e-10,rtol=1e-10))
# Jordan chains and simple real spectrum, plus sampling at nonexceptional h.
for _ in range(180):
    n=int(rng.integers(2,5)); h=float(rng.uniform(.35,1.2))
    eig=np.linspace(-2,1,n)
    A=np.diag(eig)
    if rng.random()<.5:
        A[1,1]=A[0,0];A[0,1]=1.
    B=rng.normal(size=(n,2)); C=rng.normal(size=(2,n))
    # create exact uncontrollable/unobservable examples occasionally by isolating last block.
    if rng.random()<.25 and n>2: B[-1,:]=0
    if rng.random()<.25 and n>2: C[:,-1]=0
    Ah,Bh=zoh(A,B,h)
    rc=rank(ctr(A,B));rs=rank(ctr(Ah,Bh))
    ro=rank(obs(C,A));rt=rank(obs(C,Ah))
    check("nonalias controllability",rc==rs)
    check("nonalias observability",ro==rt)
# Collision in oscillator for positive, negative, and exactly exceptional periods.
for omega in np.linspace(.4,4.,24):
    A=np.array([[0.,-omega],[omega,0.]])
    B=np.array([[1.],[0.]]);C=np.array([[1.,0.]])
    for angle in [0.2,0.9,np.pi/2,np.pi,1.5*np.pi,2*np.pi,2.4*np.pi,3*np.pi]:
        h=angle/omega; Ah,Bh=zoh(A,B,h)
        expect=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
        be=np.array([[np.sin(angle)],[1-np.cos(angle)]])/omega
        check("oscillator Ah",np.allclose(Ah,expect,atol=1e-11))
        check("oscillator Bh",np.allclose(Bh,be,atol=1e-11))
        check("oscillator determinant",abs(np.linalg.det(ctr(Ah,Bh))-np.linalg.norm(Bh)**2*np.sin(angle))<1e-10)
        nonexception=abs(np.sin(angle))>1e-10
        check("oscillator sampled controllability",(rank(ctr(Ah,Bh))==2)==nonexception)
        check("oscillator sampled observability",(rank(obs(C,Ah))==2)==nonexception)
    Ah,Bh=zoh(A,np.eye(2),np.pi/omega)
    check("collision not necessarily controllability loss",rank(Bh)==2)
    check("collision not necessarily observability loss",rank(obs(np.eye(2),Ah))==2)
# Exact left-space condition in a complex scalar with input cancelled over a full period.
Ac=np.array([[2j*np.pi]]);Bc=np.array([[1.]])
Ah,Bh=zoh(Ac,Bc,1.)
check("f_h cancellation",abs(Bh[0,0])<1e-10 and abs(Ah[0,0]-1)<1e-10)
# Aliasing: identical sampled values, not identical halfway.
for _ in range(100):
    h=float(rng.uniform(.2,2));w=float(rng.uniform(-5,5));j=int(rng.integers(-5,6))
    t=h*np.arange(20)
    check("complex alias samples",np.allclose(np.exp(1j*w*t),np.exp(1j*(w+2*np.pi*j/h)*t),atol=2e-12))
# Sampling feedback and Lyapunov form; independent spectral checks.
for _ in range(160):
    a=float(rng.uniform(.15,4)); b=float(rng.uniform(.2,3));q=float(rng.uniform(.2,4));k=(1+q)*a/b
    hs=math.log1p(2/q)/a
    A=np.array([[a]]);B=np.array([[b]])
    for fraction in [.25,.75,1,1.25]:
        h=fraction*hs;Ah,Bh=zoh(A,B,h);M=(Ah-Bh*k)[0,0]
        if fraction==1:
            check("feedback boundary",abs(M+1)<1e-10)
        else:
            check("feedback scalar exact margin",(abs(M)<1)==(fraction<1))
# Operator-order comparisons, not only scalar: random matrix A with
# fixed small step sizes, compare to independent block exponentials.
for _ in range(100):
    n=int(rng.integers(1,4));m=int(rng.integers(1,3))
    A=rng.normal(size=(n,n));B=rng.normal(size=(n,m))
    def errors(h):
        I=np.eye(n);E,F=zoh(A,B,h)
        ae=I+h*A;be=h*B
        ai=np.linalg.inv(I-h*A);bi=h*ai@B
        at=np.linalg.solve(I-h*A/2,I+h*A/2);bt=h*np.linalg.solve(I-h*A/2,B)
        return np.array([np.linalg.norm(ae-E)+np.linalg.norm(be-F),
                         np.linalg.norm(ai-E)+np.linalg.norm(bi-F),
                         np.linalg.norm(at-E)+np.linalg.norm(bt-F)])
    large=errors(.01);small=errors(.005)
    check("explicit Euler local order",small[0]<.3*large[0]+1e-13)
    check("implicit Euler local order",small[1]<.3*large[1]+1e-13)
    check("trapezoid local order",small[2]<.16*large[2]+1e-13)
# Lyapunov argument for genuinely matrix feedback.
for _ in range(60):
    n=3; A=rng.normal(size=(n,n));B=np.eye(n)
    H=-np.eye(n)+.1*rng.normal(size=(n,n));K=A-H
    P=solve_continuous_lyapunov(H.T,-np.eye(n))
    check("continuous Lyapunov positive",np.linalg.eigvalsh(P).min()>0)
    h=.005; Ah,Bh=zoh(A,B,h);M=Ah-Bh@K
    check("sampled feedback Lyapunov negative",np.linalg.eigvalsh(M.T@P@M-P).max()<0)
    check("sampled feedback Schur",max(abs(np.linalg.eigvals(M)))<1)
# Koszt ZOH: całkowanie macierzy rozszerzonego układu
# i niezależne całkowanie skalarnej trajektorii.
for _ in range(120):
    n=int(rng.integers(1,4));m=int(rng.integers(1,3));h=float(rng.uniform(.05,1.2))
    A=rng.normal(size=(n,n))*.5;B=rng.normal(size=(n,m))
    Q0=rng.normal(size=(n,n));Q=Q0.T@Q0
    R0=rng.normal(size=(m,m));R=R0.T@R0+np.eye(m)
    M=np.block([[A,B],[np.zeros((m,n)),np.zeros((m,m))]])
    W=np.block([[Q,np.zeros((n,m))],[np.zeros((m,n)),R]])
    Wh,err=quad_vec(lambda t:expm(t*M).T@W@expm(t*M),0,h,epsabs=1e-10)
    Qh=Wh[:n,:n]; Nh=Wh[:n,n:];Rh=Wh[n:,n:]
    x=rng.normal(size=n);u=rng.normal(size=m)
    sol=solve_ivp(lambda t,z:np.r_[A@z[:n]+B@u,z[:n]@Q@z[:n]+u@R@u],
                  [0,h],np.r_[x,0.],rtol=1e-10,atol=1e-11)
    value=x@Qh@x+2*x@Nh@u+u@Rh@u
    check("ZOH exact integrated cost",abs(sol.y[-1,-1]-value)<1e-8*(1+abs(value)))
    check("ZOH cost symmetric",np.allclose(Wh,Wh.T,atol=1e-10))
    check("ZOH cost semidefinite",np.linalg.eigvalsh(Wh).min()>-1e-9)
    check("ZOH input cost coercive",np.linalg.eigvalsh(Rh-h*R).min()>-1e-9 and np.linalg.eigvalsh(Rh).min()>0)
    K=np.linalg.solve(Rh,Nh.T);v=u+K@x;Qnew=Qh-Nh@K
    check("ZOH square completion",abs(value-(x@Qnew@x+v@Rh@v))<1e-9*(1+abs(value)))
    check("ZOH Schur complement",np.linalg.eigvalsh(Qnew).min()>-1e-9)
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
