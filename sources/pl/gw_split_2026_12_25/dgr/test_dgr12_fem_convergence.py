"""Interpolation counterexample and conforming/lumped FEM spectral models."""
from fractions import Fraction as Q
from random import Random
import numpy as np
from scipy.linalg import eigh
from math import pi

def local(P):
    A=np.array(P,dtype=float)
    a,b,c=A
    U=b-a;V=c-a;det=U[0]*V[1]-U[1]*V[0];area=abs(det)/2
    assert area>0
    G=np.array([[b[1]-c[1],c[0]-b[0]],
                [c[1]-a[1],a[0]-c[0]],
                [a[1]-b[1],b[0]-a[0]]])/det
    L=area*G@G.T;M=area/12*(np.eye(3)+np.ones((3,3)));H=area/3*np.eye(3)
    return G,L,M,H,area

def interpolation(rng):
    for _ in range(600):
        while True:
            P=np.array([[rng.randrange(-5,6),rng.randrange(-5,6)] for i in range(3)],dtype=float)
            det=np.linalg.det(np.array([P[1]-P[0],P[2]-P[0]]))
            if abs(det)>0.1:break
        G,L,M,H,A=local(P)
        h=max(np.linalg.norm(P[i]-P[j]) for i in range(3) for j in range(i))
        rho=min(2*A/np.linalg.norm(P[(i+1)%3]-P[(i+2)%3]) for i in range(3))/h
        q=np.array([[2.,.5],[.5,3.]])
        vals=np.einsum('ij,jk,ik->i',P,q,P)/2
        w=np.array([rng.randrange(1,10) for i in range(3)],dtype=float);w/=sum(w)
        x=w@P
        Mnorm=np.linalg.norm(q,ord=2)
        assert abs(w@vals-x@q@x/2)<=Mnorm*h*h/2+1e-8
        assert np.linalg.norm(vals@G-q@x)<=3*h*Mnorm/(2*rho)+1e-8
    for n in range(3,60):
        h=Q(1,n);a=Q(-1,4)/h
        assert h*h/2+a*h**3==h*h/4
        assert abs(a)==Q(n,4)
    return 600

def square(n):
    P=[(i/n,j/n) for i in range(n+1) for j in range(n+1)]
    idx=lambda i,j:i*(n+1)+j
    tris=[]
    for i in range(n):
        for j in range(n):
            tris.extend([(idx(i,j),idx(i+1,j),idx(i+1,j+1)),
                         (idx(i,j),idx(i+1,j+1),idx(i,j+1))])
    inside=[idx(i,j) for i in range(1,n) for j in range(1,n)]
    pos={v:i for i,v in enumerate(inside)};N=len(inside)
    L=np.zeros((N,N));M=L.copy();H=L.copy()
    for T in tris:
        G,l,m,h,A=local([P[i] for i in T])
        for a,u in enumerate(T):
            for b,v in enumerate(T):
                if u in pos and v in pos:
                    i,j=pos[u],pos[v];L[i,j]+=l[a,b];M[i,j]+=m[a,b];H[i,j]+=h[a,b]
    c=eigh(L,M,subset_by_index=[0,3],eigvals_only=True)
    l=eigh(L,H,subset_by_index=[0,3],eigvals_only=True)
    exact=np.array([2,5,5,8])*pi*pi
    h=sqrt2/n
    assert np.all(c>=exact-1e-7)
    assert np.all(l<=c+1e-7) and np.all(l>=c/(1+h*h*c/4)-1e-7)
    return c,l,exact
sqrt2=2**.5
def run():
    rng=Random(601212)
    count=interpolation(rng)
    last=None
    for n in (4,8,12,16,24):
        c,l,ex=square(n)
        err=np.max(abs(c-ex))
        if last is not None:assert err<last
        last=err
    assert max(abs(c-ex)/ex)<.05 and max(abs(l-ex)/ex)<.05
    print(f"DGR12: {count} local Taylor checks, 57 skinny exact models, 5 square meshes/20 spectral estimates; final lambda1 consistent {c[0]:.6f}, lumped {l[0]:.6f}, analytic {ex[0]:.6f} PASS")
if __name__=="__main__":run()
