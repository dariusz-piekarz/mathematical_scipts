"""Exact stiffness and mass checks and independent generalized spectra."""
from fractions import Fraction as Q
from random import Random
from itertools import combinations
import numpy as np
from scipy.linalg import eigh

def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def cot(a,b,c):
    u,v=sub(a,c),sub(b,c)
    return Q(dot(u,v))/abs(cross(u,v))
def qp(M,w):return sum(M[i][j]*w[i]*w[j] for i in range(len(w)) for j in range(len(w)))
def local(P):
    a,b,c=P
    d=cross(sub(b,a),sub(c,a));A=abs(d)/2
    assert A>0
    grads=[((b[1]-c[1])/d,(c[0]-b[0])/d),
           ((c[1]-a[1])/d,(a[0]-c[0])/d),
           ((a[1]-b[1])/d,(b[0]-a[0])/d)]
    L=[[A*dot(u,v) for v in grads] for u in grads]
    C=[[A*(2 if i==j else 1)/12 for j in range(3)] for i in range(3)]
    H=[[A/3 if i==j else 0 for j in range(3)] for i in range(3)]
    return L,C,H

def run():
    rng=Random(60124)
    exact=0
    for _ in range(600):
        while True:
            P=[tuple(Q(rng.randrange(-7,8)) for _ in range(2)) for _ in range(3)]
            if cross(sub(P[1],P[0]),sub(P[2],P[0])):break
        L,C,H=local(P)
        for i,j in combinations(range(3),2):
            k=3-i-j
            assert L[i][j]==-cot(P[i],P[j],P[k])/2
        w=[Q(rng.randrange(-9,10),3) for _ in range(3)]
        assert qp(L,w)>=0
        assert qp(C,w)<=qp(H,w)<=4*qp(C,w)
        assert all(sum(C[i])==H[i][i] for i in range(3))
        exact+=1
    numerical=0
    for _ in range(120):
        n=rng.randrange(3,14)
        P=[(0.,0.)]
        ang=np.linspace(0,2*np.pi,n,endpoint=False)
        for a in ang:
            r=rng.uniform(.25,3)
            P.append((r*np.cos(a),r*np.sin(a)))
        L=np.zeros((n+1,n+1));C=L.copy();H=L.copy()
        for i in range(n):
            ids=[0,i+1,(i+1)%n+1]
            l,c,h=local([P[j] for j in ids])
            for a,j in enumerate(ids):
                for b,k in enumerate(ids):
                    L[j,k]+=l[a][b];C[j,k]+=c[a][b];H[j,k]+=h[a][b]
        l=eigh(L,H,eigvals_only=True)
        c=eigh(L,C,eigvals_only=True)
        tol=1e-8*max(1.,np.max(c),np.max(l))
        assert abs(l[0])<tol and abs(c[0])<tol
        assert np.all(l[1:]<=c[1:]+tol) and np.all(c[1:]<=4*l[1:]+tol)
        numerical+=len(l)
    P=[(3,0),(1,1),(-1,1),(-1,-1),(1,-1)]
    w=[(cot((0,0),p,P[(i-1)%5])+cot((0,0),p,P[(i+1)%5]))/2 for i,p in enumerate(P)]
    assert w==[Q(-1,3),Q(3,2),Q(1),Q(1),Q(3,2)] and w[0]/sum(w)==Q(-1,14)
    print(f"DGR04: {exact} exact stiffness/mass models, {numerical} generalized spectral comparisons and maximum-principle failure PASS")

if __name__=="__main__":run()
