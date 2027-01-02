"""Exact surgery relation matrices and cyclic-cover homology regression."""
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
from random import Random
from math import gcd

rng=Random(1301)
t=sp.symbols('t')
for r in range(1,5):
    for _ in range(25):
        lk=sp.zeros(r)
        for i in range(r):
            for j in range(i):
                lk[i,j]=lk[j,i]=rng.randint(-3,3)
        pq=[]
        for i in range(r):
            while True:
                p,q=rng.randint(-5,5),rng.randint(-5,5)
                if gcd(p,q)==1:
                    pq.append((p,q));break
        # Full Mayer-Vietoris presentation in 2r variables.
        M=sp.zeros(2*r)
        A=sp.zeros(r)
        for i,(p,q) in enumerate(pq):
            sol=next((x,y) for x in range(-10,11) for y in range(-10,11) if p*y-q*x==1)
            x,y=sol
            A[:,i]=q*lk[:,i];A[i,i]=p
            M[:r,i]=A[:,i]
            M[:r,r+i]=y*lk[:,i];M[i,r+i]=x
            M[r+i,r+i]=-1
        S=smith_normal_form(M,domain=ZZ)
        T=smith_normal_form(A,domain=ZZ)
        diag=lambda D:sorted(abs(int(D[i,i])) for i in range(D.rows) if abs(D[i,i]) != 1)
        assert diag(S)==diag(T)

V_T=sp.Matrix([[1,0],[-1,1]])
V_8=sp.Matrix([[1,0],[-1,-1]])
for V in (V_T,V_8):
    delta=sp.expand((t*V-V.T).det())
    for d in range(2,13):
        P=sp.zeros(d)
        for k in range(d):P[(k+1)%d,k]=1
        M=sp.kronecker_product(V,P)-sp.kronecker_product(V.T,sp.eye(d))
        res=sp.resultant(t**d-1,delta,t)
        assert M.det()==res
        if V==V_T and d in (2,3,6):
            D=smith_normal_form(M,domain=ZZ)
            nonunit=[abs(int(D[i,i])) for i in range(D.rows) if abs(D[i,i])!=1]
            assert sorted(nonunit)=={2:[3],3:[2,2],6:[0,0]}[d]
print("TWZ13: 100 rational surgery presentations/SNF, 22 cyclic cover resultants, trefoil d=2,3,6 group structures PASS")
