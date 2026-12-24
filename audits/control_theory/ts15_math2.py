"""TS-15: niezależna weryfikacja geometrii osiągalności i rekurencji zbiorowych."""
from collections import Counter
import itertools
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.spatial import ConvexHull

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
# Dyskretna postać: wprost symulowane wierzchołki pudełka
# zamiast sumy potęg macierzy. Porównujemy podporę i LP.
for _ in range(120):
    n=2;m=int(rng.integers(1,3));N=int(rng.integers(1,5))
    A=rng.normal(size=(n,n))*.65;B=rng.normal(size=(n,m));x0=rng.normal(size=n)
    c=rng.normal(size=m)*.3; g=rng.uniform(.25,1.5,size=m)
    lo=c-g;hi=c+g
    vertices=[]
    for signs in itertools.product([-1,1],repeat=N*m):
        x=x0.copy()
        for u in np.array(signs).reshape(N,m):
            x=A@x+B@(c+g*u)
        vertices.append(x)
    V=np.array(vertices)
    M=np.concatenate([np.linalg.matrix_power(A,N-1-j)@B for j in range(N)],axis=1)
    center=np.linalg.matrix_power(A,N)@x0+M@np.tile(c,N)
    G=M*np.tile(g,N)
    formula_vertices=center+np.array(list(itertools.product([-1,1],repeat=N*m)))@G.T
    check("direct vertex propagation",np.allclose(V,formula_vertices,atol=2e-10))
    for _ in range(5):
        p=rng.normal(size=n)
        support=p@center+sum(abs(p@G))
        check("box support vs vertices",abs(support-max(V@p))<1e-10)
        opt=linprog(-(p@M),bounds=list(zip(np.tile(lo,N),np.tile(hi,N))),method="highs")
        check("box support LP",opt.success and abs(support-(p@np.linalg.matrix_power(A,N)@x0-opt.fun))<1e-8)
    if np.linalg.matrix_rank(G)==2:
        hull=ConvexHull(V)
        for _ in range(5):
            z=center+rng.normal(size=2)*2
            feasible=linprog(np.zeros(N*m),A_eq=G,b_eq=z-center,bounds=[(-1,1)]*(N*m),method="highs").success
            geometric=np.max(hull.equations[:,:2]@z+hull.equations[:,2])<=1e-9
            check("reachability LP vs hull",feasible==geometric)
# Podwójne całkowanie: jawne obrazy wierzchołków i niezależna otoczka.
A=np.array([[1.,1.],[0.,1.]]);B=np.array([.5,1.])
for N,expected in [(2,{(2.,2.),(1.,0.),(-2.,-2.),(-1.,0.)}),
                   (3,{(4.5,3.),(3.5,1.),(.5,-1.),(-4.5,-3.),(-3.5,-1.),(-.5,1.)})]:
    V=[]
    for signs in itertools.product([-1,1],repeat=N):
        x=np.zeros(2)
        for u in signs:x=A@x+B*u
        V.append(x)
    V=np.array(V); hull=ConvexHull(V)
    check("zonotope exact vertices",set(map(tuple,V[hull.vertices]))==expected)
    if N==2:check("parallelogram area",abs(hull.volume-4)<1e-10)
# Ciągły skalar: niezależna kwadratura funkcji wykładniczej.
for _ in range(150):
    a=float(rng.uniform(-4,4));T=float(rng.uniform(.05,3));x0=float(rng.uniform(-2,2))
    r=np.expm1(T*a)/a if a else T
    exact=quad(lambda s:np.exp((T-s)*a),0,T,epsabs=1e-10)[0]
    check("scalar radius",abs(r-exact)<1e-8*(1+r))
    for c in [-1,1,float(rng.uniform(-1,1))]:
        state=np.exp(a*T)*x0+c*exact
        check("scalar admissible point",np.exp(a*T)*x0-r-1e-10<=state<=np.exp(a*T)*x0+r+1e-10)
# Ciągły podwójny integrator: wartości skrajne z analitycznej granicy,
# niezależne całkowanie sterowania z jednym przełączeniem i LP siatkowe.
for v in np.linspace(-1,1,160):
    t=(1+v)/2
    hi=.25+v/2-v*v/4;lo=-.25+v/2+v*v/4
    bang=lambda s:1 if s<t else -1
    points=[t] if 0<t<1 else None
    check("bang integral v",abs(quad(bang,0,1,points=points)[0]-v)<1e-10)
    check("bang endpoint",abs(quad(lambda s:(1-s)*bang(s),0,1,points=points)[0]-hi)<1e-10)
    check("continuous vertical interval",hi>=lo-1e-12)
    # Pudełko sterowań stałych na 80 podprzedziałach:
    # rozwiązanie LP jest niezależnym przybliżeniem typu ZOH.
    N=80;edges=np.linspace(0,1,N+1);weights=np.diff(edges-(edges**2)/2)
    sol_hi=linprog(-weights,A_eq=np.full((1,N),1/N),b_eq=[v],bounds=[(-1,1)]*N,method="highs")
    sol_lo=linprog(weights,A_eq=np.full((1,N),1/N),b_eq=[v],bounds=[(-1,1)]*N,method="highs")
    check("continuous max numerical inner approximation",sol_hi.success and -sol_hi.fun<=hi+1e-9 and hi+sol_hi.fun<.0002)
    check("continuous min numerical inner approximation",sol_lo.success and sol_lo.fun>=lo-1e-9 and sol_lo.fun-lo<.0002)
