"""Numerical cross-checks of finite heat semigroups and effective resistance."""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.sparse.csgraph import connected_components
from random import Random


def uniformization(Q, t):
    n=len(Q)
    a=max(1.,float(np.max(np.diag(Q)))+1)
    P=np.eye(n)-Q/a
    x=a*t
    weight=np.exp(-x)
    power=np.eye(n)
    out=weight*power
    # t<=1.5, max degree <= 35; 200 terms is well above the Poisson tail.
    for k in range(1,201):
        power=power@P
        weight*=x/k
        out+=weight*power
    return out


def audit():
    r=Random(83012)
    cases=weighted=energy=resistance=integrals=triangles=0
    for i in range(240):
        n=r.randrange(1,8)
        A=np.zeros((n,n))
        # Mix connected, spontaneously disconnected, and edgeless graphs.
        if i%3==0:
            for v in range(1,n):
                z=r.randrange(v); A[v,z]=A[z,v]=r.randrange(1,5)
        if i%3!=2:
            for v in range(n):
                for z in range(v):
                    if r.random()<.30:
                        A[v,z]=A[z,v]=r.randrange(1,5)
        L=np.diag(A.sum(axis=1))-A
        c,labels=connected_components(A,directed=False)
        same=labels[:,None]==labels[None,:]
        f=np.array([r.randrange(-8,9) for _ in range(n)],dtype=float)
        t=r.uniform(.05,1)
        s=r.uniform(.05,.5)
        H=expm(-t*L)
        np.testing.assert_allclose(H,uniformization(L,t),atol=2e-12,rtol=2e-12)
        np.testing.assert_allclose(H, H.T,atol=2e-13)
        np.testing.assert_allclose(H.sum(axis=1),np.ones(n),atol=2e-12)
        np.testing.assert_allclose(H.sum(axis=0),np.ones(n),atol=2e-12)
        assert np.all(H[same]>0) and np.all(H[~same]==0)
        np.testing.assert_allclose(expm(-(s+t)*L),expm(-s*L)@H,atol=2e-12)
        u=H@f
        Pi=np.zeros((n,n))
        for j in range(c):
            ids=np.flatnonzero(labels==j)
            Pi[np.ix_(ids,ids)]=1/len(ids)
            assert np.min(u[ids])>=np.min(f[ids])-1e-11
            assert np.max(u[ids])<=np.max(f[ids])+1e-11
            np.testing.assert_allclose(u[ids].sum(),f[ids].sum(),atol=1e-10)
            if np.ptp(f[ids])>0:
                assert np.min(u[ids])>np.min(f[ids]) and np.max(u[ids])<np.max(f[ids])
        eig=np.linalg.eigvalsh(L)
        pos=eig[eig>1e-9]
        if len(pos):
            assert np.linalg.norm(u-Pi@f)<=np.exp(-t*pos[0])*np.linalg.norm(f-Pi@f)+1e-10
        dt=1e-6
        up=expm(-(t+dt)*L)@f
        um=expm(-(t-dt)*L)@f
        dnorm=(up@up-um@um)/(4*dt)
        denergy=(up@L@up-um@L@um)/(4*dt)
        np.testing.assert_allclose(dnorm,-u@L@u,rtol=3e-6,atol=2e-6)
        np.testing.assert_allclose(denergy,-np.linalg.norm(L@u)**2,rtol=3e-6,atol=2e-6)
        cases+=1
        energy+=2
        # Weighted heat; compare direct nonsymmetric exponential with uniformization
        # and a symmetric conjugate operator.
        mu=np.array([r.randrange(1,7) for _ in range(n)],dtype=float)
        Q=L/mu[:,None]
        K=expm(-t*Q)
        sym=L/np.sqrt(mu[:,None]*mu[None,:])
        np.testing.assert_allclose(K,uniformization(Q,t),atol=2e-12)
        np.testing.assert_allclose(K,expm(-t*sym)*np.sqrt(mu[None,:]/mu[:,None]),atol=2e-12)
        np.testing.assert_allclose(mu[:,None]*K,(mu[:,None]*K).T,atol=2e-12)
        np.testing.assert_allclose(K.sum(axis=1),np.ones(n),atol=2e-12)
        np.testing.assert_allclose(mu@K,mu,atol=2e-12)
        weighted+=1
        if c!=1 or n==1:
            continue
        # Direct grounded linear system for resistance. Compare with Green
        # inverse and a separate numerical quadrature on the spectral kernel.
        Green=np.linalg.inv(L+Pi)-Pi
        np.testing.assert_allclose(L@Green,np.eye(n)-Pi,atol=2e-12)
        ev,U=np.linalg.eigh(L)
        R=np.zeros((n,n))
        for v in range(n):
            for z in range(v):
                b=np.eye(n)[v]-np.eye(n)[z]
                ids=[j for j in range(n) if j!=z]
                fz=np.linalg.solve(L[np.ix_(ids,ids)],b[ids])
                direct=fz[ids.index(v)]
                value=b@Green@b
                np.testing.assert_allclose(value,direct,atol=2e-12)
                assert 0<value<=2/ev[1]+1e-10
                R[v,z]=R[z,v]=value
                resistance+=1
                if integrals<160:
                    weights=(U[:,1:].T@b)**2
                    result,err=quad(lambda x:float(weights@np.exp(-x*ev[1:])),0,np.inf,epsabs=1e-10)
                    assert err<1e-7
                    np.testing.assert_allclose(result,direct,atol=1e-9)
                    integrals+=1
        for v in range(n):
            for z in range(n):
                assert np.all(R[v,z]<=R[v,:]+R[:,z]+1e-11)
                triangles+=n
    print(f"heat: {cases} graphs, {weighted} weighted semigroups, {energy} dissipation checks")
    print(f"resistance: {resistance} direct grounded solves, {integrals} kernel integrals, {triangles} triangle inequalities")


def path_example():
    L=np.array([[1.,-1.,0.],[-1.,2.,-1.],[0.,-1.,1.]])
    for t in np.linspace(0,5,121):
        expect=np.array([1/3+np.exp(-t)/2+np.exp(-3*t)/6,1/3-np.exp(-3*t)/3,
                         1/3-np.exp(-t)/2+np.exp(-3*t)/6])
        np.testing.assert_allclose(expm(-t*L)[:,0],expect,atol=1e-12)
    mu=np.array([1.,2.,1.])
    H=expm(-50*L/mu[:,None])
    np.testing.assert_allclose(H[:,0],np.full(3,.25),atol=1e-12)
    print("path heat plot: 121 exact-formula/exponential comparisons; weighted path equilibrium PASS")


if __name__=="__main__":
    audit()
    path_example()
