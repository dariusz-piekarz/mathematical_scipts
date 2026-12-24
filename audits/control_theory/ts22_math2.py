"""TS-22: niezależna weryfikacja stopnia względnego, nawiasów i CLF."""
from collections import Counter
import math
import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1
def lie(a,F,x):
    return sp.expand((sp.Matrix([a]).jacobian(x)*F)[0])
def bracket(F,G,x):
    return (G.jacobian(x)*F-F.jacobian(x)*G).applyfunc(sp.expand)
# Symbolic chain with nonconstant scalar input coefficient and
# nonlinear last component. Independent repeated Lie derivatives
# and bracket matrix calculations.
for n in [2,3,4]:
    xs=sp.symbols("x0:"+str(n));X=sp.Matrix(xs)
    for _ in range(20):
        coeff=list(map(int,rng.integers(-2,3,n)))
        f=sp.Matrix(list(xs[1:])+[sum(c*x*x for c,x in zip(coeff,xs))])
        b=1+xs[0]**2+xs[-1]**2;g=sp.zeros(n,1);g[-1]=b
        h=xs[0];z=[h]
        for j in range(1,n):z.append(lie(z[-1],f,xs))
        for j in range(n-1):check("relative degree zeros",lie(z[j],g,xs)==0)
        check("relative degree coefficient",sp.expand(lie(z[-1],g,xs)-b)==0)
        ad=[g]
        for j in range(1,n):ad.append(bracket(f,ad[-1],xs))
        diag=[]
        for i in range(n):
            for j in range(n-i):
                value=lie(z[j],ad[i],xs)
                target=0 if i+j<n-1 else (-1)**i*b
                check("Lie bracket triangular identity",sp.expand(value-target)==0)
        point=dict(zip(xs,map(float,rng.uniform(-1,1,n))))
        M=np.array(sp.Matrix([[lie(z[j],ad[i],xs) for i in range(n)] for j in range(n)]).subs(point),float)
        check("independence rank",abs(np.linalg.det(M))>.99)
# Rank condition alone insufficient; exact symbolic non-involutivity.
x,y,z=sp.symbols("x y z");xs=(x,y,z)
f=sp.Matrix([y+z*z/2,z,0]);g=sp.Matrix([0,0,1])
h=bracket(f,g,xs);hh=bracket(f,h,xs);b=bracket(g,h,xs)
check("noninvolutive first bracket",h==sp.Matrix([-z,-1,0]))
check("noninvolutive second bracket",hh==sp.Matrix([1,0,0]))
check("noninvolutive obstruction",b==sp.Matrix([-1,0,0]))
check("noninvolutive full rank",abs(sp.Matrix.hstack(g,h,hh).det())==1)
# Exact double chain and numerical independent integration after nonlinear cancellation.
for _ in range(100):
    x0=rng.normal(size=2);v=float(rng.uniform(-2,2));T=float(rng.uniform(.1,2))
    def rhs(t,x):
        u=(v-np.sin(x[0]))/(1+x[0]**2)
        return [x[1],np.sin(x[0])+(1+x[0]**2)*u]
    sol=solve_ivp(rhs,[0,T],x0,rtol=1e-10,atol=1e-11)
    expected=[x0[0]+x0[1]*T+.5*v*T*T,x0[1]+v*T]
    check("feedback linearization trajectory",np.allclose(sol.y[:,-1],expected,atol=1e-8,rtol=1e-8))
# Zero dynamics: exact independent solutions for y=0 and internal exponential.
for _ in range(100):
    eta=float(rng.uniform(-1,1));T=float(rng.uniform(.1,3))
    sol=solve_ivp(lambda t,w:[-w[0],w[0]+w[1]],[0,T],[0,eta],rtol=1e-10,atol=1e-11)
    check("zero dynamics output",abs(sol.y[0,-1])<1e-12)
    check("zero dynamics internal",abs(sol.y[1,-1]-eta*np.exp(T))<1e-8)
# Sontag's formula for multiple controls, near singular coefficients.
def sontag(a,b):
    b=np.asarray(b);q=b@b
    if not q:return np.zeros_like(b)
    r=math.hypot(a,q)
    # stable independent branch
    return -(q/(r-a))*b if a<0 else -((a+r)/q)*b
for _ in range(220):
    m=int(rng.integers(1,5));a=float(rng.uniform(-4,4));b=rng.normal(size=m)
    if rng.random()<.3:b*=float(rng.uniform(1e-5,.01))
    k=sontag(a,b)
    check("CLF derivative identity",abs(a+b@k+math.hypot(a,b@b))<1e-9)
    check("CLF derivative strictly negative",a+b@k<0)
for e in np.geomspace(1e-8,.1,80):
    b=np.array([e,-2*e]);k=sontag(-1.,b)
    check("continuous away from origin b=0",np.linalg.norm(k)<np.linalg.norm(b)**2)
    a=e**2;k=sontag(a,np.array([e]))
    check("small control bound",np.linalg.norm(k)<=3*e+1e-12)
# Skalarna CLF i niezależna kontrola trajektorii i oszacowania.
for x0 in np.linspace(-2,2,100):
    a=x0*x0+x0**4;b=np.array([x0]);u=sontag(a,b)[0]
    expected=-x0*(1+x0*x0+math.sqrt((1+x0*x0)**2+1))
    check("scalar Sontag exact",abs(u-expected)<1e-10)
    def rhs(t,w):
        xx=w[0];uu=-xx*(1+xx*xx+math.sqrt((1+xx*xx)**2+1))
        return [xx+xx**3+uu]
    T=1.5;sol=solve_ivp(rhs,[0,T],[x0],rtol=1e-10,atol=1e-11)
    check("scalar CLF decay",abs(sol.y[0,-1])<=math.exp(-T)*abs(x0)+1e-10)
# Kwadratowa CLF i współrzędne poziomic na ilustracji.
for _ in range(200):
    x,y=rng.uniform(-3,3,2)
    a=(2*x+y)*y;b=x+2*y
    check("quadratic CLF linear feedback",abs((a-b*b)+((x+y)**2+2*y*y))<1e-10)
    if abs(b)>1e-12:
        k=sontag(a,np.array([b]))[0]
        check("quadratic CLF Sontag derivative",a+b*k<0)
for c in [.4,1,2.2,3.8]:
    for t in np.linspace(0,2*np.pi,80):
        q=np.sqrt(c)*np.cos(t)/np.sqrt(3);r=np.sqrt(c)*np.sin(t)
        x=q+r;y=q-r
        check("CLF exact level curve",abs(x*x+x*y+y*y-c)<1e-10)
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
