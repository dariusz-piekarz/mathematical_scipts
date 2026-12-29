"""Exact design moments and numerical REML/BLUP/cluster algebra."""
from fractions import Fraction as F
from itertools import combinations, product
from math import log
import numpy as np
rng=np.random.default_rng(40)
exact=num=0
def eq(a,b):
    global exact
    assert a==b,(a,b)
    exact+=1
def near(a,b,rtol=1e-8,atol=1e-8):
    global num
    assert np.allclose(a,b,rtol=rtol,atol=atol),(a,b)
    num+=np.size(a)
def le(a,b):
    global num
    assert np.all(np.asarray(a)<=np.asarray(b)+1e-8),(a,b)
    num+=np.size(a)

# Exact general and two-stage designs, every pair inclusion positive.
for G in range(2,7):
    for g in range(2,G+1):
        outcomes=list(combinations(range(G),g))
        weights=[F(i+1,sum(range(1,len(outcomes)+1))) for i in range(len(outcomes))]
        pi=[sum(w for I,w in zip(outcomes,weights) if i in I) for i in range(G)]
        pij=[[sum(w for I,w in zip(outcomes,weights) if i in I and j in I) for j in range(G)] for i in range(G)]
        for t in (list(range(G)),[(-1)**i*(i+1) for i in range(G)]):
            target=sum(t)
            v=sum((pij[i][j]-pi[i]*pi[j])*t[i]*t[j]/(pi[i]*pi[j]) for i in range(G) for j in range(G))
            ests=[sum(t[i]/pi[i] for i in I) for I in outcomes]
            eq(sum(w*z for z,w in zip(ests,weights)),target)
            eq(sum(w*(z-target)**2 for z,w in zip(ests,weights)),v)
            ev=sum(w*sum((pij[i][j]-pi[i]*pi[j])/pij[i][j]*t[i]*t[j]/(pi[i]*pi[j]) for i in I for j in I)
                   for I,w in zip(outcomes,weights))
            eq(ev,v)
            # Second-stage estimator t_i +/- (i+1), exact variance (i+1)^2.
            v2=v+sum(F((i+1)**2)/pi[i] for i in range(G))
            e2=ev2=F(0)
            for I,w in zip(outcomes,weights):
                for signs in product((-1,1),repeat=g):
                    tt={i:t[i]+sgn*(i+1) for i,sgn in zip(I,signs)}
                    ww=w/F(2**g)
                    z=sum(tt[i]/pi[i] for i in I)
                    e2+=ww*(z-target)**2
                    vv=sum((pij[i][j]-pi[i]*pi[j])/pij[i][j]*tt[i]*tt[j]/(pi[i]*pi[j]) for i in I for j in I)
                    vv+=sum(F((i+1)**2)/pi[i] for i in I)
                    ev2+=ww*vv
            eq(e2,v2);eq(ev2,v2)
            unif=list(combinations(range(G),g))
            means=[F(sum(t[i] for i in I),g) for I in unif]
            s2=sum((F(z)-F(target,G))**2 for z in t)/(G-1)
            eq(sum((G*z-target)**2 for z in means)/len(means),G**2*(1-F(g,G))*s2/g)
            ss=[sum((F(t[i])-z)**2 for i in I)/(g-1) for I,z in zip(unif,means)]
            eq(sum(ss)/len(ss),s2)

# Matrix identities, exact optimization constraints and derivative checks.
for _ in range(120):
    N,r,q=9,3,4
    X=rng.normal(size=(N,r));Q,K=np.split(np.linalg.qr(X,mode='complete')[0],[r],axis=1)
    Z=rng.normal(size=(N,q));D=rng.normal(size=(q,q));D=D@D.T
    R=np.diag(rng.uniform(.5,2,size=N));V=Z@D@Z.T+R
    C=D@Z.T
    def mats(V):
        Vi=np.linalg.inv(V);A=X.T@Vi@X
        P=Vi-Vi@X@np.linalg.solve(A,X.T@Vi)
        return Vi,A,P
    Vi,A,P=mats(V)
    near(P,K@np.linalg.solve(K.T@V@K,K.T))
    near(P@X,np.zeros((N,r)))
    near(P@V@P,P)
    near(np.linalg.slogdet(K.T@V@K)[1],
         np.linalg.slogdet(V)[1]+np.linalg.slogdet(A)[1]-np.linalg.slogdet(X.T@X)[1])
    y=rng.normal(size=N)
    def ll(V):
        _,A,P=mats(V)
        return -.5*(np.linalg.slogdet(V)[1]+np.linalg.slogdet(A)[1]+y@P@y)
    V1=rng.normal(size=(N,N));V1=(V1+V1.T)/2
    step=1e-5
    near((mats(V+step*V1)[2]-mats(V-step*V1)[2])/(2*step),-P@V1@P,rtol=1e-5,atol=1e-6)
    near((ll(V+step*V1)-ll(V-step*V1))/(2*step),.5*(y@P@V1@P@y-np.trace(P@V1)),rtol=1e-5,atol=1e-6)
    L=C@P
    H=rng.normal(size=(q,N))@K@K.T
    cov=lambda L:D-L@C.T-C@L.T+L@V@L.T
    near(cov(L),D-C@P@C.T)
    near(cov(L+H)-cov(L),H@V@H.T)
    near(L@X,np.zeros((q,r)))
    near(cov(L),D-C@Vi@C.T+C@Vi@X@np.linalg.solve(A,X.T@Vi@C.T))
    # Cluster sandwich algebra
    g=8
    xx=rng.normal(size=(g,3,r));ee=rng.normal(size=(g,3));hh=rng.normal(size=r)
    T=np.einsum('gmi,gmj->gij',xx,xx);S=np.einsum('gmi,gm->gi',xx,ee)
    Sh=S-np.einsum('gij,j->gi',T,hh)
    near(Sh,np.einsum('gmi,gm->gi',xx,ee-np.einsum('gmi,i->gm',xx,hh)))
    near(Sh.T@Sh-S.T@S, -S.T@(T@hh)-(T@hh).T@S+(T@hh).T@(T@hh))
for g in (2,3,10,50):
    for m in (2,3,6):
        dw=g*(m-1);db=g-1
        for w,b in product((.1,.5,1,3,10),repeat=2):
            a,c=(w,b) if b>=w else ((dw*w+db*b)/(dw+db),)*2
            obj=lambda a,c:dw*log(a)+dw*w/a+db*log(c)+db*b/c
            for _ in range(20):
                aa,cc=sorted(np.exp(rng.uniform(-3,3,size=2)))
                le(obj(a,c),obj(aa,cc))
            pooled=(dw*w+db*b)/(dw+db)
            lr=obj(pooled,pooled)-obj(a,c)
            le(0,lr)
            near(lr,0 if b<w else (dw+db)*log(pooled)-dw*log(w)-db*log(b))
print(f"RP4-40: {exact} exact + {num} numerical controls PASS")
