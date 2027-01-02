import numpy as np
from scipy.linalg import solve_sylvester,solve_continuous_lyapunov,expm
rng=np.random.default_rng(20261224)
def rankmod(a,p):
 a=a.copy()%p; i=0
 for j in range(a.shape[1]):
  pivot=next((k for k in range(i,a.shape[0]) if a[k,j]),None)
  if pivot is None:continue
  a[[i,pivot]]=a[[pivot,i]]
  a[i]=(a[i]*pow(int(a[i,j]),-1,p))%p
  for k in range(i+1,a.shape[0]): a[k]=(a[k]-a[k,j]*a[i])%p
  i+=1
  if i==a.shape[0]:break
 return i
counts={}; maxerr=0.
for p in (2,3,5,7,11):
 for a in range(1,6):
  for b in range(1,6):
   N=np.diag(np.ones(a-1,dtype=np.int64),1)
   M=np.diag(np.ones(b-1,dtype=np.int64),1)
   for lam,mu in ((0,0),(0,1),(1,0),(1,1)):
    A=N+lam*np.eye(a,dtype=int); B=M+mu*np.eye(b,dtype=int)
    K=np.kron(np.eye(b,dtype=int),A)-np.kron(B.T,np.eye(a,dtype=int))
    assert a*b-rankmod(K,p)==(min(a,b) if lam==mu else 0)
    counts['rank']=counts.get('rank',0)+1
    if lam==mu:continue
    for _ in range(3):
     C=rng.integers(0,p,size=(a,b)); X=np.zeros_like(C); V=C.copy(); d=(lam-mu)%p
     for k in range(a+b-1):
      X=(X+((-1)**k)*pow(d,-k-1,p)*V)%p
      V=(N@V-V@M)%p
     assert not V.any() and not ((A@X-X@B-C)%p).any()
     counts['jordan']=counts.get('jordan',0)+1
for _ in range(350):
 n,m=rng.integers(1,5,size=2)
 A=rng.normal(size=(n,n)); A-= (np.max(np.linalg.eigvals(A).real)+2)*np.eye(n)
 B=rng.normal(size=(m,m)); B+=(2-np.min(np.linalg.eigvals(B).real))*np.eye(m)
 C=rng.normal(size=(n,m))
 h=np.poly(A)
 W=np.zeros_like(C); HB=np.zeros((m,m))
 for k in range(n+1):
  HB+=h[n-k]*np.linalg.matrix_power(B,k)
  for j in range(k):
   W+=h[n-k]*np.linalg.matrix_power(A,k-1-j)@C@np.linalg.matrix_power(B,j)
 X=np.linalg.solve(HB.T,-W.T).T
 Xs=solve_sylvester(A,-B,C)
 err=np.linalg.norm(X-Xs)/(1+np.linalg.norm(Xs))
 assert err<1e-8,err
 maxerr=max(maxerr,err);counts['sylvester']=counts.get('sylvester',0)+1
for _ in range(250):
 n=int(rng.integers(1,5))
 A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
 A-=(np.linalg.eigvals(A).real.max()+0.7)*np.eye(n)
 R=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
 Q=R.conj().T@R+np.eye(n)
 P=solve_continuous_lyapunov(A.conj().T,-Q)
 assert np.allclose(A.conj().T@P+P@A,-Q,atol=1e-9)
 assert np.allclose(P,P.conj().T,atol=1e-9)
 p0,p1=np.linalg.eigvalsh(P)[[0,-1]];q0=np.linalg.eigvalsh(Q)[0]
 assert p0>0
 counts['lyap']=counts.get('lyap',0)+1
 for t in (0.,0.2,1.,3.):
  bound=np.sqrt(p1/p0)*np.exp(-q0*t/(2*p1))
  assert np.linalg.norm(expm(t*A),2)<=bound+1e-10
  counts['rate']=counts.get('rate',0)+1
print(counts,'total',sum(counts.values()),'max relative error Sylvester',maxerr)
