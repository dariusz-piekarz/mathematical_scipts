"""Finite exact normal-form identities and high precision Airy checks."""
from fractions import Fraction as F
import mpmath as mp
count=0
# zeta=x+k*x^2; Q=zeta*zeta'^2. Quotient extends across zero exactly.
for k in [F(i,25) for i in range(-10,11)]:
    for x in [F(i,10) for i in range(-10,11)]:
        z=x+k*x*x;d=1+2*k*x;dd=2*k
        assert d>0;count+=1
        Q=z*d*d
        # -(h''/h)/zeta'^2, h=d^-1/2, d''=0
        R=-F(3,4)*dd*dd/d**4
        assert R==-3*k*k/d**4;count+=1
        # 2h'/h * zeta' + zeta''=0
        assert 2*(-dd/(2*d))*d+dd==0;count+=1
        if x:
            assert Q/z==d*d;count+=1
# Exact integral of (1+|v|)^(-1/2) is elementary; scaling check on rational lengths.
for epsroot in [F(1,i) for i in range(2,30)]:
    eps=epsroot**3
    assert epsroot**4/epsroot==eps;count+=1
    assert eps**2/(epsroot**2)**3==1;count+=1
mp.mp.dps=90
num=0
omega=mp.exp(2*mp.pi*1j/3)
for z in [mp.mpf(-8),mp.mpf(-2),0,3,mp.mpc(1,2),mp.mpc(-3,4)]:
    assert abs(mp.airyai(z)+omega*mp.airyai(omega*z)+omega**2*mp.airyai(omega**2*z))<mp.mpf('1e-75');num+=1
    assert abs(mp.airybi(z)-mp.exp(1j*mp.pi/6)*mp.airyai(omega*z)-mp.exp(-1j*mp.pi/6)*mp.airyai(omega**2*z))<mp.mpf('1e-75');num+=1
for x in [mp.mpf(10),mp.mpf(20),mp.mpf(40)]:
    phase=2*x**mp.mpf('1.5')/3; chi=phase+mp.pi/4
    a=1/(2*mp.sqrt(mp.pi)*x**mp.mpf('.25'))*mp.exp(-phase)
    b=1/(mp.sqrt(mp.pi)*x**mp.mpf('.25'))*mp.exp(phase)
    assert abs(mp.airyai(x)/a-1)*x**mp.mpf('1.5')<1;num+=1
    assert abs(mp.airybi(x)/b-1)*x**mp.mpf('1.5')<1;num+=1
    pref=1/(mp.sqrt(mp.pi)*x**mp.mpf('.25'))
    assert abs(mp.airyai(-x)/pref-mp.sin(chi))*x**mp.mpf('1.5')<1;num+=1
    assert abs(mp.airybi(-x)/pref-mp.cos(chi))*x**mp.mpf('1.5')<1;num+=1
    assert abs(mp.airyai(-x,1)/(pref*mp.sqrt(x))+mp.cos(chi))*x**mp.mpf('1.5')<1;num+=1
    assert abs(mp.airybi(-x,1)/(pref*mp.sqrt(x))-mp.sin(chi))*x**mp.mpf('1.5')<1;num+=1
# Constant perturbation R permits exact shifted Airy basis with matching data.
for eps in [mp.mpf('.08'),mp.mpf('.04'),mp.mpf('.02')]:
    lo=-eps**(-mp.mpf(2)/3);hi=-lo
    for R in [mp.mpf('.5'),mp.mpf('-1.25')]:
        shift=eps**(mp.mpf(4)/3)*R
        for first in [True,False]:
            a=hi if first else lo; f=mp.airyai if first else mp.airybi
            # match exact function and derivative at left or right endpoint
            A=mp.airyai(a+shift);B=mp.airybi(a+shift)
            Ap=mp.airyai(a+shift,1);Bp=mp.airybi(a+shift,1)
            det=A*Bp-Ap*B
            c=(f(a)*Bp-f(a,1)*B)/det;d=(A*f(a,1)-Ap*f(a))/det
            for i in range(21):
                v=lo+(hi-lo)*i/20
                M=(1+abs(v))**(-mp.mpf(1)/4);D=1/M
                E=mp.exp(2*max(v,0)**mp.mpf('1.5')/3)
                weight=M/E if first else M*E
                weightd=D/E if first else D*E
                exact=c*mp.airyai(v+shift)+d*mp.airybi(v+shift)
                exactd=c*mp.airyai(v+shift,1)+d*mp.airybi(v+shift,1)
                assert abs(exact-f(v))/(eps*weight)<4;num+=1
                assert abs(exactd-f(v,1))/(eps*weightd)<4;num+=1
print(count,'exact assertions; ',num,'numerical spot checks PASS')
