"""Finite transport LP duality and exact product Gamma2 identities."""
from random import Random
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import expm

def transport(rng):
    for _ in range(90):
        n=rng.randrange(2,8)
        d=np.full((n,n),100.,dtype=float);np.fill_diagonal(d,0.)
        for i in range(1,n):d[i-1,i]=d[i,i-1]=1.
        for i in range(n):
            for j in range(i+1,n):
                if rng.random()<.3:d[i,j]=d[j,i]=1.
        for k in range(n):d=np.minimum(d,d[:,k,None]+d[None,k,:])
        u=np.array([rng.randrange(0,8) for _ in range(n)],dtype=float);u[0]+=1;u/=u.sum()
        v=np.array([rng.randrange(0,8) for _ in range(n)],dtype=float);v[-1]+=1;v/=v.sum()
        A=np.zeros((2*n,n*n))
        for i in range(n):
            for j in range(n):A[i,i*n+j]=A[n+j,i*n+j]=1.
        r=linprog(d.ravel(),A_eq=A,b_eq=np.r_[u,v],bounds=(0,None),method='highs')
        B=[];b=[]
        for i in range(n):
            for j in range(n):
                e=np.zeros(n);e[i]+=1;e[j]-=1
                B.append(e);b.append(d[i,j])
        s=linprog(v-u,A_ub=B,b_ub=b,bounds=[(0,0)]+[(None,None)]*(n-1),method='highs')
        assert r.success and s.success and abs(r.fun+s.fun)<1e-8
        dual=r.eqlin.marginals
        f=np.min(d-dual[n:][None,:],axis=1)
        assert abs(f@(u-v)-r.fun)<1e-8
    for _ in range(50):
        n=rng.randrange(2,9);p=.5
        P=np.full((n,n),(1-p)/(n-1));np.fill_diagonal(P,p)
        K=1-abs(p-(1-p)/(n-1))
        t=rng.random()*4;u=np.arange(1,n+1,dtype=float);u/=u.sum()
        v=u[::-1];H=expm(t*(P-np.eye(n)))
        assert np.allclose((u-v)@H,np.exp(-K*t)*(u-v))
    return 90,50

def apply(A,f):return [sum(a*b for a,b in zip(row,f)) for row in A]
def gamma(A,f,g):
    af=apply(A,f);ag=apply(A,g)
    return [(x-y*z-u*v)/2 for x,y,z,u,v in zip(apply(A,[i*j for i,j in zip(f,g)]),f,ag,g,af)]
def gamma2(A,f):
    gam=gamma(A,f,f)
    return [(x-2*y)/2 for x,y in zip(apply(A,gam),gamma(A,f,apply(A,f)))]

def factor(rng,n):
    W=[[Q(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n):
            v=Q(rng.randrange(1,5),rng.randrange(1,4)) if j==i+1 or rng.random()<.3 else Q(0)
            W[i][j]=W[j][i]=v
    mu=[Q(rng.randrange(1,5),rng.randrange(1,4)) for i in range(n)]
    A=[[w/mu[i] for w in W[i]] for i in range(n)]
    for i in range(n):A[i][i]=-sum(A[i])
    return A

def products(rng):
    checks=0
    for _ in range(160):
        n,m=rng.randrange(2,5),rng.randrange(2,5);N=n*m
        A,B=factor(rng,n),factor(rng,m)
        A1=[[A[x][u] if y==v else Q(0) for u in range(n) for v in range(m)] for x in range(n) for y in range(m)]
        A2=[[B[y][v] if x==u else Q(0) for u in range(n) for v in range(m)] for x in range(n) for y in range(m)]
        L=[[a+b for a,b in zip(r,s)] for r,s in zip(A1,A2)]
        f=[Q(rng.randrange(-7,8),rng.randrange(1,5)) for _ in range(N)]
        g=gamma2(L,f);g1=gamma2(A1,f);g2=gamma2(A2,f)
        for x in range(n):
            for y in range(m):
                cross=Q(0);i=x*m+y
                for u in range(n):
                    if u==x:continue
                    for v in range(m):
                        if v==y:continue
                        c=f[u*m+v]-f[u*m+y]-f[x*m+v]+f[i]
                        cross+=A[x][u]*B[y][v]*c*c/2
                assert g[i]==g1[i]+g2[i]+cross and cross>=0
                checks+=1
    return checks
def run():
    rng=Random(60127);a,b=transport(rng);c=products(rng)
    print(f"DGR07: {a} transport LP duals, {b} heat contraction models, {c} exact product Gamma2 entries PASS")
if __name__=="__main__":run()
