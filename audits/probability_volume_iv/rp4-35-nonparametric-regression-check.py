"""Finite exact and numerical diagnostics for local smoothers and splines."""
from fractions import Fraction as Q
import numpy as np
from scipy import integrate
rng=np.random.default_rng(435);exact=num=0
# exact local-linear weights reproduce linear functions on a one-sided design.
for n in range(2,12):
 u=[Q(i,n) for i in range(1,n+1)]
 for z in range(1,8):
  k=[1+Q(z)*t for t in u]
  s0=sum(k);s1=sum(w*x for w,x in zip(k,u));s2=sum(w*x*x for w,x in zip(k,u))
  det=s0*s2-s1*s1
  assert det>0
  w=[q*(s2-s1*x)/det for q,x in zip(k,u)]
  assert sum(w)==1 and sum(a*b for a,b in zip(w,u))==0
  assert sum(a*(2+3*x) for a,x in zip(w,u))==2
  exact+=3
# local-polynomial reproduction, covariance weights and direct least squares
for _ in range(250):
 n=int(rng.integers(10,40));r=int(rng.integers(0,4));u=rng.uniform(-1,1,n)
 K=1-u*u
 A=np.column_stack([u**j for j in range(r+1)])
 S=A.T@(K[:,None]*A)
 # QR weighted design avoids ill-conditioned normal equation comparisons
 Qm,R=np.linalg.qr(np.sqrt(K)[:,None]*A,mode='reduced')
 w=np.linalg.solve(R,Qm.T*np.sqrt(K))[0]
 np.testing.assert_allclose(w@A,np.eye(r+1)[0],atol=1e-8);num+=1
 beta=rng.normal(size=r+1);y=A@beta
 np.testing.assert_allclose(w@y,beta[0],atol=1e-8);num+=1
 y=rng.normal(size=n)
 np.testing.assert_allclose(w@y,np.linalg.solve(S,A.T@(K*y))[0],atol=1e-8);num+=1
 sig2=rng.uniform(.5,2,n);s_inv=np.linalg.inv(S)
 np.testing.assert_allclose(sum(w*w*sig2),(s_inv@A.T@np.diag(K*K*sig2)@A@s_inv)[0,0],atol=1e-7);num+=1
# NW LOOCV formula.
for _ in range(200):
 n=15;x=rng.normal(size=n);y=rng.normal(size=n);K=np.exp(-(x[:,None]-x[None,:])**2);S=K/K.sum(1)[:,None]
 full=S@y
 for i in range(n):
  mask=np.arange(n)!=i
  pred=K[i,mask]@y[mask]/K[i,mask].sum()
  np.testing.assert_allclose(y[i]-pred,(y[i]-full[i])/(1-S[i,i]));num+=1
# Natural cubic smoothing spline normal equations in finite representation.
for _ in range(80):
 x=np.sort(rng.uniform(.05,.95,8));y=rng.normal(size=len(x));lam=rng.uniform(.02,1);n=len(x)
 T=np.column_stack([np.ones(n),x])
 # Gram matrix <(xi-t)+,(xj-t)+>_L2.
 u=np.minimum(x[:,None],x[None,:]);G=x[:,None]*x[None,:]*u-(x[:,None]+x[None,:])*u*u/2+u**3/3
 block=np.block([[G+lam*np.eye(n),T],[T.T,np.zeros((2,2))]])
 solution=np.linalg.solve(block,np.r_[y,0,0]);c=solution[:n];beta=solution[n:];pred=G@c+T@beta
 np.testing.assert_allclose(y-pred,lam*c,atol=1e-9);num+=1
 np.testing.assert_allclose(T.T@c,0,atol=1e-9);num+=1
 # second derivative is piecewise affine, identically zero outside data range
 np.testing.assert_allclose(c@np.maximum(x-0,0),0,atol=1e-9);num+=1
 np.testing.assert_allclose(c@np.maximum(x-1,0),0,atol=1e-9);num+=1
 # numerical verification of Gram formula for one random pair
 i,j=rng.integers(0,n,2)
 val=integrate.quad(lambda t:max(x[i]-t,0)*max(x[j]-t,0),0,1,points=[x[i],x[j]])[0]
 np.testing.assert_allclose(val,G[i,j],atol=1e-12);num+=1
# Pointwise minimax scale exponents.
for d in range(1,11):
 assert Q(-4,d+4)==-1+Q(d,d+4);exact+=1
print(f"RP4-35: {exact} exact and {num} numeric checks PASS")
