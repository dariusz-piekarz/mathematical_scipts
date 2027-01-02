"""TS-04: reproducible supplemental checks; analytic proof remains authoritative."""
import collections
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov, solve_discrete_lyapunov
from numpy.polynomial.legendre import leggauss
import sympy as sp

rng=np.random.default_rng(2026122404)
checks=collections.Counter()
def check(name,condition):
    assert condition,name
    checks[name]+=1
def near(name,x,y,tol=2e-8):
    check(name,np.linalg.norm(x-y)<=tol*max(1,np.linalg.norm(x),np.linalg.norm(y)))
def adj(x): return x.conj().T
def blocks(A,B,C,N):
    K=np.hstack([np.linalg.matrix_power(A,k)@B for k in range(N)])
    O=np.vstack([C@np.linalg.matrix_power(A,k) for k in range(N)])
    return O,K
def cmat(*shape): return rng.normal(size=shape)+1j*rng.normal(size=shape)
def hblocks(H,N,shift=0):
    return np.block([[H[i+j+shift] for j in range(N)] for i in range(N)])

# Exact integer rank and finite realization, incl. zero and hidden modes.
for j in range(90):
    n=1+j%5; m=1+j%2; p=1+(j//2)%2; N=n+j%2
    A=sp.Matrix(rng.integers(-2,3,(n,n)).tolist())
    B=sp.Matrix(rng.integers(-1,2,(n,m)).tolist())
    C=sp.Matrix(rng.integers(-1,2,(p,n)).tolist())
    if j%9==0: B=sp.zeros(n,m)
    if j%9==1: C=sp.zeros(p,n)
    O=sp.Matrix.vstack(*[C*A**k for k in range(N)])
    K=sp.Matrix.hstack(*[A**k*B for k in range(N)])
    Mk=[C*A**k*B for k in range(2*N+3)]
    H=sp.Matrix.vstack(*[sp.Matrix.hstack(*Mk[i:i+N]) for i in range(N)])
    Hp=sp.Matrix.vstack(*[sp.Matrix.hstack(*Mk[i+1:i+N+1]) for i in range(N)])
    check('exact Hankel blocks',H==O*K and Hp==O*A*K)
    d=H.rank()
    # Independent nullspace of map restricted to reachable basis
    rb=K.columnspace()
    R=sp.Matrix.hstack(*rb) if rb else sp.zeros(n,0)
    check('exact quotient dimension',d==len(rb)-len((O*R).nullspace()))
    if d==0:
        check('zero case',all(h.is_zero_matrix for h in Mk))
        continue
    P,Q=H.rank_decomposition()
    # rank-sized factor versus Gram-based formula in source
    L=(P.T*P).inv()*P.T; Rr=Q.T*(Q*Q.T).inv()
    Ar=L*Hp*Rr; Br=Q[:,:m]; Cr=P[:p,:]
    check('exact factor inverses',L*P==sp.eye(d) and Q*Rr==sp.eye(d))
    for k,Hk in enumerate(Mk):
        check('exact recovered parameters',Cr*Ar**k*Br==Hk)
    check('exact minimal ranks',
          sp.Matrix.hstack(*[Ar**k*Br for k in range(d)]).rank()==d
          and sp.Matrix.vstack(*[Cr*Ar**k for k in range(d)]).rank()==d)

# Continuous and discrete complex Gramian identities, spectral balancing and least squares.
nodes,weights=leggauss(36)
for j in range(90):
    n=1+j%4; N=n+3; U=np.linalg.qr(cmat(n,n))[0]
    lam=-rng.uniform(.4,2,n)+1j*rng.uniform(-1,1,n)
    A=U@np.diag(lam)@adj(U)
    Ad=U@np.diag(np.exp(lam))@adj(U)
    B=cmat(n,n)+3*np.eye(n); C=cmat(n,n)+3*np.eye(n)
    v=cmat(n); z=cmat(n)
    T=rng.uniform(.25,2)
    times=T*(1+nodes)/2; w=T*weights/2
    Et=[expm(t*A) for t in times]
    W=sum(wi*adj(E)@adj(C)@C@E for wi,E in zip(w,Et))
    F=sum(wi*E@B@adj(B)@adj(E) for wi,E in zip(w,Et))
    # exact integrated exponentials in independently known eigenbasis
    D=np.conjugate(lam[:,None])+lam[None,:]
    Wo=U@((adj(U)@adj(C)@C@U)*np.expm1(T*D)/D)@adj(U)
    near('finite continuous gramian',W,Wo)
    near('finite continuous observation energy',np.array(v.conj()@W@v),np.array(sum(wi*np.linalg.norm(C@E@v)**2 for wi,E in zip(w,Et))))
    rhs=sum(wi*adj(E)@adj(C)@(C@E@v) for wi,E in zip(w,Et))
    near('continuous exact reconstruction',np.linalg.solve(W,rhs),v)
    eps=[cmat(n) for _ in Et]
    Y=[C@E@v+e for E,e in zip(Et,eps)]
    hat=np.linalg.solve(W,sum(wi*adj(E)@adj(C)@y for wi,E,y in zip(w,Et,Y)))
    def J(x): return sum(wi*np.linalg.norm(C@E@x-y)**2 for wi,E,y in zip(w,Et,Y))
    near('continuous least squares quadratic',np.array(J(z)-J(hat)),np.array((z-hat).conj()@W@(z-hat)))
    eig,ev=np.linalg.eigh(W)
    check('continuous LS bound',np.linalg.norm(hat-v)<=np.sqrt(sum(wi*np.linalg.norm(e)**2 for wi,e in zip(w,eps))/eig[0])+1e-10)
    es=ev[:,0]
    near('continuous bound sharp',np.array(sum(wi*np.linalg.norm(C@E@es)**2 for wi,E in zip(w,Et))),np.array(eig[0]))
    O,K=blocks(Ad,B,C,N)
    Wd=adj(O)@O
    near('discrete gramian',Wd,sum(adj(np.linalg.matrix_power(Ad,k))@adj(C)@C@np.linalg.matrix_power(Ad,k) for k in range(N)))
    Y=O@v+cmat(N*n)
    dsol=np.linalg.solve(Wd,adj(O)@Y)
    near('discrete least squares',dsol,np.linalg.lstsq(O,Y,rcond=None)[0])
    eig,ev=np.linalg.eigh(Wd)
    check('discrete LS bound',np.linalg.norm(dsol-v)<=np.linalg.norm(Y-O@v)/np.sqrt(eig[0])+1e-10)
    near('discrete bound sharp',np.array(np.linalg.norm(O@ev[:,0])**2),np.array(eig[0]))
    for AA,discrete in [(Ad,True),(A,False)]:
        if discrete:
            Wc=solve_discrete_lyapunov(AA,B@adj(B))
            Wo=solve_discrete_lyapunov(adj(AA),adj(C)@C)
            near('discrete infinite observation',Wo,sum(adj(np.linalg.matrix_power(AA,k))@adj(C)@C@np.linalg.matrix_power(AA,k) for k in range(70)))
            near('Stein reach',Wc-AA@Wc@adj(AA),B@adj(B))
            near('Stein obs',Wo-adj(AA)@Wo@AA,adj(C)@C)
        else:
            Wc=solve_continuous_lyapunov(AA,-B@adj(B))
            Wo=solve_continuous_lyapunov(adj(AA),-adj(C)@C)
            near('continuous infinite observation',Wo,U@(-(adj(U)@adj(C)@C@U)/D)@adj(U))
            near('continuous Lyapunov reach',AA@Wc+Wc@adj(AA),-B@adj(B))
            near('continuous Lyapunov obs',adj(AA)@Wo+Wo@AA,-adj(C)@C)
        eig,E=np.linalg.eigh(Wc); L=(E*np.sqrt(eig))@adj(E)
        eig,E=np.linalg.eigh(L@Wo@L); sigma=np.sqrt(eig)
        S=L@E@np.diag(1/np.sqrt(sigma)); Si=np.linalg.inv(S)
        near('balanced reach',Si@Wc@adj(Si),np.diag(sigma))
        near('balanced obs',adj(S)@Wo@S,np.diag(sigma))
        near('Hankel squared spectrum',np.sort(np.linalg.eigvals(Wc@Wo).real),eig)
        Apr=Si@AA@S; Bpr=Si@B; Cpr=C@S
        for k in range(3):
            near('similarity preserves parameters',Cpr@np.linalg.matrix_power(Apr,k)@Bpr,C@np.linalg.matrix_power(AA,k)@B)

# Exact pedagogical formulas
t=sp.symbols('t',positive=True)
W=sp.Matrix([[t,t**2/2],[t**2/2,t**3/3]])
check('nilpotent observation determinant',sp.simplify(W.det()-t**4/12)==0)
H=sp.Matrix([[2,3],[3,5]]); Hp=sp.Matrix([[3,5],[5,9]])
A=H.inv()*Hp
for k in range(15):
    check('four datum example',(H[:1,:]*A**k*sp.Matrix([1,0]))[0]==1+2**k)
for k,v in sorted(checks.items()): print(f'{k}: {v}')
print('PASS',sum(checks.values()),'individual assertions')
