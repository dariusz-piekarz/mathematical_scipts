"""Finite models for Ollivier, Forman, and Bakry--Émery curvature."""
from itertools import product
from random import Random
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import expm
from scipy.sparse.csgraph import shortest_path, connected_components


def graph(n, edges):
    A=np.zeros((n,n))
    for u,v in edges:
        A[u,v]=A[v,u]=1
    return A


def distance(A):
    return shortest_path(A, directed=False, unweighted=True)


def W(D, a, b):
    n=len(a)
    Aeq=np.zeros((2*n,n*n))
    for x in range(n):
        Aeq[x,x*n:(x+1)*n]=1
        Aeq[n+x,x::n]=1
    # LP independent of closed formulas; all row/column marginals.
    result=linprog(D.ravel(), A_eq=Aeq,b_eq=np.r_[a,b],bounds=(0,None),method="highs")
    assert result.success, result.message
    pi=result.x.reshape(n,n)
    np.testing.assert_allclose(pi.sum(axis=1), a, atol=1e-8)
    np.testing.assert_allclose(pi.sum(axis=0), b, atol=1e-8)
    return result.fun


def transition(A,p):
    return p*np.eye(len(A))+(1-p)*A/A.sum(axis=1)[:,None]


def cube(d):
    return graph(2**d,[(x,x^(1<<j)) for x in range(2**d) for j in range(d) if x < (x^(1<<j))])


def tree_transport():
    r=Random(51323)
    trees=transports=curvatures=0
    for _ in range(55):
        n=r.randrange(2,11)
        edges=[(v,r.randrange(v)) for v in range(1,n)]
        A=graph(n,edges)
        length=A.copy()
        for u,v in edges:
            length[u,v]=length[v,u]=r.randrange(1,7)
        D=shortest_path(length,directed=False)
        cuts=[]
        for u,v in edges:
            B=A.copy()
            B[u,v]=B[v,u]=0
            c,lab=connected_components(B,directed=False)
            assert c==2
            cuts.append((lab==lab[u],length[u,v]))
        for _ in range(4):
            a=np.array([r.randrange(1,7) for _ in range(n)],dtype=float);a/=a.sum()
            b=np.array([r.randrange(1,7) for _ in range(n)],dtype=float);b/=b.sum()
            closed=sum(w*abs(a[cut].sum()-b[cut].sum()) for cut,w in cuts)
            np.testing.assert_allclose(W(D,a,b),closed,atol=1e-9)
            transports+=1
        D=distance(A)
        deg=A.sum(axis=1)
        for p in (0.,.5,.2,.9):
            P=transition(A,p)
            for x,y in edges:
                S=1/deg[x]+1/deg[y]
                formula=(1-p)*(2-S)+abs(1-(1-p)*S)
                np.testing.assert_allclose(W(D,P[x],P[y]),formula,atol=1e-9)
                if p==0:
                    np.testing.assert_allclose(1-formula,-2*max(0,1-S),atol=1e-10)
                if p==.5:
                    np.testing.assert_allclose(1-formula,S-1,atol=1e-10)
                curvatures+=1
        trees+=1
    print(f"tree W1: {trees} weighted trees, {transports} arbitrary transports, {curvatures} edge curvatures")


def contraction():
    r=Random(51519)
    models=pairs=mixes=0
    for _ in range(23):
        n=r.randrange(2,8)
        edges=[(v,r.randrange(v)) for v in range(1,n)]
        edges += [(x,y) for x in range(n) for y in range(x) if r.random()<.30]
        A=graph(n,edges)
        D=distance(A)
        for p in (0.,.5):
            P=transition(A,p)
            factor=max(W(D,P[x],P[y]) for x,y in edges)
            for x in range(n):
                for y in range(x):
                    assert W(D,P[x],P[y])<=factor*D[x,y]+1e-8
                    pairs+=1
            for _ in range(5):
                a=np.array([r.randrange(1,10) for _ in range(n)],dtype=float);a/=a.sum()
                b=np.array([r.randrange(1,10) for _ in range(n)],dtype=float);b/=b.sum()
                assert W(D,a@P,b@P)<=factor*W(D,a,b)+1e-8
                mixes+=1
            # Reversible P: real eigenspectrum via similar symmetric matrix.
            deg=A.sum(axis=1)
            sym=p*np.eye(n)+(1-p)*A/np.sqrt(deg[:,None]*deg[None,:])
            eig=np.linalg.eigvalsh(sym)
            np.testing.assert_allclose(eig[-1],1,atol=1e-10)
            if factor<1-1e-8:
                assert np.max(np.abs(eig[:-1]))<=factor+1e-8
                jump=max(P[x]@D[x] for x in range(n))
                assert D.max()<=2*jump/(1-factor)+1e-8
            models+=1
    print(f"local/global contraction: {models} chains, {pairs} vertex pairs, {mixes} distribution pairs")


