"""TS-13: niezależna weryfikacja równań, miejsc pierwiastkowych i realizacji."""
from collections import Counter
import math
import numpy as np
from scipy.optimize import linear_sum_assignment
import sympy as sp

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name,condition):
    if not bool(condition):
        raise AssertionError(name)
    counts[name]+=1

s=sp.Symbol("s")
# Zera zadane przez czynniki: test znaku na osi i parametru.
for _ in range(160):
    n=int(rng.integers(2,7)); m=int(rng.integers(0,n))
    poles=list(map(int,rng.choice(np.arange(-10,-1),size=n,replace=True)))
    zeros=list(map(int,rng.choice(np.arange(1,10),size=m,replace=True)))
    c=int(rng.choice([-3,-2,1,2]))
    a=sp.prod(s-r for r in poles); b=sp.sympify(c*sp.prod(s-r for r in zeros))
    for x in [sp.Rational(-21,2),sp.Rational(-7,2),sp.Rational(1,2),sp.Rational(15,2)]:
        ax=a.subs(s,x); bx=b.subs(s,x)
        k=-ax/bx
        N=sum(bool(t>x) for t in poles+zeros)
        expected=(c>0 and N%2==1) or (c<0 and N%2==0)
        check("real axis sign",bool(k>0)==expected)
        check("parameter reconstructs root",ax+k*bx==0)
# Asymptoty: dwa odrębne duże parametry rho, także pary sprzężone
# oraz liczniki stopnia zero. Obliczamy pierwiastki wielomianu
# w znormalizowanej zmiennej, niezależnie od wzoru asymptotycznego.
for _ in range(130):
    n=int(rng.integers(2,7)); m=int(rng.integers(0,n)); r=n-m
    ap=rng.uniform(-1.6,-.2,n).astype(complex)
    bp=np.linspace(.25,1.75,m).astype(complex)
    if n>=2 and rng.random()<.6:
        t=float(rng.uniform(-1.5,-.2)); u=float(rng.uniform(.2,1))
        ap[:2]=[complex(t,u),complex(t,-u)]
    if m>=2 and rng.random()<.6:
        t=float(rng.uniform(.3,1.2)); u=float(rng.uniform(.2,1))
        bp[:2]=[complex(t,u),complex(t,-u)]
    c=float(rng.choice([-2,-1,.7,1.8]))
    a=np.poly(ap).real; b=c*np.atleast_1d(np.poly(bp)).real
    center=(ap.sum()-bp.sum()).real/r
    mu=np.roots(np.r_[1.,np.zeros(r-1),c])
    errors=[]
    for rho in [1000.,10000.]:
        coeff=a/rho**np.arange(n+1)
        coeff[r:]+=b/rho**np.arange(m+1)
        w=np.roots(coeff)
        ii,jj=linear_sum_assignment(abs(w[:,None]-mu[None,:]))
        err=np.max(abs(rho*w[ii]-(center+rho*mu[jj])))
        errors.append(err)
        check("escaping roots scale",np.max(abs(w[ii]-mu[jj]))<.08)
    check("asymptote correction decreases",errors[1]<.28*errors[0]+1e-7)
    if m:
        # Na rozłącznych dyskach o promieniach delta_i wyznaczamy
        # jawne oszacowanie max |a| / min |b| z rozkładów na czynniki.
        # Dobór k zależy od separacji zer i nie zakłada, że ten sam
        # duży parametr wystarcza dla wszystkich wielomianów.
        bounds=[]; deltas=[]
        for i,z in enumerate(bp):
            dist=abs(z-np.delete(bp,i))
            delta=min(.04,float(dist.min())/4) if len(dist) else .04
            lower=abs(c)*delta*np.prod(dist-delta)
            upper=np.prod(abs(z-ap)+delta)
            bounds.append(upper/lower); deltas.append(delta)
        k=max(1e4,10*max(bounds))
        coeff=a/k; coeff[r:]+=b
        roots=np.roots(coeff)
        ui,uj=linear_sum_assignment(abs(roots[:,None]-bp[None,:]))
        for i,j in zip(ui,uj):
            check("finite root in Rouché disk",abs(roots[i]-bp[j])<deltas[j])
# Dokładny przykład kwadratowy i kubiczny.
for k in np.r_[np.linspace(0,2,100),np.linspace(2,100,100)]:
    z=np.roots([1,2,k]); expected=np.array([-1+np.lib.scimath.sqrt(1-k),-1-np.lib.scimath.sqrt(1-k)])
    d=abs(z[:,None]-expected[None,:]); i,j=linear_sum_assignment(d)
    check("quadratic roots",np.max(d[i,j])<1e-7)
    if k>0: check("quadratic stability",np.max(z.real)<0)
