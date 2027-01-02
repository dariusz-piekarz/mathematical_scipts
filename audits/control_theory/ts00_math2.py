"""Reproducible supplementary checks for the introductory control chapter."""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from collections import Counter
import sympy as sp
rng=np.random.default_rng(2026122400); counts=Counter()
def check(name,condition):
    assert condition,name
    counts[name]+=1
def near(name,x,y,tol=2e-8):
    check(name,np.linalg.norm(x-y)<=tol*max(1,np.linalg.norm(x),np.linalg.norm(y)))
# Independent computations of linear superposition, state feedback and algebraic output feedback.
for j in range(120):
    n=1+j%4;m=1+j%3;p=1+(j//3)%3
    A=rng.normal(size=(n,n))/3; B=rng.normal(size=(n,m))
    C=rng.normal(size=(p,n));D=rng.normal(size=(p,m))/4
    K=rng.normal(size=(m,n));H=rng.normal(size=(m,p))/4
    x1=rng.normal(size=n);x2=rng.normal(size=n)
    u1=rng.normal(size=m);u2=rng.normal(size=m)
    a,b=rng.normal(size=2);x=a*x1+b*x2;u=a*u1+b*u2
    near('superposition state',A@x+B@u,a*(A@x1+B@u1)+b*(A@x2+B@u2))
    near('superposition output',C@x+D@u,a*(C@x1+D@u1)+b*(C@x2+D@u2))
    r=rng.normal(size=m);u=r-K@x
    near('closed state feedback',A@x+B@u,(A-B@K)@x+B@r)
    near('closed state output',C@x+D@u,(C-D@K)@x+D@r)
    M=np.eye(m)+H@D
    v=np.linalg.solve(M,r-H@C@x);y=C@x+D@v
    near('output feedback consistency',v,r-H@y)
    V=np.linalg.solve(M,H@C);W=np.linalg.solve(M,np.eye(m))
    near('output feedback closed state',(A-B@V)@x+B@W@r,A@x+B@v)
    # Feedback law obtained instead by solving simultaneous block system.
    block=np.block([[np.eye(m),H],[-D,np.eye(p)]])
    uv=np.linalg.solve(block,np.r_[r,C@x])
    near('independent block solve',uv,np.r_[v,y])
    # Exact state propagation via augmented matrix exponential and a numerical IVP.
    T=float(rng.uniform(.1,.8))
    def propagate(x,v):
        Z=expm(T*np.block([[A,B],[np.zeros((m,n)),np.zeros((m,m))]]))
        return (Z@np.r_[x,v])[:n]
    near('continuous superposition propagation',propagate(x,a*u1+b*u2),a*propagate(x1,u1)+b*propagate(x2,u2))
# thermal examples: independent numerical ODE and exact held input recurrence.
for j in range(100):
    a=float(rng.uniform(.1,2));b=float(rng.uniform(.2,3))
    T=float(rng.uniform(.1,2));h=float(rng.uniform(0,2));x0=float(rng.normal());v=float(rng.normal())
    x=lambda t:np.exp(-a*t)*x0+b/a*(1-np.exp(-a*t))*v
    sol=solve_ivp(lambda t,z:-a*z+b*v,(0,T),[x0],rtol=1e-10,atol=1e-11)
    near('thermal exact solution',sol.y[0,-1],x(T))
    ad=np.exp(-a*T);bd=b/a*(1-ad);z=x0
    for k in range(4):z=ad*z+bd*v
    near('thermal sample recurrence',np.asarray(z),np.asarray(x(4*T)))
    rr=float(rng.normal());ac=a+b*h
    pred=np.exp(-ac*T)*x0+b*rr/ac*(1-np.exp(-ac*T))
    sol=solve_ivp(lambda t,z:-a*z+b*(rr-h*z),(0,T),[x0],rtol=1e-10,atol=1e-11)
    near('thermal closed loop',sol.y[0,-1],pred)
# optimization: exact expression and constrained minimizer versus numerical convex grid.
for j in range(100):
    x=float(rng.uniform(-3,3));g=float(rng.uniform(.1,3));cap=float(rng.uniform(.1,2))
    u=float(rng.normal());star=-x/(1+g)
    def f(u):return (x+u)**2+g*u*u
    near('one step completion',np.asarray(f(u)),np.asarray((1+g)*(u-star)**2+g*x*x/(1+g)))
    clipped=np.clip(star,-cap,cap)
    check('constrained convex minimum',f(clipped)<=min(f(v) for v in np.linspace(-cap,cap,143))+1e-10)
    check('unconstrained convex minimum',f(star)<=f(u)+1e-10)
# exact illustrative edge cases.
for k in range(30):
    x=sp.Rational(0)
    for _ in range(k):x=x/2+1
    check('exact sampled thermal example',x==2*(1-sp.Rational(1,2)**k))
check('singular feedback no inverse',sp.Matrix([[0]]).det()==0)
check('one step example open cost', (2-1)**2+1==2)
check('one step example constrained cost', (2-sp.Rational(1,2))**2+sp.Rational(1,4)==sp.Rational(5,2))
A=sp.diag(sp.Rational(1,2),sp.Rational(1,3));B=sp.Matrix([1,0]);C=sp.Matrix([[1,0]])
check('unreachable state example',sp.Matrix.hstack(B,A*B).rank()==1)
check('unobservable state example',sp.Matrix.vstack(C,C*A).rank()==1)
for name,n in sorted(counts.items()):print(f'{name}: {n}')
print('PASS',sum(counts.values()),'individual assertions')