def G(Q,f,g):
    # Q is the negative semidefinite generator, not the positive Laplacian.
    return (Q@(f*g)-f*(Q@g)-g*(Q@f))/2


def G2(Q,f):
    return Q@G(Q,f,f)/2-G(Q,f,Q@f)


def quadratic(Q,x,N,K):
    n=len(Q)
    # Anchor f(x)=0, assemble the quadratic form by polarization.
    basis=[v for j,v in enumerate(np.eye(n)) if j!=x]
    def F(f):
        return G2(Q,f)[x]-K*G(Q,f,f)[x]-(0 if np.isinf(N) else (Q@f)[x]**2/N)
    B=np.diag([F(f) for f in basis])
    for i,j in product(range(n-1),repeat=2):
        if i<j:
            B[i,j]=B[j,i]=(F(basis[i]+basis[j])-B[i,i]-B[j,j])/2
    return B


def check_optimal(Q,x,N,K):
    B=quadratic(Q,x,N,K)
    assert np.min(np.linalg.eigvalsh(B))>=-1e-8, (Q,x,N,K,B)
    C=quadratic(Q,x,N,K+1e-3)
    assert np.min(np.linalg.eigvalsh(C))<-1e-7, (Q,x,N,K)


def known_models():
    orchecks=cdchecks=gradient=0
    r=Random(51073)
    for n in range(2,10):
        A=np.ones((n,n))-np.eye(n)
        D=distance(A)
        for p in (0.,.25,.5,1.):
            P=transition(A,p)
            np.testing.assert_allclose(W(D,P[0],P[1]),abs(p-(1-p)/(n-1)),atol=1e-9)
            orchecks+=1
        Q=A-np.diag(A.sum(axis=1))
        for N in (.5,1.,2.,3.,5.,np.inf):
            K=n/2+1-(0 if np.isinf(N) else 2*(n-1)/N)
            for x in range(n):
                check_optimal(Q,x,N,K)
                check_optimal(Q/(n-1),x,N,K/(n-1))
                cdchecks+=2
            if N>1 and K>0:
                assert n+1e-10>= K if np.isinf(N) else n+1e-10>=N/(N-1)*K
        for t in (.05,.2,.5):
            f=np.array([r.randrange(-8,9) for _ in range(n)],dtype=float)
            H=expm(t*Q)
            assert np.all(G(Q,H@f,H@f)<=np.exp(-2*(n/2+1)*t)*(H@G(Q,f,f))+1e-9)
            gradient+=1
    for d in range(1,5):
        A=cube(d)
        D=distance(A)
        Q=A-d*np.eye(len(A))
        for p,target in ((0.,1.),(.5,1-1/d)):
            P=transition(A,p)
            for j in range(d):
                np.testing.assert_allclose(W(D,P[0],P[1<<j]),target,atol=1e-9)
                orchecks+=1
        for x in range(len(A)):
            check_optimal(Q,x,np.inf,2.)
            cdchecks+=1
        for t in (.1,.3,1.):
            f=np.array([r.randrange(-8,9) for _ in A],dtype=float)
            H=expm(t*Q)
            assert np.all(G(Q,H@f,H@f)<=np.exp(-4*t)*(H@G(Q,f,f))+1e-9)
            gradient+=1
    for d in range(2,11):
        A=graph(d+1,[(0,i) for i in range(1,d+1)])
        Q=A-np.diag(A.sum(axis=1))
        check_optimal(Q,0,np.inf,(3-d)/2)
        cdchecks+=1
    print(f"known curvature: {orchecks} transport LPs, {cdchecks} optimal CD matrix tests, {gradient} gradient inequalities")


def forman():
    r=Random(51547)
    count=0
    for _ in range(100):
        n=r.randrange(2,9)
        edges=[(v,r.randrange(v)) for v in range(1,n)]
        edges += [(x,y) for x in range(n) for y in range(x) if r.random()<.25]
        edges=list(set(tuple(sorted(e)) for e in edges))
        qv=np.array([r.randrange(1,9) for _ in range(n)])
        qe=np.array([r.randrange(1,9) for _ in edges])
        def val(i,a,b):
            x,y=edges[i]
            return a[x]+a[y]-sum(a[z]*np.sqrt(b[i]/b[j]) for z in (x,y) for j,e in enumerate(edges) if i!=j and z in e)
        for i,(x,y) in enumerate(edges):
            formula=4-sum(x in e for e in edges)-sum(y in e for e in edges)
            assert val(i,np.ones(n),np.ones(len(edges)))==formula
            np.testing.assert_allclose(val(i,qv,7*qe),val(i,qv,qe),atol=1e-12)
            np.testing.assert_allclose(val(i,3*qv,qe),3*val(i,qv,qe),atol=1e-12)
            count+=1
    print(f"Forman: {count} unit and weight-scaling checks")


if __name__=="__main__":
    tree_transport()
    contraction()
    known_models()
    forman()