# Funkcja podporowa ciągłego integratora: analityczna granica parabol
# niezależnie od całkowania modułu q(s).
for _ in range(180):
    p1,p2=rng.normal(size=2)
    val=lambda v:p1*((.25+v/2-v*v/4) if p1>=0 else (-.25+v/2+v*v/4))+p2*v
    candidates=[-1.,1.]
    if abs(p1)>1e-12:
        crit=(p1+2*p2)/abs(p1)
        if -1<=crit<=1:candidates.append(crit)
    geom=max(val(v) for v in candidates)
    s0=1+p2/p1 if abs(p1)>1e-12 else 10
    true=quad(lambda s:abs(p1*(1-s)+p2),0,1,points=[s0] if 0<s0<1 else None)[0]
    check("continuous support vs boundary",abs(geom-true)<1e-9)
# Ciągłe wsparcie dla losowych macierzy i pudełka:
# niezależne całkowanie stanu przy obserwowanym kierunku.
for _ in range(80):
    A=rng.normal(size=(2,2))*.4;B=rng.normal(size=(2,2));p=rng.normal(size=2)
    T=float(rng.uniform(.2,2));q=lambda s:B.T@expm((T-s)*A.T)@p
    support=quad(lambda s:np.sum(abs(q(s))),0,T,epsabs=1e-9)[0]
    # Podział i wybór znaków w środkach, całkowanie liniowego
    # efektu sterowania na każdym przedziale.
    N=80;ends=np.linspace(0,T,N+1)
    best=0.
    for a,b in zip(ends[:-1],ends[1:]):
        w=np.array([quad(lambda s:q(s)[j],a,b,epsabs=1e-10)[0] for j in range(2)])
        best+=np.abs(w).sum()
    check("measurable support dominates ZOH",best<=support+1e-7)
    check("support approximated by interval controls",support-best<.003*(1+support))
# Rekurencje w przód/wstecz dla niezależnych ograniczeń skalarnej trajektorii:
# porównanie przedziałów z rozwiązaniem dwóch problemów liniowych.
for _ in range(140):
    a=float(rng.uniform(-1.5,1.5));b=float(rng.uniform(.3,1.5));N=int(rng.integers(1,5))
    X=(-1.5,1.8);U=(-.8,.7);x0=float(rng.uniform(*X))
    lo,hi=x0,x0
    for _ in range(N):
        if lo>hi: break
        lo,hi=max(X[0],min(a*lo,a*hi)+b*U[0]),min(X[1],max(a*lo,a*hi)+b*U[1])
    # x_k=A^k*x0 + M_k u, wszystkie ograniczenia naraz.
    M=np.zeros((N,N));q=np.array([a**k*x0 for k in range(1,N+1)])
    for k in range(N):
        for j in range(k+1):M[k,j]=a**(k-j)*b
    Aub=np.r_[M,-M];bub=np.r_[np.full(N,X[1])-q,q-X[0]]
    mn=linprog(M[-1],A_ub=Aub,b_ub=bub,bounds=[U]*N,method="highs")
    mx=linprog(-M[-1],A_ub=Aub,b_ub=bub,bounds=[U]*N,method="highs")
    check("forward interval feasibility",mn.success==(lo<=hi))
    if mn.success:
        check("forward interval lower",abs(q[-1]+mn.fun-lo)<1e-8)
        check("forward interval upper",abs(q[-1]-mx.fun-hi)<1e-8)
    G=(-.2,.4);l,r=G
    for _ in range(N):
        if abs(a)<1e-12:break
        aa=(l-b*U[1])/a;bb=(r-b*U[0])/a
        l,r=max(X[0],min(aa,bb)),min(X[1],max(aa,bb))
    Atest=np.r_[Aub,M[-1][None,:],-M[-1][None,:]]
    btest=np.r_[bub,G[1]-q[-1],q[-1]-G[0]]
    feasible=linprog(np.zeros(N),A_ub=Atest,b_ub=btest,bounds=[U]*N,method="highs").success
    check("backward interval membership",feasible==(l-1e-8<=x0<=r+1e-8))
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
