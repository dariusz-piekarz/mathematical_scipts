"""Finite models: scaled coordinates, jets and nonrational sparse series."""
from fractions import Fraction
from random import Random
r=Random(22);n=0
def check(b):
    global n
    assert b
    n+=1
def ev(terms,u):
    s=Fraction(0)
    for c,ex in terms:
        a=c
        for x,k in zip(u,ex):a*=x**k
        s+=a
    return s
for p in (2,3,5,7):
    for _ in range(1000):
        k=r.randrange(1,5);m=r.randrange(1,6)
        coeff=[Fraction(r.randrange(-12,13),r.randrange(1,12)) for i in range(6)]
        terms=[(c,[r.randrange(4) for j in range(k)]) for c in coeff]
        orig=[Fraction(r.randrange(-8,9),r.randrange(1,9)) for j in range(k)]
        scaled=[x*p**m for x in orig]
        transformed=[(c*Fraction(1,p**(m*sum(ex))),ex) for c,ex in terms]
        check(ev(terms,orig)==ev(transformed,scaled))
        outer=[x*p**(m+1) for x in orig]
        check([x/p for x in outer]==scaled)
        outerterms=[(c*Fraction(1,p**((m+1)*sum(ex))),ex) for c,ex in terms]
        check(ev(outerterms,outer)==ev(transformed,scaled))
        # Truncated jets at a point: T=a+epsilon, epsilon^d=0.
        d=r.randrange(2,7);a=r.randrange(-3,4);co=[r.randrange(-5,6) for i in range(8)]
        from math import comb
        jet=[sum(co[k]*comb(k,j)*a**(k-j) for k in range(j,len(co))) for j in range(d)]
        scaledco=[Fraction(v,p**(m*k)) for k,v in enumerate(co)]
        jet_scaled=[sum(scaledco[k]*comb(k,j)*(a*p**m)**(k-j)*(p**m)**j for k in range(j,len(co))) for j in range(d)]
        check(jet==jet_scaled)
for p in (2,3,5,7):
    for _ in range(2000):
        degree=r.randrange(1,32);q=[r.randrange(-9,10) for _ in range(degree+1)];q[0]=r.randrange(1,10)
        k=r.randrange(6,14);idx=2**k
        coeff=lambda j:p**((j.bit_length()-1)**2) if j>=2 and j&(j-1)==0 else 0
        check(idx-2**(k-1)>degree)
        check(sum(q[j]*coeff(idx-j) for j in range(degree+1))==q[0]*p**(k*k)!=0)
# Sparse series radius exactly one: for R=p^(1/d), log_p weighted
# coefficient is 2^k/d-k². For R<=1 it is at most -k².
for d in range(1,21):
    for k in range(14,32):
        exponent=Fraction(2**k,d)-k*k
        next_exponent=Fraction(2**(k+1),d)-(k+1)**2
        check(exponent>0 and next_exponent>exponent)
        check(-k*k-Fraction(2**k,d)<=-k*k)
print(f"{n} exact finite assertions PASS")
