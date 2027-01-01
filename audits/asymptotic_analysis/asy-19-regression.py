"""Finite exact regressions and independent numerical orbit comparisons."""
from fractions import Fraction as F
from math import comb, factorial
import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
def moment(c,s):
    if c%2 or s%2:return F(0)
    k,l=c//2,s//2
    return F(factorial(2*k)*factorial(2*l),4**(k+l)*factorial(k)*factorial(l)*factorial(k+l))
count=0
for a in [F(i,j) for i in range(-9,10) for j in range(1,7)]:
    for b in [F(i,3) for i in range(-10,11)]:
        # g=(1-y^2)y', y=a cos+b sin, y'=-a sin+b cos.
        fa=a*moment(0,2)-b*moment(1,1)
        fb=-a*moment(1,1)+b*moment(2,0)
        for k in range(3):
            u2=comb(2,k)*a**(2-k)*b**k
            fa-=u2*(a*moment(2-k,k+2)-b*moment(3-k,k+1))
            fb-=u2*(-a*moment(3-k,k+1)+b*moment(4-k,k))
        r2=a*a+b*b
        assert fa==F(1,2)*(1-r2/4)*a;count+=1
        assert fb==F(1,2)*(1-r2/4)*b;count+=1
for A in [F(i,j) for i in range(1,40) for j in range(1,9)]:
    w1=3*A*A/8
    # zero secular coefficient 2A w1 - 3 A^3/4
    assert 2*A*w1-F(3,4)*A**3==0;count+=1
    # derivative operator applied to third harmonic solution.
    assert (1-9)*A**3/32==-A**3/4;count+=1
    t1=-F(1,2)*A*A/2*(1+moment(0,2))
    t2=F(3,8)*A**4/4*(1+2*moment(0,2)+moment(0,4))
    assert t1==-F(3,8)*A*A;count+=1
    assert t2==F(57,256)*A**4;count+=1
    assert t1*t1-t2==-F(21,256)*A**4;count+=1
mp.mp.dps=75
num=0
for A in [mp.mpf('.5'),mp.mpf(1),mp.mpf('1.5')]:
    for eps in [mp.mpf('.04'),mp.mpf('.02'),mp.mpf('-.02')]:
        T=4*mp.quad(lambda s:(1+eps*A*A/2*(1+mp.sin(s)**2))**(-mp.mpf('.5')),[0,mp.pi/2])
        t2=2*mp.pi*(1-mp.mpf(3)/8*A*A*eps+mp.mpf(57)/256*A**4*eps**2)
        assert abs(T-t2)/abs(eps)**3<20;num+=1
# Compare long-time averaged van der Pol with integrations at strict tolerances.
for initial in [(1.,0.),(.3,.4),(2.4,-.4)]:
    r0=np.linalg.norm(initial)
    for eps in [.04,.02,.01]:
        t=np.linspace(0,2/eps,1001)
        s=solve_ivp(lambda t,p:(p[1],-p[0]+eps*(1-p[0]**2)*p[1]),(0,2/eps),initial,t_eval=t,rtol=2e-11,atol=2e-12)
        assert s.success
        r=2/np.sqrt(1+(4/r0**2-1)*np.exp(-eps*t))
        approx=(r/r0)*(initial[0]*np.cos(t)+initial[1]*np.sin(t))
        approx_v=(r/r0)*(-initial[0]*np.sin(t)+initial[1]*np.cos(t))
        assert np.max(np.abs(s.y[0]-approx))<8*eps;num+=1
        assert np.max(np.abs(s.y[1]-approx_v))<8*eps;num+=1
for eps in [.05,.02,.01]:
    A=1.;t=np.linspace(0,2/eps,501)
    s=solve_ivp(lambda t,p:(p[1],-p[0]-eps*p[0]**3),(0,2/eps),(A,0),t_eval=t,rtol=2e-11,atol=2e-12)
    tau=(1+3*A*A*eps/8)*t
    ans=A*np.cos(tau)+eps*A**3/32*(np.cos(3*tau)-np.cos(tau))
    assert s.success and np.max(np.abs(s.y[0]-ans))<eps;num+=1
print(count,'exact assertions;',num,'numerical spot checks PASS')
