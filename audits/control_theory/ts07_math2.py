"""Reproducible checks of generalized Riccati theorems (generic mathematical systems)."""
import collections
import numpy as np
from scipy.linalg import solve_discrete_are, solve_continuous_are, solve_discrete_lyapunov, solve_continuous_lyapunov, expm
from scipy.integrate import solve_ivp
rng=np.random.default_rng(2026122407); count=collections.Counter()
def check(name,condition):
    assert condition,name
    count[name]+=1
def near(name,x,y,tol=4e-7):
    check(name,np.linalg.norm(x-y)<=tol*max(1,np.linalg.norm(x),np.linalg.norm(y)))
def adj(x): return x.conj().T
def cmat(*shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
# Stabilizable, detectable, possibly singular Q and invisible stable states.
for j in range(110):
    d=1+j%3; h=j%3; n=d+h; m=d
    U=np.linalg.qr(cmat(n,n))[0]
    visible=rng.uniform(.25,1.4,d)+1j*rng.uniform(-.3,.3,d)
    hidden=-rng.uniform(.5,1.5,h)+1j*rng.uniform(-.3,.3,h)
    alpha=np.r_[visible,hidden]
    A=U@np.diag(alpha)@adj(U); Ad=U@np.diag(np.exp(alpha))@adj(U)
    B=U[:,:d]
    C=np.diag(rng.uniform(.4,2,d))@adj(U[:,:d])
    Cp=np.vstack([C,np.zeros((2,n))])
    Q=adj(C)@C;R=np.eye(m)
    near('rectangular cost factor',adj(Cp)@Cp,Q)
    x=cmat(n);u=cmat(m)
    O=np.vstack([C@np.linalg.matrix_power(Ad,k) for k in range(n)])
    check('unobservable dimension',np.linalg.matrix_rank(O,tol=1e-8)==d)
    for AA,dis in [(Ad,True),(A,False)]:
        if dis:
            p=solve_discrete_are(AA,B,Q,R)
            M=R+adj(B)@p@B;K=np.linalg.solve(M,adj(B)@p@AA)
            D=AA-B@K
            near('general DARE residual',p,Q+adj(AA)@p@AA-adj(AA)@p@B@K)
            near('general DARE energy',p-adj(D)@p@D,Q+adj(K)@R@K)
            check('general DARE spectral stability',max(abs(np.linalg.eigvals(D)))<1)
            P=np.zeros((n,n),complex)
            for k in range(100):
                Pnew=Q+adj(AA)@P@AA-adj(AA)@P@B@np.linalg.solve(R+adj(B)@P@B,adj(B)@P@AA)
                assert np.linalg.eigvalsh(Pnew-P).min()>-1e-7
                if k%10==0:check('DARE sampled monotonicity',np.linalg.eigvalsh(Pnew-P).min()>-1e-7)
                P=Pnew
                # Check every step internally but count a sampled subset separately below.
                if k==9: check('DARE finite positive',np.linalg.eigvalsh(P).min()>-1e-8)
            near('DARE limit',P,p)
            v=AA@x+B@u
            near('general DARE completion',np.asarray(adj(x)@Q@x+adj(u)@R@u+adj(v)@p@v-adj(x)@p@x),np.asarray(adj(u+K@x)@M@(u+K@x)))
            W=solve_discrete_lyapunov(adj(D),Q+adj(K)@R@K)
        else:
            p=solve_continuous_are(AA,B,Q,R);K=np.linalg.solve(R,adj(B)@p)
            D=AA-B@K
            near('general CARE residual',adj(AA)@p+p@AA-p@B@np.linalg.solve(R,adj(B)@p)+Q,np.zeros((n,n)))
            near('general CARE energy',adj(D)@p+p@D,-Q-adj(K)@R@K)
            check('general CARE spectral stability',np.linalg.eigvals(D).real.max()<0)
            G=B@adj(B)
            def fun(t,y):
                S=y.reshape(n,n);return (adj(A)@S+S@A-S@G@S+Q).ravel()
            # DRE with zero initial condition over a long but finite interval
            so=solve_ivp(fun,(0,15),np.zeros((n,n),complex).ravel(),rtol=2e-9,atol=2e-10,t_eval=[1,3,7,15])
            check('general CARE DRE exists',so.success)
            for a,b in zip(so.y.T[:-1],so.y.T[1:]):
                check('general CARE DRE monotone',np.linalg.eigvalsh((b-a).reshape(n,n)).min()>-1e-6)
            near('general CARE DRE limit',so.y[:,-1].reshape(n,n),p,1e-5)
            v=A@x+B@u
            near('general CARE completion',np.asarray(adj(x)@Q@x+adj(u)@R@u+2*np.real(adj(x)@p@v)),np.asarray(adj(u+K@x)@R@(u+K@x)))
            W=solve_continuous_lyapunov(adj(D),-Q-adj(K)@R@K)
        near('optimal cost Gramian',W,p)
        check('positive semidefinite solution',np.linalg.eigvalsh(p).min()>-1e-7)
        check('kernel equals unobservable rank',np.linalg.matrix_rank(p,tol=1e-7)==d)
        if h:
            near('invisible directions zero cost',p@U[:,d:],np.zeros((n,h)))
            near('zero optimizing input invisible states',K@U[:,d:],np.zeros((m,h)))
            # stable hidden eigenvalues remain unchanged
            near('hidden state closed loop',D@U[:,d:],AA@U[:,d:])
# zero cost state with stable A, no observations: exact solution zero.
for j in range(20):
    n=1+j%4;U=np.linalg.qr(cmat(n,n))[0]
    A=U@np.diag(-rng.uniform(.5,1.5,n))@adj(U)
    B=cmat(n,1);Q=np.zeros((n,n));R=np.eye(1)
    near('zero CARE',solve_continuous_are(A,B,Q,R),Q)
    near('zero DARE',solve_discrete_are(expm(A),B,Q,R),Q)
# scalar counterexamples and exact stabilizing examples
for Q, roots in [(4/5,[4,-1/5]),(0,[0,3])]:
    for p in roots:
        near('scalar DARE roots',np.asarray(p),np.asarray(Q+4*p/(1+p)))
        check('scalar DARE branch',(abs(2-2*p/(1+p))<1)==(p>0))
for Q,roots in [(3,[3,-1]),(0,[0,2])]:
    for p in roots:
        near('scalar CARE roots',np.asarray(2*p-p*p+Q),np.asarray(0.))
        check('scalar CARE branch',(1-p<0)==(p>0))
for t in np.linspace(0,4,50):
    e=np.exp(-4*t);s=3*(1-e)/(1+3*e)
    near('unstable scalar DRE derivative',np.asarray(48*e/(1+3*e)**2),np.asarray(2*s-s*s+3))
# Q singular, but full observability from coupling, hence P positive definite.
for j in range(50):
    a=float(rng.uniform(.25,1.3));b=float(rng.uniform(.3,1.0))
    A=np.array([[a,b],[0,-.8]])
    C=np.array([[1.,0.]]);Q=C.T@C;B=np.eye(2);R=np.eye(2)
    for AA,dis in [(A,False),(expm(A),True)]:
        check('coupled singular cost observable',np.linalg.matrix_rank(np.vstack([C,C@AA]))==2)
        P=solve_discrete_are(AA,B,Q,R) if dis else solve_continuous_are(AA,B,Q,R)
        check('coupled singular cost positive P',np.linalg.eigvalsh(P).min()>1e-8)
# Detectability estimates: scalar stable recursion with square summable forcing,
# and stable ODE with exponential forcing; compare direct evolution and tail bound.
for j in range(60):
    r=float(rng.uniform(.1,.8)); w=rng.normal(size=35)/(1+np.arange(35))**1.5
    x=0.
    for k in range(35):x=r*x+w[k]
    k=35; n0=20
    head=sum(r**(k-1-l)*w[l] for l in range(n0))
    tail=sum(r**(k-1-l)*w[l] for l in range(n0,k))
    near('discrete detectability split',np.asarray(x),np.asarray(head+tail))
    check('discrete detectability tail bound',abs(tail)<=np.linalg.norm(w[n0:])/np.sqrt(1-r*r)+1e-12)
    alpha=float(rng.uniform(.5,2)); T=8.; t0=3.
    beta=alpha+.5
    val=(np.exp(-beta*T)-np.exp(-alpha*T))/(alpha-beta)
    head=np.exp(-alpha*T)*np.expm1((alpha-beta)*t0)/(alpha-beta)
    tail=val-head
    bound=np.exp(-beta*t0)/np.sqrt(4*alpha*beta)
    check('continuous detectability tail bound',abs(tail)<=bound+1e-12)
for name,n in sorted(count.items()):print(f'{name}: {n}')
print('PASS',sum(count.values()),'individual assertions')
