"""TS-23: niezależna weryfikacja ISS, pasywności i nierówności KYP."""
from collections import Counter
import math
import numpy as np
from scipy.linalg import solve_continuous_lyapunov
from scipy.integrate import solve_ivp

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
def psd(n,shift=0):
    X=rng.normal(size=(n,n));return X.T@X+shift*np.eye(n)
# ISS liniowy: niezależna stabilna macierz, równanie Lapunowa
# i sprawdzenie punktowego oszacowania.
for _ in range(160):
    n=int(rng.integers(1,5));m=int(rng.integers(1,4))
    A=rng.normal(size=(n,n))*.35
    A-=np.eye(n)*(max(np.linalg.eigvals(A).real)+.4)
    B=rng.normal(size=(n,m))
    P=solve_continuous_lyapunov(A.T,-np.eye(n))
    check("ISS Lyapunov positive",np.linalg.eigvalsh(P).min()>0)
    check("ISS Lyapunov identity",np.linalg.norm(A.T@P+P@A+np.eye(n))<1e-8)
    for _ in range(5):
        x=rng.normal(size=n);u=rng.normal(size=m)
        derivative=2*x@P@(A@x+B@u)
        bound=-.5*np.linalg.norm(x)**2+2*np.linalg.norm(P@B,2)**2*np.linalg.norm(u)**2
        check("ISS linear derivative bound",derivative<=bound+1e-9)
# Nieliniowe ISS: bezpośrednia całka równania i jawna bariera
# na podstawie V=x²/2, a(V)=V/2 (uproszczone oszacowanie).
for _ in range(120):
    x0=float(rng.uniform(-3,3));M=float(rng.uniform(.05,2));T=float(rng.uniform(.3,4));w=float(rng.uniform(.1,5))
    u=lambda t:M*np.sin(w*t)
    sol=solve_ivp(lambda t,x:-x-x**3+u(t),[0,T],[x0],dense_output=True,rtol=1e-10,atol=1e-11)
    times=np.linspace(0,T,101);x=sol.sol(times)[0];V=x*x/2
    # derivative V <= -V+.5 M², so whenever V>M²,
    # derivative <= -.5 V; upper barrier max(exp(-t/2)V0,M²).
    upper=np.maximum(.5*x0*x0*np.exp(-.5*times),M*M)
    check("ISS nonlinear scalar threshold",np.max(V-upper)<1e-8)
    check("ISS nonlinear bounded state",np.max(abs(x))<=max(abs(x0),np.sqrt(2)*M)+1e-9)
# Envelope u bounded by M using arbitrary stepwise inputs, exact propagator.
for _ in range(180):
    x0=2.;M=.5;N=10;h=float(rng.uniform(.05,.5));x=x0
    feasible=True
    for j in range(N):
        u=float(rng.uniform(-M,M));x=x*np.exp(-h)+u*(1-np.exp(-h));t=(j+1)*h
        lo=x0*np.exp(-t)-M*(1-np.exp(-t));hi=x0*np.exp(-t)+M*(1-np.exp(-t))
        feasible=feasible and lo-1e-12<=x<=hi+1e-12
    check("ISS envelope arbitrary input",feasible)
# Przypadek ciągłego KYP: tworzymy pasywny układ z zadanej
# dodatniej formy magazynowania, porównujemy bezpośrednio
# pochodną energii oraz formę blokową i warunek dodatniej Re.
for _ in range(150):
    n=int(rng.integers(1,4));m=int(rng.integers(1,3))
    P=psd(n,.5);Q=psd(n,.4);J=rng.normal(size=(n,n));J=J-J.T
    A=np.linalg.solve(P,-Q+J);B=rng.normal(size=(n,m));C=B.T@P
    D0=psd(m)*.3;Jm=rng.normal(size=(m,m));D=D0+.2*(Jm-Jm.T)
    K=np.block([[A.T@P+P@A,P@B-C.T],[B.T@P-C,-(D+D.T)]])
    check("KYP continuous semidefinite",np.linalg.eigvalsh(K).max()<1e-9)
    check("KYP stable realization",np.max(np.linalg.eigvals(A).real)<0)
    for _ in range(3):
        x=rng.normal(size=n);u=rng.normal(size=m);y=C@x+D@u
        vec=np.r_[x,u];diff=x@P@(A@x+B@u)-u@y
        check("KYP direct vs block",abs(2*diff-vec@K@vec)<1e-9)
        check("KYP dissipation",diff<=1e-9)
    for omega in [0.,.5,2.,10.]:
        G=D+C@np.linalg.solve(1j*omega*np.eye(n)-A,B)
        check("positive-real frequency necessity",np.linalg.eigvalsh(G+G.conj().T).min()>-1e-9)
# Dyskretna postać: A kontrakcja i górna postać KYP
# z P=I, C=B^T A oraz D=B^T B/2+D0.
for _ in range(150):
    n=int(rng.integers(1,4));m=int(rng.integers(1,3))
    A=rng.normal(size=(n,n));A*=.8/(1+np.linalg.norm(A,2))
    B=rng.normal(size=(n,m));C=B.T@A;D=.5*(B.T@B)+psd(m)*.2
    P=np.eye(n)
    M=np.block([[A.T@A-P,A.T@B-C.T],[B.T@A-C,B.T@B-(D+D.T)]])
    check("KYP discrete semidefinite",np.linalg.eigvalsh(M).max()<1e-9)
    x=rng.normal(size=n); u=rng.normal(size=m);xnext=A@x+B@u;y=C@x+D@u
    diff=.5*(xnext@xnext-x@x)-u@y
    check("KYP discrete direct block",abs(2*diff-np.r_[x,u]@M@np.r_[x,u])<1e-9)
    check("KYP discrete dissipation",diff<=1e-9)
# Pasywne sprzężenie: niezależny bilans mocy algebraicznie.
for _ in range(180):
    m=int(rng.integers(1,5));e1,e2,y1,y2=[rng.normal(size=m) for _ in range(4)]
    u1=e1-y2;u2=e2+y1
    check("passive interconnection cancellation",abs(u1@y1+u2@y2-e1@y1-e2@y2)<1e-10)
# Oscylator tłumiony: całkujemy jednocześnie stan, moc
# i normy L2, porównujemy z niezależnym bilansem energii.
for _ in range(120):
    k=float(rng.uniform(.1,4));d=float(rng.uniform(.2,3));T=float(rng.uniform(.5,4))
    x0=rng.normal(size=2);amp=float(rng.uniform(.1,2));freq=float(rng.uniform(.1,4))
    u=lambda t:amp*math.sin(freq*t)
    def rhs(t,X):
        x,v=X[:2];ut=u(t)
        return [v,-k*x-d*v+ut,ut*v-d*v*v,v*v,ut*ut]
    sol=solve_ivp(rhs,[0,T],np.r_[x0,0.,0.,0.],rtol=1e-10,atol=1e-11)
    xf,vf,work,yl2,ul2=sol.y[:,-1];energy=.5*(k*xf*xf+vf*vf);energy0=.5*(k*x0[0]**2+x0[1]**2)
    check("oscillator energy identity",abs(energy-energy0-work)<1e-8)
    check("passivity output L2 bound",yl2<=ul2/d**2+2*energy0/d+1e-8)
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
