"""Finite exact convolution and differential identities, numerical lateral sums."""
from fractions import Fraction as F
from math import factorial
import mpmath as mp
count=0
for j in range(0,51):
    for k in range(0,51):
        # integral u^j(1-u)^k by binomial expansion
        beta=sum(F((-1)**l*factorial(k),factorial(l)*factorial(k-l)*(j+l+1)) for l in range(k+1))
        assert beta==F(factorial(j)*factorial(k),factorial(j+k+1));count+=1
        assert beta*(j+k+1)/factorial(j)/factorial(k)==F(1,factorial(j+k));count+=1
for n in range(1,151):
    a=factorial(n);prev=factorial(n-1)
    assert a-n*prev==0;count+=1
    assert (-1)**n*a+n*(-1)**(n-1)*prev==0;count+=1
# Lacunary divisibility and bound on finite coefficient sums.
for n in range(0,2000):
    c=sum(F(1,2**m) for m in range(1,15) if n%factorial(m)==0)
    assert 0<=c<1;count+=1
# Explicit derivative identity of h=z^{-1} exp(-1/z):
for z in [F(i,j) for i in range(1,30) for j in range(1,17)]:
    logder=-1/z+1/(z*z)
    assert z*z*logder==1-z;count+=1
mp.mp.dps=75
num=0
for z in [mp.mpf('.12'),mp.mpf('.25'),mp.mpf('.5'),mp.mpc('.3','.07')]:
    def lateral(angle):
        e=mp.exp(1j*angle)
        return e/z*mp.quad(lambda t:mp.exp(-e*t/z)/(1-e*t),[0,.5,1,2,mp.inf])
    jump=2*mp.pi*1j*mp.exp(-1/z)/z
    eta=mp.mpf('.3')
    plus,minus=lateral(eta),lateral(-eta)
    assert abs((plus-minus)/jump-1)<mp.mpf('1e-60');num+=1
    assert abs(lateral(mp.mpf('.55'))-plus)<mp.mpf('1e-65');num+=1
    assert abs(lateral(mp.mpf('-.55'))-minus)<mp.mpf('1e-65');num+=1
    if not mp.im(z):
        f=mp.quad(lambda t:mp.exp(-t)/(1+z*t),[0,mp.inf])
        via=1/z*mp.quad(lambda t:mp.exp(-t/z)/(1+t),[0,mp.inf])
        assert abs(f-via)<mp.mpf('1e-65');num+=1
# Sum product via convolution of B1(t)=1 and B2(t)=exp(ct), H'=exp(ct).
for c in [mp.mpf('.25'),mp.mpf('-1.5')]:
    for z in [mp.mpf('.1'),mp.mpf('.2')]:
        v=1/z*mp.quad(lambda t:mp.exp(-t/z+c*t),[0,mp.inf])
        assert abs(v-1/(1-c*z))<mp.mpf('1e-65');num+=1
print(count,'exact assertions; ',num,'numerical spot checks PASS')
