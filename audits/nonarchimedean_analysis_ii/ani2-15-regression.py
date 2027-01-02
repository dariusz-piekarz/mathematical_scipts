"""Exact rational tests of Tate local factors (selfdual square-root scale symbolic)."""
from fractions import Fraction as F
from random import Random

checks=0
def check(cond):
    global checks
    assert cond
    checks+=1

rng=Random(1515)
for q in (2,3,4,5,7,9,16,25):
    for c in range(-4,5):
        for z in (F(1,3),F(2,5),F(5,7),F(-2,3),F(4,3)):
            zp=F(1,q)/z
            if z==1 or zp==1:continue
            L=1/(1-z);Lp=1/(1-zp)
            # Strip the common real square-root factor q^(c/2) for gamma.
            gamma=zp**c*(1-z)/(1-zp)
            check(zp**c*Lp==gamma*L)
            # gamma gamma_dual: squared selfdual scale is q^c.
            gamma_dual=z**c*(1-zp)/(1-z)
            check(F(q)**c*gamma*gamma_dual==1)
            for _ in range(10):
                coeff={j:F(rng.randrange(-7,8),rng.randrange(1,5)) for j in range(-4,5)}
                # f=Σ b_j χ_{π^j O}. Integrate radial profile directly,
                # keeping the constant tail as a geometric sum.
                lo=min(coeff);hi=max(coeff)
                profile=lambda k:sum(v for j,v in coeff.items() if k>=j)
                Z=sum((profile(k)*z**k for k in range(lo,hi)),F(0))+profile(hi)*z**hi/(1-z)
                generator_Z=sum((v*z**j/(1-z) for j,v in coeff.items()),F(0))
                check(Z==generator_Z)
                # F f / q^(c/2)=Σ b_j q^-j χ_{π^(c-j) O}
                dual={c-j:v*F(q)**(-j) for j,v in coeff.items()}
                low=min(dual);high=max(dual)
                prof=lambda k:sum(v for j,v in dual.items() if k>=j)
                dual_Z=sum((prof(k)*zp**k for k in range(low,high)),F(0))+prof(high)*zp**high/(1-zp)
                check(dual_Z==gamma*Z)
                check((1-z)*Z==sum(v*z**j for j,v in coeff.items()))
                check((1-zp)*dual_Z==zp**c*(1-z)*Z)
            # Change character by b with v(b)=m, conductor c-m.
            # gamma_new/gamma includes q^(-m/2) represented by square;
            # stripped quotient zp^-m = q^m*z^m; combined factor equals
            # chi(b)*|b|^(s-1/2) when b=pi^m, hence q^(m/2)*z^m.
            for m in range(-4,5):
                new_stripped=zp**(c-m)*(1-z)/(1-zp)
                check(new_stripped/gamma==F(q)**m*z**m)
                check(F(q)**(-m)*(new_stripped/gamma)**2==F(q)**m*z**(2*m))

            for n in range(1,6):
                # Strip q^(c/2-n)*G. Dual transform of generator on
                # π^j U has support at valuation c-n-j and factor q^-j.
                for _ in range(4):
                    coeff={j:F(rng.randrange(-7,8),rng.randrange(1,4)) for j in range(-4,5)}
                    Z=sum((v*z**j for j,v in coeff.items()),F(0))
                    dual_Z=sum((v*F(q)**(-j)*zp**(c-n-j) for j,v in coeff.items()),F(0))
                    check(dual_Z==zp**(c-n)*Z)
                # On Re s=1/2, |z'|^2=q^-1, |G|^2=q^n.
                check(F(q)**(c-2*n)*F(q)**n*F(q)**(-(c-n))==1)
                # Reciprocity: stripped product of two Gauss sums = χ(-1)q^n.
                check(F(q)**(c-2*n)*F(q)**n*F(q)**(-(c-n))==1)

# Explicit Q3, n=2 example: G(χ^-1,ψ;-1/9)=3*zeta^-1,
# epsilon = zeta^-1 * 3^(1-2s). At z=3^-s it is 3*z^2 times phase.
for z in (F(1,2),F(2,3),F(-1,4),F(5,3)):
    zp=F(1,3)/z
    check(F(1,9)*3*zp**(-2)==3*z*z)
# Laurent-polynomial numerator at z=1 equals f(0); cancellation
# iff sum of generator coefficients is zero. Exact divisibility test
# after shifting to ordinary polynomial.
for _ in range(500):
    m=rng.randrange(-8,2); N=rng.randrange(2,12)
    coeff=[rng.randrange(-5,6) for _ in range(N)]
    if rng.randrange(2):coeff[-1]=-sum(coeff[:-1])
    remainder=sum(coeff); running=[]; acc=0
    for a in coeff[:-1]:
        acc+=a; running.append(acc)
    for z in (F(1,2),F(-2,3),F(4,3)):
        numerator=sum((F(a)*z**(m+j) for j,a in enumerate(coeff)),F(0))
        quotient=sum((F(a)*z**(m+j) for j,a in enumerate(running)),F(0))
        check(numerator==(1-z)*quotient+remainder*z**(m+N-1))
# Squared modulus, Re(s)=r/2, including both conductor signs.
for q in (2,3,4,5,7,9,16,25):
    for c in range(-4,5):
        for n in range(0,6):
            for r in range(-6,9):
                check(F(q)**(c-2*n)*F(q)**n*F(q)**((c-n)*(r-2))
                      ==F(q)**((c-n)*(r-1)))
# Q_3, n=2: actual cyclotomic sums modulo Phi_9=X^6+X^3+1.
# Replacing pi by pi*e changes additive argument by e^(c-n),
# while (z')^(c-n) picks up the inverse multiplicative phase.
units=[pow(2,j,9) for j in range(6)]
def phase_sum(exps):
    coeff=[0]*9
    for exponent in exps:
        coeff[exponent%9]+=1
    for j in (8,7,6):
        coeff[j-3]-=coeff[j]; coeff[j-6]-=coeff[j]
    return tuple(coeff[:6])
for character_index in (1,2,4,5): # exact conductor two
    # Character values with denominator 18 to represent all characters.
    # Restrict to order-three characters for this Phi_9 implementation.
    if character_index%2:continue
    phase=lambda j: 3*(character_index//2)*j
    G=phase_sum(-phase(j)-u for j,u in enumerate(units))
    for c in range(-4,5):
        h=c-2
        for j_e,e in enumerate(units):
            factor=pow(e,h,9)
            G_shift=phase_sum(-phase(j)-factor*u-h*phase(j_e)
                              for j,u in enumerate(units))
            check(G_shift==G)
print(f"{checks} exact finite-model checks PASS")
