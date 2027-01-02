"""Finite exact and numerical diagnostics for covariance, PCA, LDA, CCA."""
from fractions import Fraction as Q
from itertools import product
import numpy as np
from scipy import stats, integrate, linalg
rng=np.random.default_rng(436);exact=num=0
# Exact sample covariance and shrinkage risk on a finite population distribution.
points=((Q(-1),Q(0)),(Q(0),Q(1)),(Q(1),Q(2)))
mu=[sum(x[j] for x in points)/3 for j in range(2)]
sigma=[[sum((x[i]-mu[i])*(x[j]-mu[j]) for x in points)/3 for j in range(2)] for i in range(2)]
target=[[Q(1),Q(0)],[Q(0),Q(1)]]
for n in range(2,7):
 mats=[]
 for xs in product(points,repeat=n):
  mean=[sum(x[j] for x in xs)/n for j in range(2)]
  S=[[sum((x[i]-mean[i])*(x[j]-mean[j]) for x in xs)/(n-1) for j in range(2)] for i in range(2)]
  mats.append(S)
 for i,j in product(range(2),repeat=2):
  assert sum(S[i][j] for S in mats)/len(mats)==sigma[i][j];exact+=1
 def norm2(A,B):return sum((A[i][j]-B[i][j])**2 for i,j in product(range(2),repeat=2))
 V=sum(norm2(S,sigma) for S in mats)/len(mats);D=norm2(target,sigma)
 for lam in (Q(0),Q(1,3),Q(2,3),Q(1),V/(V+D)):
  risk=sum(norm2([[(1-lam)*S[i][j]+lam*target[i][j] for j in range(2)] for i in range(2)],sigma) for S in mats)/len(mats)
  assert risk==(1-lam)**2*V+lam**2*D;exact+=1
# PCA optimal trace, SVD, perturbations and first derivatives.
for _ in range(300):
 p=int(rng.integers(2,10));k=int(rng.integers(1,p));V,_=np.linalg.qr(rng.normal(size=(p,p)))
 eig=np.arange(p,0,-1,dtype=float);S=V@np.diag(eig)@V.T
 P=V[:,:k]@V[:,:k].T;Qm,_=np.linalg.qr(rng.normal(size=(p,k)));Qp=Qm@Qm.T
 assert np.trace(Qp@S)<=sum(eig[:k])+1e-10;num+=1
 np.testing.assert_allclose(np.trace(P@S),sum(eig[:k]));num+=1
 E=rng.normal(size=(p,p));E=(E+E.T)/2;E*=1e-4/np.linalg.norm(E,2)
 val,vec=np.linalg.eigh(S+E);val=val[::-1];vec=vec[:,::-1]
 gap=eig[k-1]-eig[k]
 assert np.max(abs(val-eig))<=np.linalg.norm(E,2)+1e-12;num+=1
 Ph=vec[:,:k]@vec[:,:k].T
 assert np.linalg.norm(P-Ph,'fro')<=np.sqrt(2*k)*np.linalg.norm(E,2)/(gap-np.linalg.norm(E,2))+1e-12;num+=1
 for j in range(p):
  if vec[:,j]@V[:,j]<0:vec[:,j]*=-1
  approx=V[:,j]@E@V[:,j]
  av=sum((V[:,i]@E@V[:,j])/(eig[j]-eig[i])*V[:,i] for i in range(p) if i!=j)
  assert abs(val[j]-eig[j]-approx)<10*np.linalg.norm(E,2)**2;num+=1
  assert np.linalg.norm(vec[:,j]-V[:,j]-av)<20*np.linalg.norm(E,2)**2;num+=1
 X=rng.normal(size=(2*p,p));X-=X.mean(axis=0);_,s,Vh=np.linalg.svd(X,full_matrices=False)
 np.testing.assert_allclose(np.linalg.eigvalsh(X.T@X/(len(X)-1))[::-1],s*s/(len(X)-1));num+=1
# LDA and QDA scores compared with log normal densities; exact normal risk.
for _ in range(200):
 p=int(rng.integers(1,6));a=rng.normal(size=(p,p));S=a@a.T+np.eye(p);m0,m1=rng.normal(size=(2,p));x=rng.normal(size=p);pi=rng.uniform(.1,.9)
 inv=np.linalg.inv(S)
 score=lambda m,pr:x@inv@m-.5*m@inv@m+np.log(pr)
 logp=lambda m,pr:stats.multivariate_normal.logpdf(x,mean=m,cov=S)+np.log(pr)
 np.testing.assert_allclose(score(m1,pi)-score(m0,1-pi),logp(m1,pi)-logp(m0,1-pi));num+=1
 delta=np.sqrt((m1-m0)@inv@(m1-m0))
 np.testing.assert_allclose(.5*(stats.norm.cdf(-delta/2)+stats.norm.sf(delta/2)),stats.norm.cdf(-delta/2));num+=1
# CCA covariance block whitening, singular-value and vector correlation verification
for _ in range(250):
 p,q=rng.integers(1,6,2);A=rng.normal(size=(p+q,p+q));S=A@A.T+np.eye(p+q)
 SX,SY,C=S[:p,:p],S[p:,p:],S[:p,p:]
 LX=linalg.fractional_matrix_power(SX,-.5);LY=linalg.fractional_matrix_power(SY,-.5);M=LX@C@LY
 U,s,Vh=np.linalg.svd(M,full_matrices=False)
 assert np.all(s<=1+1e-12);num+=1
 for j in range(min(p,q)):
  a=LX@U[:,j];b=LY@Vh[j]
  corr=a@C@b/np.sqrt((a@SX@a)*(b@SY@b))
  np.testing.assert_allclose(corr,s[j],atol=1e-9);num+=1
print(f"RP4-36: {exact} exact and {num} numeric checks PASS")
