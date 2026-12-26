"""Exact algebraic regressions for Seifert stabilization and Arf; numerical signature."""
from itertools import product
from random import Random
import numpy as np
import sympy as sp

rng=Random(6012)
t=sp.symbols('t')
for g in range(0,4):
    n=2*g
    J=sp.diag(*([sp.Matrix([[0,1],[-1,0]])]*g)) if g else sp.zeros(0)
    for _ in range(30):
        V=sp.zeros(n)
        for i in range(n):
            V[i,i]=rng.randint(-5,5)
            for j in range(i+1,n):
                V[i,j]=rng.randint(-5,5)
                V[j,i]=V[i,j]-J[i,j]
        M=V+V.T
        arf=sum(int(V[2*i,2*i]*V[2*i+1,2*i+1]) for i in range(g))%2
        assert ((-1)**g*int(M.det())-(1-4*arf))%8==0
        # Gauss sum over all mod-2 vectors.
        total=0
        for w in product((0,1),repeat=n):
            q=sum(w[i]*int(V[i,j])*w[j] for i in range(n) for j in range(n))%2
            total+=(-1)**q
        assert total==2**g*(-1)**arf
        # Evaluate stabilization determinant at several exact values of t.
        for mode in (0,1):
            u=sp.Matrix(n,1,[rng.randint(-4,4) for _ in range(n)])
            v=sp.Matrix(1,n,[rng.randint(-4,4) for _ in range(n)])
            z=rng.randint(-4,4)
            W=sp.zeros(n+2)
            if n:
                W[:n,:n]=V; W[:n,n]=u; W[n,:n]=v
            W[n,n]=z; W[n,n+1]=mode; W[n+1,n]=1-mode
            for value in (0,1,-1,2,-3):
                assert (value*W-W.T).det()==value*(value*V-V.T).det()
        P=sp.expand((t*V-V.T).det())
        assert sp.expand(t**n*P.subs(t,1/t)-P)==0
        assert P.subs(t,1)==1

V=np.array([[1.,0.],[-1.,1.]])
for theta in np.linspace(.001,2*np.pi-.001,1001):
    w=np.exp(1j*theta);c=1-w;r=abs(c)
    H=c*V+np.conjugate(c)*V.T
    eig=np.linalg.eigvalsh(H)
    assert np.max(abs(eig-np.array([r*r-r,r*r+r])))<1e-12
    sig=np.sum(eig>1e-10)-np.sum(eig<-1e-10)
    assert sig==(2 if np.pi/3<theta<5*np.pi/3 else 0)
for theta in (np.pi/3,5*np.pi/3):
    w=np.exp(1j*theta)
    eig=np.linalg.eigvalsh((1-w)*V+(1-w.conjugate())*V.T)
    assert abs(eig[0])<1e-12 and abs(eig[1]-2)<1e-12
print("TWZ06: 120 Arf/Gauss/symmetry tests, 1200 exact stabilized determinants, 1003 LT spectra PASS")
