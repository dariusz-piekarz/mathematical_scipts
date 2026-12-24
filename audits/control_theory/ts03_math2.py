import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad_vec
from scipy.signal import place_poles
rng=np.random.default_rng(20261224)
ct={};worst={}
def check(a,b,tol,k):
 e=np.linalg.norm(a-b)/(1+np.linalg.norm(b));worst[k]=max(worst.get(k,0),e);assert e<=tol,(k,e,tol);ct[k]=ct.get(k,0)+1
def K(A,B,N=None):return np.hstack([np.linalg.matrix_power(A,i)@B for i in range(A.shape[0] if N is None else N)])
# Independent exact rank-PBH comparison using diagonalizable real matrices and known unreachable coordinates
for _ in range(250):
 n=int(rng.integers(1,7));m=int(rng.integers(1,4));d=np.arange(1,n+1,dtype=float)-3
 U,_=np.linalg.qr(rng.normal(size=(n,n)));A=U@np.diag(d)@U.T;D=rng.normal(size=(n,m));mask=rng.random(n)<.4;D[mask]=0;B=U@D
 rank=np.linalg.matrix_rank(K(A,B),tol=1e-8);assert rank==n-int(mask.sum())
 for j,l in enumerate(d):
  rankp=np.linalg.matrix_rank(np.column_stack((l*np.eye(n)-A,B)),tol=1e-8)
  assert (rankp<n)==bool(mask[j]);ct['PBH']=ct.get('PBH',0)+1
 C=B.T;assert np.linalg.matrix_rank(np.vstack([C@np.linalg.matrix_power(A,k) for k in range(n)]),tol=1e-8)==rank
 ct['dual']=ct.get('dual',0)+1
 # stabilizability criterion independently compare unreachable eigenvalues
 assert all(np.linalg.matrix_rank(np.column_stack((l*np.eye(n)-A,B)),tol=1e-8)==n for l in d if l>=0)==bool(np.all(d[mask]<0))
 assert all(np.linalg.matrix_rank(np.column_stack((l*np.eye(n)-A,B)),tol=1e-8)==n for l in d if abs(l)>=1)==bool(np.all(np.abs(d[mask])<1))
 ct['stable']=ct.get('stable',0)+2
for _ in range(110):
 n=int(rng.integers(1,5));m=n;N=int(rng.integers(n,n+4))
 A=rng.normal(size=(n,n))*.35;B=np.eye(n)+.1*rng.normal(size=(n,n));KN=K(A,B,N)
 W=KN@KN.T;z=rng.normal(size=n)
 w=KN.T@np.linalg.solve(W,z);h=rng.normal(size=n*N);h-=KN.T@np.linalg.solve(W,KN@h)
 check(KN@w,z,1e-10,'discrete reach')
 check(KN@h,np.zeros(n),1e-10,'discrete kernel')
 check(w@w,z@np.linalg.solve(W,z),1e-10,'discrete minimal cost')
 check((w+h)@(w+h),w@w+h@h,1e-10,'discrete orthogonality')
for _ in range(60):
 n=int(rng.integers(1,4));m=n
 A=.3*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
 B=np.eye(n)+.15*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
 T=float(rng.uniform(.25,1.3));x0=rng.normal(size=n)+1j*rng.normal(size=n);z=rng.normal(size=n)+1j*rng.normal(size=n);d=z-expm(T*A)@x0
 W=quad_vec(lambda t:expm(t*A)@B@B.conj().T@expm(t*A.conj().T),0,T)[0]
 assert np.linalg.eigvalsh(W).min()>0
 w=np.linalg.solve(W,d)
 def G(s):return expm((T-s)*A)@B
 def u(s):return G(s).conj().T@w
 check(quad_vec(lambda s:G(s)@u(s),0,T)[0],d,1e-9,'continuous reach')
 e=quad_vec(lambda s:np.vdot(u(s),u(s)).real,0,T)[0];check(e,np.vdot(d,w).real,1e-9,'continuous minimal energy')
 f=rng.normal(size=m)+1j*rng.normal(size=m)
 Y=quad_vec(lambda s:G(s)@(s*f),0,T)[0];v0=np.linalg.solve(W,Y)
 def h(s):return s*f-G(s).conj().T@v0
 check(quad_vec(lambda s:G(s)@h(s),0,T)[0],np.zeros(n),1e-9,'continuous kernel')
 check(quad_vec(lambda s:np.vdot(u(s),h(s)),0,T)[0],0,1e-9,'continuous orthogonality')
 check(quad_vec(lambda s:np.vdot(u(s)+h(s),u(s)+h(s)).real,0,T)[0],e+quad_vec(lambda s:np.vdot(h(s),h(s)).real,0,T)[0],1e-9,'continuous energy identity')
for T in [.1,.5,1,2]:
 W=np.array([[T**3/3,T*T/2],[T*T/2,T]])
 check(np.linalg.inv(W),np.array([[12/T**3,-6/T**2],[-6/T**2,4/T]]),1e-10,'chain gramian')
# generic mathematical eigenvalue placement, independent library algorithm
for _ in range(80):
 n=int(rng.integers(1,5));A=rng.normal(size=(n,n));B=np.eye(n);p=-np.arange(1,n+1)*.2
 F=place_poles(A,B,p).gain_matrix
 check(np.sort(np.linalg.eigvals(A-B@F).real),np.sort(p),1e-8,'stable placement')
# Directly reproduce the elementary resolvent construction for real single-input
# controllable pairs, with a nontrivial controllability index.
for _ in range(120):
 n=int(rng.integers(1,6))
 H=np.diag(rng.uniform(.1,.8,size=n))+np.diag(np.ones(n-1),1)
 D=np.eye(n)[:,-1:]
 U,_=np.linalg.qr(rng.normal(size=(n,n)));A=U@H@U.T;B=U@D
 mu=-np.arange(1,n+1)*.3
 V=np.column_stack([np.linalg.solve(A-l*np.eye(n),B).ravel() for l in mu])
 F=np.linalg.solve(V.T,np.ones((n,1))).T
 check((A-B@F)@V,V@np.diag(mu),1e-8,'resolvent placement')
 check(np.sort(np.linalg.eigvals(A-B@F).real),np.sort(mu),1e-7,'real pole spectrum')
# Empty reachable part: B=0, criterion is ordinary spectral stability.
for A in (np.diag([-2.,-.5]),np.diag([.2,.3]),np.diag([-2.,1.])):
 B=np.zeros((2,1))
 assert np.linalg.matrix_rank(K(A,B))==0
 assert all(np.linalg.matrix_rank(np.column_stack((l*np.eye(2)-A,B)))<2 for l in np.linalg.eigvals(A))
 ct['zero reach']=ct.get('zero reach',0)+1
print(ct,'total',sum(ct.values()),'worst',worst)
