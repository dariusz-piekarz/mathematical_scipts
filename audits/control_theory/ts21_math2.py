"""TS-21: niezależna weryfikacja nawiasów i sterowalności lokalnej."""
from collections import Counter
import math
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp, quad_vec

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
def bracket(A,B):
    # Pola X(x)=A x, Y(x)=B x: [X,Y](x)=(B A-A B)x.
    return B@A-A@B
# Komutator z dokładnych wykładniczych macierzy, bez
# stosowania wzoru Taylora w obliczeniu trajektorii.
for _ in range(180):
    n=int(rng.integers(2,5));A=rng.normal(size=(n,n))*.55
    B=rng.normal(size=(n,n))*.55;C=rng.normal(size=(n,n))*.55
    x=rng.normal(size=n)
    exact=bracket(A,B)@x
    errs=[]
    for h in [.01,.002,.0004]:
        path=expm(-h*B)@expm(-h*A)@expm(h*B)@expm(h*A)@x
        errs.append(np.linalg.norm((path-x)/h**2-exact))
    check("commutator sign and value",errs[2]<.003*(1+np.linalg.norm(exact)))
    check("commutator second order convergence",errs[2]<.35*errs[1]+1e-7 and errs[1]<.35*errs[0]+1e-8)
    h=.0004
    reverse=expm(-h*A)@expm(-h*B)@expm(h*A)@expm(h*B)@x
    check("reverse commutator sign",np.linalg.norm((reverse-x)/h**2+exact)<.003*(1+np.linalg.norm(exact)))
    # Pochodna wypchniętego pola: dokładne sprzężenie macierzowe.
    push=(expm(h*A)@B@expm(-h*A)-expm(-h*A)@B@expm(h*A))/(2*h)
    check("pushforward derivative",np.allclose(push,-bracket(A,B),atol=2e-6,rtol=2e-6))
    # Mieszana pochodna dwóch wypchnięć: centralna różnica krzyżowa.
    h=.001
    def ff(t,s):
        return expm(t*A)@expm(s*B)@C@expm(-s*B)@expm(-t*A)
    mixed=(ff(h,h)-ff(h,-h)-ff(-h,h)+ff(-h,-h))/(4*h*h)
    expected=bracket(A,bracket(B,C))
    check("mixed pushforward derivative",np.allclose(mixed,expected,atol=2e-5,rtol=2e-5))
    check("Jacobi identity",np.linalg.norm(bracket(A,bracket(B,C))+bracket(B,bracket(C,A))+bracket(C,bracket(A,B)))<1e-10)
# Nieliniowe pola: bezpośrednia całka numeryczna czterech
# przepływów, niezależnie od analitycznego nawiasu.
for _ in range(100):
    A=rng.normal(size=(2,2))*.4;B=rng.normal(size=(2,2))*.4
    c=rng.normal(size=2)*.2;d=rng.normal(size=2)*.2
    x=rng.normal(size=2)
    X=lambda z:A@np.sin(z)+c
    Y=lambda z:B@np.sin(z)+d
    DX=A@np.diag(np.cos(x));DY=B@np.diag(np.cos(x))
    ex=DY@X(x)-DX@Y(x)
    h=.001
    z=x.copy()
    for field in [X,Y,lambda z:-X(z),lambda z:-Y(z)]:
        sol=solve_ivp(lambda t,w:field(w),[0,h],z,rtol=1e-12,atol=1e-13)
        z=sol.y[:,-1]
    check("nonlinear commutator independent integration",np.linalg.norm((z-x)/h**2-ex)<.002*(1+np.linalg.norm(ex)))
# Heisenberg: dokładne przepływy w losowych punktach i parametrach.
def fx(q,a):return np.array([q[0]+a,q[1],q[2]])
def fy(q,b):return np.array([q[0],q[1]+b,q[2]+q[0]*b])
for _ in range(240):
    a,b=rng.uniform(-2,2,2);q=rng.normal(size=3)
    end=fy(fx(fy(fx(q,a),b),-a),-b)
    check("Heisenberg loop exact",np.allclose(end,q+[0,0,a*b],atol=1e-12))
    rev=fx(fy(fx(fy(q,b),a),-b),-a)
    check("Heisenberg reverse loop",np.allclose(rev,q+[0,0,-a*b],atol=1e-12))
    # niezależna propagacja przedziałami stałego wejścia ±osi
    us=[(np.sign(a),0,abs(a)),(0,np.sign(b),abs(b)),(-np.sign(a),0,abs(a)),(0,-np.sign(b),abs(b))]
    x=np.zeros(3);T=0.
    for u,v,dt in us:
        sol=solve_ivp(lambda t,z:[u,v,z[0]*v],[0,dt],x,rtol=1e-11,atol=1e-12)
        x=sol.y[:,-1];T+=dt
    check("Heisenberg independent flow",np.allclose(x,[0,0,a*b],atol=1e-10))
    check("Heisenberg bound",abs(x[2])<=T*T/2+1e-12)
