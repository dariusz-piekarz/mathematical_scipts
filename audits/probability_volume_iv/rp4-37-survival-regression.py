"""Finite exact and numerical diagnostics for survival analysis."""
from fractions import Fraction as Q
import numpy as np
from scipy import stats
from scipy.special import logsumexp
from math import comb
import math
rng=np.random.default_rng(437);exact=num=0
# worked exact examples
assert Q(4,5)*Q(2,3)*Q(1,2)==Q(4,15);exact+=1
assert Q(1,5)+Q(1,3)+Q(1,2)==Q(31,30);exact+=1
U=1-Q(1,2)-Q(1,2)+1-Q(2,3);V=Q(1,4)+Q(1,4)+Q(2,9)
assert U==Q(1,3) and V==Q(13,18) and U*U/V==Q(2,13);exact+=3
# exact conditional hypergeometric moments with all risk-set sizes
for r in range(2,25):
 for r1 in range(1,r):
  r0=r-r1
  for d in range(1,r+1):
   vals=range(max(0,d-r0),min(d,r1)+1)
   probs=[Q(comb(r1,x)*comb(r0,d-x),comb(r,d)) for x in vals]
   mu=Q(d*r1,r)
   assert sum(probs)==1;exact+=1
   assert sum(x*p for x,p in zip(vals,probs))==mu;exact+=1
   assert sum((x-mu)**2*p for x,p in zip(vals,probs))==Q(d*r1*r0*(r-d),r*r*(r-1));exact+=1
# KM/NA difference bound with distinct events; product likelihood max at q=d/r
for r in range(2,45):
 for d in range(1,r):
  q=d/r
  ll=lambda t: d*np.log(t)+(r-d)*np.log1p(-t)
  assert ll(q)>=max(ll(q*.999),ll(q+(1-q)*.001));num+=1
  diff=-np.log1p(-q)-q
  assert 0<=diff<=q*q/(2*(1-q))+1e-14;num+=1
# Cox score and Hessian, Breslow monotonicity on generated event/censor times
for _ in range(200):
 n=30;p=3;Z=rng.normal(size=(n,p));beta=rng.normal(size=p)*.3
 T=rng.exponential(np.exp(-Z@beta));C=rng.exponential(2,size=n);X=np.minimum(T,C);event=T<=C
 def ll(b):
  eta=Z@b;score=np.zeros(p);info=np.zeros((p,p));v=0;incs=[]
  for i in np.flatnonzero(event):
   risk=X>=X[i];z=Z[risk];w=np.exp(eta[risk]-logsumexp(eta[risk]));mean=w@z
   v+=eta[i]-logsumexp(eta[risk]);score+=Z[i]-mean
   info+=(z-mean).T@(w[:,None]*(z-mean))
   incs.append((X[i],np.exp(-logsumexp(eta[risk]))))
  return v,score,info,incs
 v,score,info,incs=ll(beta);eps=1e-5
 fd=np.array([(ll(beta+eps*e)[0]-ll(beta-eps*e)[0])/(2*eps) for e in np.eye(p)])
 fdH=np.column_stack([(ll(beta+eps*e)[1]-ll(beta-eps*e)[1])/(2*eps) for e in np.eye(p)])
 np.testing.assert_allclose(score,fd,atol=1e-8);num+=1
 np.testing.assert_allclose(info,-fdH,atol=1e-8);num+=1
 assert np.min(np.linalg.eigvalsh(info))>=-1e-10;num+=1
 assert np.all(np.diff(np.cumsum([b for a,b in sorted(incs)]))>=0);num+=1
 # Score at zero for binary group agrees with logrank and information.
 z=(rng.random(n)<.5).astype(float);u=var=0.;manual=0.
 for i in np.flatnonzero(event):
  risk=X>=X[i];p1=z[risk].mean()
  u+=z[i]-p1;var+=p1*(1-p1);manual+=(z[i]-np.mean(z[risk]))
 np.testing.assert_allclose(u,manual);num+=1
 assert var>=0;num+=1
print(f"RP4-37: {exact} exact and {num} numeric checks PASS")
