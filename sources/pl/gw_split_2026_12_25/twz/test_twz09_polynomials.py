"""Exact HOMFLY-PT and Dubrovnik two-strand recurrence/specialization tests."""
import sympy as sp
from collections import Counter

a,z,A=sp.symbols('a z A', nonzero=True)
p=[(a-a**-1)/z,sp.Integer(1)]
T=[1+(a-a**-1)/z,a]
for n in range(2,15):
    p.append(sp.expand(a**-2*p[-2]+a**-1*z*p[-1]))
    T.append(sp.expand(T[-2]+z*(T[-1]-a**(-(n-1)))))
F=[sp.expand(a**(-n)*v) for n,v in enumerate(T)]
delta=-A**2-A**-2

def jones_braid(n):
    if n==0:return delta
    bn=sp.expand(A**n*delta+sum((-A**-3)**j*A**(n-2-j) for j in range(n)))
    return sp.expand((-A**3)**(-n)*bn)

for n in range(15):
    jp=jones_braid(n)
    # P(a=t^-1,z=t^1/2-t^-1/2), t=A^-4.
    assert sp.cancel(p[n].subs({a:A**4,z:A**-2-A**2})-jp)==0
    assert sp.cancel(F[n].subs({a:-A**3,z:A-A**-1})-jp)==0
    # Mirror yields A->A^-1.
    pm=p[n].subs({a:a**-1,z:-z},simultaneous=True)
    fm=F[n].subs({a:a**-1,z:-z},simultaneous=True)
    assert sp.cancel(pm.subs({a:A**4,z:A**-2-A**2})-jp.subs(A,1/A))==0
    assert sp.cancel(fm.subs({a:-A**3,z:A-A**-1})-jp.subs(A,1/A))==0
    m=1 if n%2 else 2
    for term in sp.Add.make_args(sp.expand(p[n])):
        powers=term.as_powers_dict()
        assert powers.get(a,0)%2==powers.get(z,0)%2==(m-1)%2
        assert powers.get(z,0)>=1-m
    assert sp.cancel(F[n]*a**n-T[n])==0

assert sp.expand(p[3])==2/a**2-1/a**4+z**2/a**2
assert sp.expand(p[2].subs(a,1))==z
assert sp.expand(p[3].subs(a,1))==1+z**2
# Regular change of convention on unlinks, any m.
dD=F[0]
dK=(a+a**-1)/z-1
for m in range(1,11):
    assert sp.cancel((-1)**(m-1)*dK.subs({a:sp.I*a,z:-sp.I*z})**(m-1)-dD**(m-1))==0
print("TWZ09: 15 two-strand recurrences, 60 Jones/mirror specializations, parity/degree, 10 unlink convention checks PASS")