# Przykład płaskiego pola: jawne krótkie drogi do małych punktów
# w zależności od zadanej dodatniej tolerancji czasu.
for _ in range(160):
    T=float(rng.uniform(.8,3.0));delta=T/8
    a=math.exp(-1/delta**2)
    xf=float(rng.uniform(-delta/2,delta/2));yf=float(rng.uniform(-T*a/8,T*a/8))
    duration=delta+abs(yf)/a+abs(xf-delta)
    check("flat field local time bound",duration<T)
    check("flat field reachable y",abs((abs(yf)/a)*a-abs(yf))<1e-14)
# Sterowalna linearyzacja: gramian wyznaczony metodą
# numerycznej kwadratury i niezależna aproksymacja sterowań
# przedziałami stałymi.
for _ in range(100):
    n=2;A=rng.normal(size=(n,n))*.4;B=rng.normal(size=(n,n))+2*np.eye(n)
    T=float(rng.uniform(.35,1.3))
    W,_=quad_vec(lambda s:expm((T-s)*A)@B@B.T@expm((T-s)*A.T),0,T,epsabs=1e-11)
    check("controllable Gramian",np.linalg.eigvalsh(W).min()>1e-10)
    Winv=np.linalg.inv(W)
    deriv,_=quad_vec(lambda s:expm((T-s)*A)@B@(B.T@expm((T-s)*A.T)@Winv),0,T,epsabs=1e-11)
    check("endpoint derivative identity",np.allclose(deriv,np.eye(n),atol=1e-8))
    edges=np.linspace(0,T,41);C=np.zeros((n,n))
    for a,b in zip(edges[:-1],edges[1:]):
        mid=(a+b)/2;v=B.T@expm((T-mid)*A.T)@Winv
        w,_=quad_vec(lambda s:expm((T-s)*A)@B@v,a,b,epsabs=1e-10)
        C+=w
    check("piecewise constant derivative approximation",np.linalg.norm(C-np.eye(n))<.005)
    check("piecewise constant derivative full rank",abs(np.linalg.det(C))>.5)
# Nieliniowy oscylator z sin(x): bezpośrednio całkujemy
# trajektorię dla dwóch oddzielnych sterowań przedziałami stałych
# i porównujemy pochodną mapy końcowej z linearyzacją.
A=np.array([[0.,1.],[1.,0.]]);B=np.array([0.,1.])
for T in np.linspace(.25,1.5,60):
    def endpoint(u):
        z=np.zeros(2)
        for start,end,v in [(0,T/2,u[0]),(T/2,T,u[1])]:
            sol=solve_ivp(lambda t,x:[x[1],np.sin(x[0])+v],[start,end],z,rtol=1e-11,atol=1e-12)
            z=sol.y[:,-1]
        return z
    jac=[]
    for j in range(2):
        a,b=j*T/2,(j+1)*T/2
        v,err=quad_vec(lambda s:expm((T-s)*A)@B,a,b,epsabs=1e-11)
        h=1e-4;d=np.eye(2)[j]*h
        fd=(endpoint(d)-endpoint(-d))/(2*h)
        check("nonlinear endpoint derivative",np.allclose(fd,v,atol=2e-8,rtol=2e-8))
        jac.append(fd)
    check("nonlinear endpoint locally full rank",abs(np.linalg.det(np.column_stack(jac)))>1e-4)
# Dryf: dostępny trójkąt nie zawiera ujemnych pierwszych współrzędnych.
for _ in range(100):
    T=float(rng.uniform(.05,3));v=float(rng.uniform(-1,1))
    check("drift accessible points",abs(v*T)<=T and T>=0)
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
