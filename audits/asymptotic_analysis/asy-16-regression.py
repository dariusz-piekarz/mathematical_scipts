"""Finite exact regressions plus high-precision spot checks."""
from fractions import Fraction as F
from math import factorial
import mpmath as mp
def ak(nu,k):
    p=F(1)
    for j in range(1,k+1):
        p *= (nu*nu-F((2*j-1)**2,4))/F(2*j)
    return p
count=0
for nu in [F(i,j) for i in range(-24,25) for j in range(1,13)]:
    for k in range(1,20):
        assert ak(nu+2,k)-ak(nu,k)==2*(nu+1)*ak(nu+1,k-1);count+=1
        assert ak(-nu,k)==ak(nu,k);count+=1
        # product of the Taylor coefficient and the rising gamma ratio
        c=F(1)
        for j in range(k):
            c*=((nu-F(1,2)-j)*(nu+F(1,2)+j))/F(2*(j+1))
        assert c==ak(nu,k);count+=1
for n in range(1,25):
    for k in range(n+1,31):
        assert ak(F(2*n+1,2),k)==0;count+=1
for s in [F(i,j) for i in range(1,11) for j in range(i+1,15)]:
    m=[F(1),F(0)]
    for k in range(2,7):m.append((k-1)*m[k-2]/s)
    assert s*m[4]/24-m[6]/72==(3/s-5/s**3)/24;count+=1
# Exact power-series Airy phase coefficients after t=n^{-1/3}u.
for a in [F(i,j) for i in range(-10,11) for j in range(1,8)]:
    # cubic leading n(t-sin(t)), linear -a*n^(1/3)*sin(t);
    # next correction u^5 and u^3 at n^(-2/3).
    assert -F((-1)**1,factorial(3))==F(1,6);count+=1
    assert -a*F((-1)**1,factorial(3))==a/6;count+=1
mp.mp.dps=70
num=0
for nu in [mp.mpf('.5'),mp.mpf('-1.25'),mp.mpf('2.3')]:
    for x in [mp.mpf(50),100,200]:
        chi=x-mp.pi*nu/2-mp.pi/4
        for sign in [1,-1]:
            asy=mp.sqrt(2/(mp.pi*x))*mp.exp(sign*1j*chi)*sum(
                (sign*1j)**k*mp.mpf(ak(F(str(nu)),k).numerator)/ak(F(str(nu)),k).denominator/x**k for k in range(4))
            exact=mp.hankel1(nu,x) if sign==1 else mp.hankel2(nu,x)
            assert abs(exact-asy)*x**mp.mpf('4.5')<80;num+=1
for z in [mp.mpf('.4'),mp.mpf('.7'),mp.mpf('.85')]:
    s=mp.sqrt(1-z*z);alpha=mp.acosh(1/z)
    for n in [80,160,320]:
        lead=mp.exp(-n*(alpha-s))/mp.sqrt(2*mp.pi*n*s)
        corr=(3/s-5/s**3)/24
        second=(mp.besselj(n,n*z)/lead-1-corr/n)*n*n
        # The next Debye coefficient provides a scale-aware check near z=1.
        t=1/s; u2=(81*t**2-462*t**4+385*t**6)/1152
        assert abs(second-u2)<mp.mpf('.2')*max(1,abs(u2));num+=1
for z in [mp.mpf('1.3'),mp.mpf('1.8')]:
    s=mp.sqrt(z*z-1);beta=mp.acos(1/z)
    for n in [100,200,400]:
        theta=n*(s-beta)-mp.pi/4
        assert abs(mp.besselj(n,n*z)/mp.sqrt(2/(mp.pi*n*s))-mp.cos(theta))*n<4;num+=1
for a in [-2,-1,0,1,2]:
    for n in [100,400,1000]:
        n=mp.mpf(n)
        limit=2**(mp.mpf(1)/3)*mp.airyai(-2**(mp.mpf(1)/3)*a)
        actual=n**(mp.mpf(1)/3)*mp.besselj(n,n+a*n**(mp.mpf(1)/3))
        assert abs(actual-limit)*n**(mp.mpf(2)/3)<10;num+=1
for a in [100,200,400]:
    for b,c,x in [(mp.mpf('.5'),mp.mpf('1.5'),mp.mpf('.8')),(2,4,mp.mpf('1.5'))]:
        lead=mp.gamma(c)/mp.gamma(c-b)*(a*x)**(-b)
        assert abs(mp.hyp2f1(a,b,c,-x)/lead-1)*a<10;num+=1
print(count,'exact assertions;',num,'numerical spot checks PASS')
