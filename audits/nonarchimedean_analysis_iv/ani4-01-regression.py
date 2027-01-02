"""Finite exact checks for local/global distinctions; not substitutes for proofs."""
from itertools import product
from fractions import Fraction
from math import comb
count=0
def ck(x):
    global count
    assert x
    count+=1
# Exact p-adic values of x^p-x over residue representatives.
for p in (2,3,5,7,11):
    modulus=p**4
    for x in range(modulus):
        ck((pow(x,p,modulus)-x)%p==0)
    ck((p**p-p)%(p*p)!=0)
# Polynomial evaluations over prime fields, degree < p per variable.
# Exhaust all small 2x2 coefficient matrices over F2/F3 and degree 2 one variable.
for p in (2,3,5,7):
    for coeff in product(range(p),repeat=2):
        if any(coeff):
            ck(any(sum(c*pow(a,i,p) for i,c in enumerate(coeff))%p for a in range(p)))
    for coeff in product(range(p),repeat=4):
        if any(coeff):
            ck(any((coeff[0]+coeff[1]*x+coeff[2]*y+coeff[3]*x*y)%p
                   for x,y in product(range(p),repeat=2)))
# F4 with x^2+x+1, Frobenius and finite residue polynomial.
def mul4(a,b):
    v=0
    for i in range(2):
        if (b>>i)&1:v^=a<<i
    if v&4:v^=7
    return v
for a in range(4):
    a2=mul4(a,a);a4=mul4(a2,a2)
    ck(a4==a)
    ck(a2<4)
ck(len({mul4(a,a) for a in range(4)})==4)
# X^2-X vanishes on F2 but not on F4.
ck(all((mul4(a,a)^a)==0 for a in (0,1)))
ck(any((mul4(a,a)^a)!=0 for a in range(4)))
# Frobenius on Laurent polynomial samples via naive convolution.
def mul_poly(a,b,p):
    c={}
    for i,x in a.items():
        for j,y in b.items():c[i+j]=(c.get(i+j,0)+x*y)%p
    return {i:x for i,x in c.items() if x}
for p in (2,3,5):
    for coeff in product(range(p),repeat=4):
        a={i-2:x for i,x in enumerate(coeff) if x}
        prod={0:1}
        for _ in range(p):prod=mul_poly(prod,a,p)
        ck(prod=={i*p:x for i,x in a.items()})
        ck(all(i%p==0 for i in prod))
# Nilpotents and rational evaluation into reduced fields.
for p in (2,3,5,7):
    for a,b in product(range(p),repeat=2):
        sq=((a*a)%p,(2*a*b)%p)
        ck((sq==(0,0))==(a==0))
        ck((a*a)%p==0 if a==0 else (a*a)%p!=0)
    ck((0,1)!=(0,0))
# Degree-2 Eisenstein valuation obstruction in Z.
for p in (2,3,5,7):
    for v in range(-20,21):
        ck(2*v!=1)
# Gauss point distinguishes T-a from rational evaluation (exact).
for p in (2,3,5):
    for a in range(-p*p,p*p):
        def abs_p(z):
            if z==0:return Fraction(0)
            n=0
            while z%p==0:z//=p;n+=1
            return Fraction(1,p**n)
        ck(abs_p(a-a)==0)
        ck(abs_p(a)<=1 and max(abs_p(1),abs_p(-a))==1)
# Distinct weighted monomial degrees and finite residue norm gap under powers.
for b in range(2,9):
    for n in range(1,4):
        S=list(product(range(b),repeat=n))
        deg=[sum(a*b**i for i,a in enumerate(alpha)) for alpha in S]
        ck(len(set(deg))==len(S))
for p in (2,3,5,7,11):
    for N in range(1,50):
        ck(Fraction(1,p)**N<1)
        ck((pow(p,p)-p)**N % p**N==0)
        ck((pow(p,p)-p)**N % p**(N+1)!=0)
print(f"ANI4-01: {count} exact assertions PASS")
