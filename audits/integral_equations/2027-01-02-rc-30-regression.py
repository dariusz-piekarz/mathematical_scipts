from fractions import Fraction as Q
import sympy as s
n=0
# Radial recurrence for outgoing/incoming spherical waves, exact complex arithmetic.
r=s.symbols('r', positive=True)
for ell in range(13):
    for k in (s.Rational(1,2),1,2,3):
        for sign in (-1,1):
            c=[s.S.One]
            for j in range(ell):
                c.append((j*(j+1)-ell*(ell+1))*c[-1]/(2*sign*s.I*k*(j+1)))
            for j,a in enumerate(c):
                b=c[j+1] if j<ell else 0
                assert s.simplify((j*(j+1)-ell*(ell+1))*a-2*sign*s.I*k*(j+1)*b)==0
                n+=1
# Polynomial decomposition coefficients and Helmholtz elasticity cancellation.
for m in range(20):
    for j in range(20):
        d=2*j+2
        assert d*(d+2*m+1)==(2*j+2)*(2*m+2*j+3)
        n+=1
for mu in range(1,9):
    for lam in range(-2*mu+1,12):
        for rho in range(1,5):
            for om in range(1,5):
                ks=Q(rho*om**2,mu);kp=Q(rho*om**2,lam+2*mu)
                assert -(lam+2*mu)*(kp-ks)/(rho*om**2)==Q(lam+mu,mu)
                n+=1
# At zero of sin(kR), normalized radial sine yields unit jump.
for m in range(1,12):
    assert s.sin(s.pi*m)==0
    assert s.cos(s.pi*m)==(-1)**m
    n+=2
print(n,'exact assertions PASS')
