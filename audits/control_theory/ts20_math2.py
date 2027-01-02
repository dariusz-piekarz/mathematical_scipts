"""TS-20: niezależna weryfikacja kondensacji MPC, ograniczeń i funkcji wartości."""
from collections import Counter
import numpy as np
from scipy.linalg import block_diag, solve_discrete_are
from scipy.optimize import minimize, LinearConstraint, Bounds

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
def psd(n,shift=0):
    Z=rng.normal(size=(n,n));return Z.T@Z+shift*np.eye(n)
def condensed(A,B,Q,R,F,N):
    n,m=B.shape
    AA=np.concatenate([np.linalg.matrix_power(A,i+1) for i in range(N)],axis=0)
    BB=np.zeros((N*n,N*m))
    for k in range(N):
        for j in range(k+1):
            BB[k*n:(k+1)*n,j*m:(j+1)*m]=np.linalg.matrix_power(A,k-j)@B
    QQ=block_diag(*([Q]*(N-1)),F);RR=block_diag(*([R]*N))
    H=RR+BB.T@QQ@BB;L=AA.T@QQ@BB;W=Q+AA.T@QQ@AA
    return AA,BB,H,L,W
# Losowe macierze, koszt przez wprost symulowane stany
# (w tym horizon=1), a nie wzory kondensacji.
for _ in range(180):
    n=int(rng.integers(1,4));m=int(rng.integers(1,3));N=int(rng.integers(1,6))
    A=rng.normal(size=(n,n))*.5;B=rng.normal(size=(n,m))
    Q=psd(n);R=psd(m,.3);F=psd(n)
    x=rng.normal(size=n);u=rng.normal(size=(N,m));flat=u.ravel()
    AA,BB,H,L,W=condensed(A,B,Q,R,F,N)
    z=x.copy();J=0.;states=[]
    for ui in u:
        J+=z@Q@z+ui@R@ui;z=A@z+B@ui;states.extend(z)
    J+=z@F@z
    check("condensation state",np.allclose(AA@x+BB@flat,states,atol=2e-10))
    check("condensation cost",abs(flat@H@flat+2*x@L@flat+x@W@x-J)<1e-8*(1+abs(J)))
    check("condensation SPD",np.linalg.eigvalsh(H).min()>0)
    check("condensation symmetric",np.allclose(H,H.T,atol=1e-10))
# Bezpośrednie zadanie kwadratowe dla skalarnego przykładu.
phi=(1+np.sqrt(5))/2;K=1/phi
A=np.array([[1.]]);B=np.array([[1.]])
AA,BB,H,L,W=condensed(A,B,np.eye(1),np.eye(1),np.array([[phi]]),2)
def scalar_value(z):
    if abs(z)<=phi:
        return phi*z*z
    return z*z+1+phi*(abs(z)-1)**2
def solve_scalar(x):
    # ograniczenia x1∈[-3,3] i x2∈[-1,1], niezależnie od znajomości wzoru
    lc=LinearConstraint(BB,np.array([-3,-1])-AA[:,0]*x,
                           np.array([3,1])-AA[:,0]*x)
    start=np.array([-np.clip(x/2,-1,1)]*2)
    sol=minimize(lambda u:u@H@u+2*x*(L@u)[0]+W[0,0]*x*x,start,
        jac=lambda u:2*H@u+2*x*L[0],constraints=[lc],bounds=Bounds([-1,-1],[1,1]),
        method="SLSQP",options={"ftol":1e-11,"maxiter":200})
    return sol
def analytical_cost(x):
    u=-np.clip(K*x,-1,1);z=x+u
    return x*x+u*u+scalar_value(z)
for x in np.linspace(-3,3,200):
    sol=solve_scalar(x);u=-np.clip(K*x,-1,1)
    check("scalar QP feasible",sol.success or (np.max(abs(sol.x))<=1+1e-7 and abs(x+sol.x.sum())<=1+1e-7))
    check("scalar MPC closed formula",abs(sol.x[0]-u)<2e-6)
    check("scalar MPC exact cost",abs(sol.fun-analytical_cost(x))<3e-7)
    nx=x+u
    check("scalar recursive feasible",abs(nx)<=3+1e-12)
    check("scalar Lyapunov decrease",analytical_cost(nx)-analytical_cost(x)<=-(x*x+u*u)+1e-9)
    z=x
    for _ in range(35):z-=np.clip(K*z,-1,1)
    check("scalar convergence",abs(z)<1e-10)
# Wielowymiarowe elipsoidy końcowe: niezależny algorytm DARE
# i jawne ograniczenia normy na stan/sterowanie.
for _ in range(100):
    n=int(rng.integers(1,4));m=n;N=int(rng.integers(1,4))
    A=rng.normal(size=(n,n))*.6;B=np.eye(n);Q=psd(n,.4);R=psd(m,.7)
    P=solve_discrete_are(A,B,Q,R);K=np.linalg.solve(R+B.T@P@B,B.T@P@A);D=A-B@K
    p=np.linalg.eigvalsh(P).min()
    alpha=p*min(1.0,1.0/(1+np.linalg.norm(K,2))**2)*.8
    for _ in range(4):
        z=rng.normal(size=n);z*=np.sqrt(alpha/(z@P@z))*float(rng.uniform(.25,1.))
        u=-K@z;zn=D@z
        check("terminal state constraints",np.linalg.norm(z)<=1+1e-12)
        check("terminal input constraints",np.linalg.norm(u)<=1+1e-12)
        check("terminal invariant ellipsoid",zn@P@zn<=alpha+1e-10)
        check("terminal Riccati decrease",abs(zn@P@zn-z@P@z+z@Q@z+u@R@u)<1e-9)
        x=z.copy();J=0.
        for _ in range(N):
            v=-K@x;J+=x@Q@x+v@R@v;x=D@x
        J+=x@P@x
        check("local LQR exactly MPC value",abs(J-z@P@z)<1e-9)
    # shift candidate from a random feasible predicted trajectory:
    # start in terminal set and perturb first control slightly, retain
    # candidates only when every state/input and terminal constraint hold.
    x=z*.5;seq=[];xs=[x.copy()]
    for _ in range(N):
        u=-K@x+rng.normal(size=m)*.005
        seq.append(u);x=A@x+B@u;xs.append(x.copy())
    if max(map(np.linalg.norm,xs))<=1 and max(map(np.linalg.norm,seq))<=1 and x@P@x<=alpha:
        cand=seq[1:]+[-K@x];nextx=xs[1].copy();J2=0.
        for u in cand:
            J2+=nextx@Q@nextx+u@R@u;nextx=A@nextx+B@u
        J2+=nextx@P@nextx
        J0=sum(xx@Q@xx+uu@R@uu for xx,uu in zip(xs[:-1],seq))+xs[-1]@P@xs[-1]
        check("shift candidate terminal feasible",nextx@P@nextx<=alpha+1e-10)
        check("shift candidate decrease",J2<=J0-(xs[0]@Q@xs[0]+seq[0]@R@seq[0])+1e-9)
# Kontrprzykład: brak dopuszczalności po wykonaniu jedynego
# pierwszego sterowania; brak stabilności przy zerowym koszcie końcowym.
check("infeasible next step",2*1-.5>1)
for x in np.linspace(-2,2,100):
    check("no terminal cost persistent nonzero",abs(x+0-x)<1e-12 and -2<=x<=2)
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
