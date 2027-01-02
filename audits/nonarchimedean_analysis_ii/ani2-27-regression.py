"""Exact Bernoulli distributions, Mazur regularization and twisted moments."""
from fractions import Fraction as F
from math import comb
from itertools import product

checks=0
def check(c):
    global checks
    assert c
    checks+=1

def vp(x,p):
    t=0
    while x%p==0:x//=p;t+=1
    return t

def abs_p(x,p):
    if not x:return F(0)
    return F(p)**(vp(x.denominator,p)-vp(x.numerator,p))

B=[F(1)]
for n in range(1,40):
    B.append(-sum(F(comb(n+1,j))*B[j] for j in range(n))/(n+1))

def pol(k,x):
    return sum(F(comb(k,j))*B[j]*x**(k-j) for j in range(k+1))

def E(k,a,P):
    return P**(k-1)*pol(k,F(a,P))

def mazur(c,a,P):
    b=pow(c,-1,P)*a%P if P>1 else 0
    return F(a-c*b,P)+F(c-1,2)

for p in (2,3,5,7):
    for c in (2,3,4,5,7,8):
        if c%p==0:continue
        for n in range(3):
            P=p**n
            masses=[mazur(c,a,P) for a in range(P)]
            check(sum(masses)==(1-c)*B[1])
            for a,mu in enumerate(masses):
                check(abs_p(mu,p)<=1)
                check(sum(mazur(c,a+j*P,p*P) for j in range(p))==mu)
                check(mazur(c,p*a,p*P)==mu)
            for k in range(1,9):
                reg=[]
                for a,mu in enumerate(masses):
                    b=pow(c,-1,P)*a%P if P>1 else 0
                    z=E(k,a,P)-c**k*E(k,b,P)
                    reg.append(z)
                    check(abs_p(z-k*a**(k-1)*mu,p)<=F(p,P))
                check(sum(reg)==(1-c**k)*B[k])
                approx=sum(a**(k-1)*masses[a] for a in range(P))
                target=F(1-c**k,k)*B[k]
                check(abs_p(approx-target,p)<=F(p,P)*abs_p(F(1,k),p))
                if n>=1:
                    units=sum(a**(k-1)*masses[a] for a in range(P) if a%p)
                    wanted=(1-p**(k-1))*target
                    check(abs_p(units-wanted,p)<=F(p,P)*abs_p(F(1,k),p))

# Twisted quadratic/sign characters on units, generalized Bernoulli
# numbers independent of admissible level and moment convergence.
for p,h in [(2,2),(3,1),(5,1),(7,1)]:
    mod=p**h
    def chi(a):
        if a%p==0:return 0
        if p==2:return 1 if a%4==1 else -1
        return 1 if pow(a%p,(p-1)//2,p)==1 else -1
    for n in range(h,h+2):
        P=p**n
        for k in range(1,7):
            generalized=sum(chi(a)*E(k,a,mod) for a in range(mod))
            if chi(-1)!=(-1)**k: check(generalized==0)
            check(sum(chi(a)*E(k,a,P) for a in range(P))==generalized)
            for c in (3,5,7):
                if c%p==0:continue
                approx=sum(chi(a)*a**(k-1)*mazur(c,a,P) for a in range(P))
                target=F(1-chi(c)*c**k,k)*generalized
                check(abs_p(approx-target,p)<=F(p,P)*abs_p(F(1,k),p))

# Kummer-type congruences of regularized moments and unit division.
for p in (2,3,5,7):
    c=3 if p==2 else 2
    if c%p==0:c+=1
    for N in (1,2):
        period=p**(N-1)*(p-1)
        for k in range(1,15):
            l=k+period
            if l>=len(B):continue
            u=lambda k:F(1-p**(k-1),k)*B[k]
            M=lambda k:(1-c**k)*u(k)
            check(abs_p(M(k)-M(l),p)<=F(1,p**N))
            if abs_p(F(1-c**k),p)==1:
                check(abs_p(u(k),p)<=1)
                check(abs_p(u(l),p)<=1)
                check(abs_p(u(k)-u(l),p)<=F(1,p**N))

check([mazur(2,a,5) for a in range(5)]==[F(1,2),F(-1,2),F(1,2),F(-1,2),F(1,2)])
for p in (2,3,5,7):
    for c in range(2,12):
        if c%p==0: continue
        P=1
        while P<=c*(p+2): P*=p
        unit_masses=[mazur(c,a,P) for a in range(P) if a%p]
        check(max(abs_p(v,p) for v in unit_masses)==1)
print(f"{checks} exact finite-model checks PASS")