for x in np.linspace(1/math.sqrt(3),3,200):
    y=math.sqrt(max(0,3*x*x-1)); z=-2+x+1j*y; k=8*x**3-2*x
    check("cubic locus complex",abs((z+1)*(z+2)*(z+3)+k)<1e-10)
    check("cubic positive parameter",k>0)
for k in np.linspace(0,120,241):
    z=np.roots([1,6,11,6+k])
    if k!=60: check("cubic stability",(np.max(z.real)<0)==(k<60))
    else: check("cubic boundary",np.min(abs(z.real))<1e-10)
check("cubic double derivative",(sp.diff((s+1)*(s+2)*(s+3),s).subs(s,-2+sp.sqrt(3)/3)).simplify()==0)
# Filtrowany PID: z macierzy stanu i niezależnej transmitancji.
for _ in range(100):
    kp,ki,kd=map(int,rng.integers(-4,5,size=3))
    tf=sp.Rational(int(rng.integers(1,7)),int(rng.integers(1,7)))
    A=sp.diag(0,-1/tf); B=sp.Matrix([1,1/tf]); C=sp.Matrix([[ki,-kd/tf]])
    D=kp+kd/tf
    G=sp.cancel(D+(C*(s*sp.eye(2)-A).inv()*B)[0])
    check("PID realization",sp.cancel(G-(kp+ki/s+kd*s/(1+tf*s)))==0)
    check("PID controllability",sp.Matrix.hstack(B,A*B).det()==-1/tf**2)
    check("PID observability",sp.Matrix.vstack(C,C*A).det()==ki*kd/tf**2)
    # P=1/(s+p)^2, jawne równania czterech stanów po zamknięciu.
    p=int(rng.integers(1,6))
    # (x1,x2) plant: x1'=x2, x2'=-p² x1-2p x2+u, y=x1
    # e=-x1; u=D e + ki*xi - kd/tf*v.
    Ac=sp.Matrix([[0,1,0,0],[-p*p-D,-2*p,ki,-kd/tf],[-1,0,0,0],[-1/tf,0,0,-1/tf]])
    expected=sp.expand((s+p)**2*s*(s+1/tf)+(kp*tf+kd)*s*s/tf+(kp+ki*tf)*s/tf+ki/tf)
    check("PID full characteristic",sp.expand(Ac.charpoly(s).as_expr()-expected)==0)
    if ki and kd:
        check("PID minimal denominator",sp.degree(sp.denom(G),s)==2)
# PI: równowaga obliczona bezpośrednio i niezależne spektrum.
for _ in range(160):
    a=float(rng.uniform(.1,6)); kp=float(rng.uniform(0,7)); ki=float(rng.uniform(.1,8)); r0=float(rng.uniform(-5,5))
    A=np.array([[-(a+kp),ki],[-1.,0.]])
    B=np.array([kp,1.]); X=np.linalg.solve(A,-B*r0)
    check("PI tracking",abs(X[0]-r0)<1e-10)
    check("PI integral equilibrium",abs(X[1]-a*r0/ki)<1e-10)
    check("PI stability",np.max(np.linalg.eigvals(A).real)<0)
# Hurwitz quartic and independent roots.
H=sp.Matrix([[4,7,0,0],[1,9,2,0],[0,4,7,0],[0,1,9,2]])
check("PID Hurwitz determinants",[H[:i,:i].det() for i in range(1,5)]==[4,29,171,342])
check("PID example stability",np.max(np.roots([1,4,9,7,2]).real)<0)
# Stan z nasyceniem: przypadek od początku na górnym ograniczeniu,
# dokładne rozwiązanie i liniowe dolne oszacowanie stanu.
for _ in range(100):
    a,U,ki=map(float,rng.uniform(.2,4,3))
    r0=U/a+float(rng.uniform(.1,3)); x0=U/a-float(rng.uniform(0,4))
    xi0=U/ki+float(rng.uniform(0,2)); t=float(rng.uniform(0,20))
    x=U/a+(x0-U/a)*np.exp(-a*t)
    xi=xi0+(r0-U/a)*t-(x0-U/a)*(1-np.exp(-a*t))/a
    check("saturation state bound",x<=U/a+1e-12)
    check("windup lower bound",xi>=xi0+(r0-U/a)*t-1e-12)
    check("saturation remains active",ki*xi>=U-1e-12)
for key,val in sorted(counts.items()):
    print(f"{key}: {val}")
print("PASS",sum(counts.values()),"individual assertions")
