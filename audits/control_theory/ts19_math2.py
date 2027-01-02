"""TS-19: niezależna weryfikacja Bellmana, HJB i przykładów."""
from collections import Counter
import itertools
import numpy as np
from scipy.integrate import quad, solve_ivp

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
# Skończone deterministyczne programowanie dynamiczne.
# Losowe macierze przejść na dyskretnej skończonej przestrzeni,
# niezależne pełne wyliczenie ciągów decyzji.
for _ in range(150):
    n=int(rng.integers(2,5));m=int(rng.integers(2,4));N=4
    f=rng.integers(0,n,size=(N,n,m))
    ell=rng.normal(size=(N,n,m));phi=rng.normal(size=n)
    V=[None]*(N+1);V[N]=phi
    for k in range(N-1,-1,-1):V[k]=np.min(ell[k]+V[k+1][f[k]],axis=1)
    for x0 in range(n):
        best=float("inf")
        for u in itertools.product(range(m),repeat=N):
            x=x0;J=0.
            for k,v in enumerate(u):
                J+=ell[k,x,v];x=f[k,x,v]
            best=min(best,J+phi[x])
        check("Bellman brute force",abs(best-V[0][x0])<1e-10)
        x=x0;J=0.
        for k in range(N):
            v=int(np.argmin(ell[k,x]+V[k+1][f[k,x]]))
            J+=ell[k,x,v];x=f[k,x,v]
        check("Bellman greedy trajectory",abs(J+phi[x]-V[0][x0])<1e-10)
# Jednokrokowy problem kwadratowy z ograniczonym sterowaniem:
# porównanie wzoru z niezależnym minimum przez gęstą siatkę.
for x in np.linspace(-4,4,240):
    u=np.clip(-x/2,-1,1);value=x*x/2 if abs(x)<=2 else 1+(abs(x)-1)**2
    check("one-step constrained value",abs(value-u*u-(x+u)**2)<1e-10)
    grid=np.linspace(-1,1,1001)
    check("one-step constrained optimality",np.min(grid**2+(x+grid)**2)>=value-1e-10)
# Gra z dyskontowaniem: porównujemy iterację wartości
# z dokładnym rozwiązaniem układu liniowego dla każdej
# możliwej polityki stacjonarnej.
for _ in range(100):
    n=3;m=3;beta=float(rng.uniform(.25,.85))
    f=rng.integers(0,n,size=(n,m));ell=rng.normal(size=(n,m))
    V=np.zeros(n)
    for j in range(240):V=np.min(ell+beta*V[f],axis=1)
    values=[]
    for policy in itertools.product(range(m),repeat=n):
        K=np.zeros((n,n));c=np.zeros(n)
        for i,u in enumerate(policy):
            K[i,f[i,u]]=1;c[i]=ell[i,u]
        values.append(np.linalg.solve(np.eye(n)-beta*K,c))
    ref=np.min(np.array(values),axis=0)
    check("discount all stationary policies",np.allclose(V,ref,atol=2e-9,rtol=2e-9))
    policy=np.argmin(ell+beta*V[f],axis=1)
    K=np.zeros((n,n));c=np.zeros(n)
    for i,u in enumerate(policy):K[i,f[i,u]]=1;c[i]=ell[i,u]
    check("discount optimal greedy policy",np.allclose(np.linalg.solve(np.eye(n)-beta*K,c),ref,atol=2e-9))
    a=rng.normal(size=n);b=rng.normal(size=n)
    Ta=np.min(ell+beta*a[f],axis=1);Tb=np.min(ell+beta*b[f],axis=1)
    check("Bellman contraction",np.max(abs(Ta-Tb))<=beta*np.max(abs(a-b))+1e-10)
# Ciągły przykład niegładki: dokładne przesunięcie stanu
# i niezależna optymalizacja po kolejnej chwili.
for _ in range(260):
    T=float(rng.uniform(.2,3));t=float(rng.uniform(0,T));tau=float(rng.uniform(t,T));x=float(rng.uniform(-4,4))
    V=lambda s,z:max(abs(z)-(T-s),0)
    dt=tau-t
    z=np.clip(0,x-dt,x+dt)
    check("continuous DPP nonsmooth exact",abs(V(t,x)-V(tau,z))<1e-10)
    # Niezależny rachunek kandydata z ciągłego zbioru osiągalnego.
    u=np.clip(-x/(T-t),-1,1)
    check("nonsmooth exact terminal cost",abs(abs(x+(T-t)*u)-V(t,x))<1e-10)
    if abs(abs(x)-(T-t))>1e-5:
        vt=1 if abs(x)>T-t else 0
        vx=np.sign(x) if abs(x)>T-t else 0
        check("HJB at smooth points",abs(-vt+abs(vx))<1e-12)
# W punktach załamania sprawdzamy wszystkie skalarne
# gradienty podpierające z wypukłego odcinka.
for p in np.linspace(0,1,201):
    check("viscosity right kink",-p+abs(p)==0)
    check("viscosity left kink",-p+abs(-p)==0)
# Gładki przykład z kosztem liniowym w stanie, b(t)=sin t.
# Porównanie wzoru HJB z niezależnym całkowaniem równania stanu
# wraz z kosztem i z dowolnymi odcinkami stałego sterowania.
for _ in range(120):
    T=float(rng.uniform(.2,2.4));t=float(rng.uniform(0,T));x=float(rng.uniform(-3,3));a=float(rng.uniform(-2,2))
    alpha=lambda s:a+np.cos(s)-np.cos(T)
    q=lambda p:-.5*p*p if abs(p)<=1 else .5-abs(p)
    u=lambda s:-np.clip(alpha(s),-1,1)
    formula=alpha(t)*x+quad(lambda s:q(alpha(s)),t,T,epsabs=1e-10)[0]
    def rhs(s,Y):
        v=u(s);return np.array([v,.5*v*v+np.sin(s)*Y[0]])
    sol=solve_ivp(rhs,[t,T],[x,0.],rtol=1e-10,atol=1e-11,max_step=.03)
    J=sol.y[1,-1]+a*sol.y[0,-1]
    check("HJB smooth cost direct integration",abs(J-formula)<3e-7*(1+abs(formula)))
    for _ in range(4):
        edges=np.linspace(t,T,9);state=x;cost=0.
        for l,r in zip(edges[:-1],edges[1:]):
            v=float(rng.uniform(-1,1))
            cost+=.5*v*v*(r-l)+quad(lambda s:np.sin(s)*(state+v*(s-l)),l,r)[0]
            state+=v*(r-l)
        cost+=a*state
        check("HJB verification random control",cost>=formula-1e-9)
    check("PMP maximum equals HJB argmin",abs(.5*u(t)**2+alpha(t)*u(t)-q(alpha(t)))<1e-12)
# Okresowość i oszacowanie Hamiltonianu w przykładzie
# f(x,u)=sin x+u, ell(x,u)=cos x+u², U=[-1,1].
for _ in range(160):
    x=float(rng.uniform(-np.pi,np.pi));y=x+float(rng.uniform(-.2,.2));p=float(rng.uniform(-5,5))
    v=np.clip(-p/2,-1,1)
    m=lambda z:np.cos(z)+v*v+p*(np.sin(z)+v)
    check("periodic Hamiltonian",abs(m(x+2*np.pi)-m(x))<1e-10)
    check("torus Hamiltonian Lipschitz",abs(m(x)-m(y))<=(1+abs(p))*abs(x-y)+1e-10)
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
