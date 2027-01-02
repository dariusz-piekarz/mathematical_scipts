"""Finite exact convolution/resurgence and differential-transseries identities."""
from fractions import Fraction as F
from math import factorial, comb
import mpmath as mp
count=0
for n in range(0,200):
    # derivative of -2 log(1-x)/(2-x)
    analytic=(n+1)*sum(F(1,k*2**(n+1-k)) for k in range(1,n+2))
    exact=sum(F(factorial(k)*factorial(n-k),factorial(n)) for k in range(n+1))
    assert analytic==exact;count+=1
# Exact Stokes translation in polynomial coefficients.
for m in range(1,21):
    for u in range(-10,11):
        for j in range(-6,7):
            assert (u+j)**m-u**m==sum(comb(m,k)*u**(m-k)*j**k for k in range(1,m+1));count+=1
# Formal derivation: represent monomials by rank-three exponents.
def D(a):
    m,n,k=a
    return {i:c for i,c in [(a,-m),((m,n+1,k),-n),((m,n+1,k+1),-k)] if c}
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
for m in range(-3,4):
    for n in range(-3,4):
        for k in range(-3,4):
            a=(m,n,k)
            for b in [(1,0,0),(0,1,0),(0,0,1),(-1,2,-3),(3,-1,2)]:
                rhs={}
                for x,c in D(a).items():rhs[plus(x,b)]=rhs.get(plus(x,b),0)+c
                for x,c in D(b).items():rhs[plus(a,x)]=rhs.get(plus(a,x),0)+c
                assert {x:c for x,c in rhs.items() if c}==D(plus(a,b));count+=1
for n in range(1,300):
    assert factorial(n)-n*factorial(n-1)==0;count+=1
    assert (-1)**n*factorial(n)+n*(-1)**(n-1)*factorial(n-1)==0;count+=1
assert D((1,-1,0))=={(1,-1,0):-1,(1,0,0):1};count+=1
# Explicitly check local convolution on complex points and the monodromy.
mp.mp.dps=75
num=0
for z in [mp.mpf('.1'),mp.mpf('.4'),mp.mpc('.2','.3'),mp.mpc('-.5','.2')]:
    convolution=lambda v:v*mp.quad(lambda u:1/(1-u*v)/(1-(1-u)*v),[0,1])
    H=-2*mp.log(1-z)/(2-z)
    assert abs(convolution(z)-H)<mp.mpf('1e-70');num+=1
    derived=2/(1-z)/(2-z)-2*mp.log(1-z)/(2-z)**2
    assert abs(mp.diff(convolution,z)-derived)<mp.mpf('1e-68');num+=1
    continued=2/(1-z)/(2-z)-2*(mp.log(1-z)+2*mp.pi*1j)/(2-z)**2
    assert abs(continued-derived+4*mp.pi*1j/(2-z)**2)<mp.mpf('1e-70');num+=1
# Shift of the actual square lateral sum, evaluated via contour integrals.
for z in [mp.mpf('.15'),mp.mpf('.3'),mp.mpf('.6')]:
    def lateral(theta):
        e=mp.exp(1j*theta)
        return e/z*mp.quad(lambda t:mp.exp(-e*t/z)/(1-e*t),[0,.5,1,2,mp.inf])
    gp,gm=lateral(mp.mpf('.4')),lateral(mp.mpf('-.4'))
    J=2*mp.pi*1j*mp.exp(-1/z)/z
    assert abs(gp**2-gm**2-2*gm*J-J**2)<mp.mpf('1e-65');num+=1
    assert abs(mp.im((gp+gm)/2))<mp.mpf('1e-70');num+=1
print(count,'exact assertions; ',num,'numerical spot checks PASS')
