"""Finite exact/numerical checks of algebraic reductions and constants."""
from fractions import Fraction as F
from itertools import product, combinations
from math import log, sqrt, exp
import numpy as np
rng=np.random.default_rng(39)
exact=num=0
def eq(a,b):
    global exact
    assert a==b,(a,b)
    exact+=1
def near(a,b):
    global num
    assert np.allclose(a,b,rtol=1e-10,atol=1e-10),(a,b)
    num+=np.size(a)
def le(a,b):
    global num
    assert np.all(np.asarray(a)<=np.asarray(b)+1e-9),(a,b)
    num+=np.size(a)
for p in range(1,13):
    for s in range(1,p+1):
        from math import comb
        assert comb(p,s)*F(s,p)**s <= (1+F(s,p))**p
        exact+=1
for d in (0.01,.1,1,3,4,10,100):
    for B in (1,4,10):
        t=min(d/(8*B**2),1/(2*B))
        le(-t*d+4*t*t*B*B,-min(d*d/(16*B**2),d/(4*B)))
for _ in range(150):
    n,p=12,8
    X=rng.normal(size=(n,p))
    A=X.T@X/n-np.eye(p)
    u=rng.normal(size=p); u/=np.linalg.norm(u)
    v=u+0.12*rng.normal(size=p); v/=np.linalg.norm(v)
    le(abs(v@A@v-u@A@u),2*np.linalg.norm(v-u)*np.linalg.norm(A,2))
    b=rng.normal(size=p); S=np.argsort(np.abs(b))[-3:]; beta=np.zeros(p);beta[S]=rng.normal(size=3)
    h=b-beta; Sc=np.setdiff1d(np.arange(p),S)
    le(np.linalg.norm(beta,1)-np.linalg.norm(b,1),np.linalg.norm(h[S],1)-np.linalg.norm(h[Sc],1))
    a=rng.normal(size=8)
    for lam in (.1,.5,1.):
        bh=np.sign(a)*np.maximum(abs(a)-lam,0)
        w=(a-bh)/lam
        le(abs(w),np.ones(8))
        near(w[bh!=0],np.sign(bh[bh!=0]))
        candidate=rng.normal(size=8)
        f=lambda t:np.sum((a-t)**2)/2+lam*np.linalg.norm(t,1)
        le(f(bh),f(candidate))
    data=rng.normal(size=(20,5))
    cov=data.T@data/20
    plus=(data[:,0]+data[:,1])/sqrt(2);minus=(data[:,0]-data[:,1])/sqrt(2)
    near(cov[0,1],(np.mean(plus**2)-np.mean(minus**2))/2)
    # Symmetric threshold and positive-semidefinite correction
    sigma=np.diag(rng.uniform(.5,2,size=5))
    noise=rng.uniform(-.2,.2,size=(5,5));noise=(noise+noise.T)/2
    S=sigma+noise; threshold=.2
    M=S*(abs(S)>threshold);np.fill_diagonal(M,np.diag(S))
    le(np.linalg.norm(M-sigma,2),2*.2+.2)
    vals,vecs=np.linalg.eigh(M);Mp=(vecs*np.maximum(vals,0))@vecs.T
    le(np.linalg.norm(Mp-sigma,2),2*np.linalg.norm(M-sigma,2))
for m in range(4,51):
    tau=.7;a=tau*sqrt(.5*log(m))
    le(.25,1-a*a/(2*tau*tau*log(m))-log(2)/log(m))
    for p_s in (m,m+.9):
        le(.5*log(p_s),log(m))
    # Nearest signal decoder mistake implies a^2/2 squared error
    for _ in range(20):
        j=int(rng.integers(m)); y=rng.normal(size=m)
        truth=np.eye(m)[j]*a
        dec=np.argmax(y)
        if dec!=j: le(a*a/2,np.sum((y-truth)**2))
# Exact entropy decomposition and KL splitting using discrete positive masses.
for _ in range(100):
    f=rng.uniform(.1,2,size=(4,6));f/=f.sum(axis=1,keepdims=True)
    ref=rng.uniform(.1,2,size=6);ref/=ref.sum()
    mix=f.mean(axis=0); post=f/(4*mix)
    H=-np.sum(post*np.log(post),axis=0)
    I=np.mean(np.sum(f*np.log(f/mix),axis=1))
    near(log(4)-mix@H,I)
    near(np.mean(np.sum(f*np.log(f/ref),axis=1)),I+np.sum(mix*np.log(mix/ref)))
    dec=post.argmax(axis=0);e=1-post[dec,np.arange(6)]
    le(1-I/log(4)-log(2)/log(4),mix@e)
print(f"RP4-39: {exact} exact + {num} numerical controls PASS")
