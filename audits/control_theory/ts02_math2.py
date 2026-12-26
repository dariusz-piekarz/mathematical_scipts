import numpy as np
from scipy.linalg import solve_discrete_lyapunov,solve_continuous_lyapunov,expm
from scipy.integrate import quad_vec
rng=np.random.default_rng(20261224)
ct={};worst=0.
for _ in range(250):
 n=int(rng.integers(1,5));A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
 A*=0.75/max(1e-8,np.abs(np.linalg.eigvals(A)).max())
 R=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q=R.conj().T@R+np.eye(n)
 P=solve_discrete_lyapunov(A.conj().T,Q)
 assert np.allclose(P-A.conj().T@P@A,Q,atol=1e-7)
 assert np.allclose(P,P.conj().T,atol=1e-7)
 p0,p1=np.linalg.eigvalsh(P)[[0,-1]];q0=np.linalg.eigvalsh(Q)[0]
 assert p0>0
 S=Q.copy();D=np.eye(n,dtype=complex)
 for k in range(1,160):
  D=D@A;S+=D.conj().T@Q@D
 err=np.linalg.norm(P-S)/(1+np.linalg.norm(P));worst=max(worst,err)
 assert err<1e-8,err
 ct['series']=ct.get('series',0)+1
 x=rng.normal(size=n)+1j*rng.normal(size=n);E0=(x.conj()@P@x).real
 gamma=max(0.,1-q0/p1)
 for k in range(1,6):
  x=A@x;E=(x.conj()@P@x).real
  assert E<=gamma**k*E0+1e-8
  ct['energy']=ct.get('energy',0)+1
for _ in range(200):
 n=int(rng.integers(1,5));A=np.triu(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
 T=np.kron(A.T,A.conj().T)
 ev=np.linalg.eigvals(T)
 expected=np.array([i.conjugate()*j for i in np.diag(A) for j in np.diag(A)])
 for z in expected:
  assert np.min(np.abs(ev-z))<1e-9
 ct['spectrum']=ct.get('spectrum',0)+1
for _ in range(120):
 n=int(rng.integers(1,4));H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
 H-=(np.linalg.eigvals(H).real.max()+0.5)*np.eye(n)
 R=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
 Q=R.conj().T@R+np.eye(n);P=solve_continuous_lyapunov(H.conj().T,-Q)
 for h in (0.03,0.2,1.3):
  A=expm(h*H);qh,_=quad_vec(lambda t:expm(t*H.conj().T)@Q@expm(t*H),0,h,epsabs=1e-10)
  assert np.linalg.eigvalsh(qh).min()>0
  Pd=solve_discrete_lyapunov(A.conj().T,qh)
  err=np.linalg.norm(P-Pd)/(1+np.linalg.norm(P));worst=max(worst,err)
  assert err<1e-8,err
  ct['sampling']=ct.get('sampling',0)+1
for lam in [-2,-1+1j,-0.5+3j,1j,1,-1j]:
 for h in (.05,.2,.5,1.,2.,3.):
  a=abs(1+h*lam);b=2*lam.real+h*abs(lam)**2
  if abs(a-1)>1e-12:assert (a<1)==(b<0)
  ct['euler']=ct.get('euler',0)+1
assert np.allclose(solve_discrete_lyapunov(np.zeros((2,2)),np.eye(2)),np.eye(2))
ct['zero']=1
print(ct,'total',sum(ct.values()),'maximum relative error',worst)
