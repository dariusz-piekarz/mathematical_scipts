"""Finite exact and numerical diagnostics for DQM/LAN, contiguity and GMM."""
from fractions import Fraction as Q
from itertools import product
import numpy as np
from scipy import stats
rng=np.random.default_rng(434);exact=num=0
# Total variation and product affinities for discrete pairs.
for p in (Q(1,5),Q(1,3),Q(1,2),Q(3,4)):
 for q in (Q(1,4),Q(2,5),Q(1,2),Q(4,5)):
  for n in range(1,8):
   ps=[];qs=[]
   for x in product((0,1),repeat=n):
    ps.append(p**sum(x)*(1-p)**(n-sum(x)))
    qs.append(q**sum(x)*(1-q)**(n-sum(x)))
   tv=sum(abs(a-b) for a,b in zip(ps,qs))/2
   assert sum(min(a,b) for a,b in zip(ps,qs))==1-tv;exact+=1
   affinity=sum(np.sqrt(float(a*b)) for a,b in zip(ps,qs))
   base=np.sqrt(float(p*q))+np.sqrt(float((1-p)*(1-q)))
   np.testing.assert_allclose(affinity,base**n,atol=1e-12);num+=1
   assert float(tv)<=np.sqrt(max(0,1-affinity**2))+1e-8;num+=1
# Exact normal LAN and finite Bernoulli DQM remainder.
for _ in range(300):
 n=int(rng.integers(10,100));theta=rng.normal();sigma=rng.uniform(.5,3);h=rng.normal()
 x=rng.normal(theta,sigma,n)
 raw=np.sum(stats.norm.logpdf(x,theta+h/np.sqrt(n),sigma)-stats.norm.logpdf(x,theta,sigma))
 rhs=h/(sigma**2*np.sqrt(n))*np.sum(x-theta)-h*h/(2*sigma**2)
 np.testing.assert_allclose(raw,rhs,atol=1e-10);num+=1
 p=rng.uniform(.15,.85);t=rng.uniform(-1e-4,1e-4)
 s=np.sqrt([1-p,p]);sp=np.sqrt([1-p-t,p+t])
 derivative=np.array([-1/(2*np.sqrt(1-p)),1/(2*np.sqrt(p))])
 assert np.linalg.norm(sp-s-t*derivative)<10*t*t+1e-15;num+=1
# optimal GMM covariance and projection identity.
for _ in range(400):
 k=int(rng.integers(2,8));d=int(rng.integers(1,k));G,_=np.linalg.qr(rng.normal(size=(k,d)),mode="reduced")
 X=rng.normal(size=(k,k));Omega=X@X.T+np.eye(k)
 M=rng.normal(size=(k,k));W=M@M.T+np.eye(k);Ws=np.linalg.inv(Omega)
 A=np.linalg.solve(G.T@W@G,G.T@W)
 As=np.linalg.solve(G.T@Ws@G,G.T@Ws)
 B=A-As
 np.testing.assert_allclose(A@G,np.eye(d),atol=1e-10);num+=1
 np.testing.assert_allclose(As@Omega@B.T,0,atol=1e-10);num+=1
 diff=A@Omega@A.T-As@Omega@As.T
 np.testing.assert_allclose(diff,B@Omega@B.T,atol=1e-9);num+=1
 assert np.min(np.linalg.eigvalsh((diff+diff.T)/2))>=-1e-9;num+=1
 L=np.linalg.cholesky(Omega);Gwhite=np.linalg.solve(L,G)
 Proj=Gwhite@np.linalg.solve(Gwhite.T@Gwhite,Gwhite.T)
 np.testing.assert_allclose(Proj@Proj,Proj,atol=1e-10);num+=1
 np.testing.assert_allclose(np.trace(np.eye(k)-Proj),k-d);num+=1
 gn=rng.normal(size=k);res=gn-G@As@gn
 np.testing.assert_allclose(np.dot(res,Ws@res),np.linalg.norm((np.eye(k)-Proj)@np.linalg.solve(L,gn))**2,atol=1e-9);num+=1
print(f"RP4-34: {exact} exact and {num} numeric checks PASS")
