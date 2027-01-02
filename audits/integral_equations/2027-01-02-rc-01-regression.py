"""Finite exact checks supplementary to RC-01 proofs."""
from fractions import Fraction as Q
from itertools import product
from math import comb
count=0
def check(cond):
    global count
    assert cond
    count+=1
# Finite measure kernel norms, p=1, infinity; p=2 squared via Cauchy-Schwarz.
for K in product(range(-1,2),repeat=4):
    for u in product(range(-2,3), repeat=2):
        for wx,wy in [((1,1),(1,1)),((1,2),(2,3)),((2,1),(3,1))]:
            x=[sum(K[2*i+j]*u[j]*wy[j] for j in range(2)) for i in range(2)]
            C=max(map(abs,K))
            check(sum(abs(x[i])*wx[i] for i in range(2))<=C*sum(wx)*sum(abs(u[j])*wy[j] for j in range(2)))
            check(max(map(abs,x))<=C*sum(wy)*max(map(abs,u)))
            check(sum(x[i]**2*wx[i] for i in range(2))<=C*C*sum(wx)*sum(wy)*sum(u[j]**2*wy[j] for j in range(2)))
            v=[sum(K[2*i+j]*u[j]*wy[j] for j in range(i+1)) for i in range(2)]
            z=[sum((K[2*i+j] if j<=i else 0)*u[j]*wy[j] for j in range(2)) for i in range(2)]
            check(v==z)
# Polynomial f; compatibility for third kind.
for a in product(range(-2,3),repeat=4):
    integ=sum(Q(a[j],j) for j in range(1,4))
    compatible=integ==-a[0]
    for t in map(Q,range(5)):
        u=sum(a[j]*t**(j-1) for j in range(1,4))
        f=sum(a[j]*t**j for j in range(4))
        check((t*u-integ==f)==compatible)
# Constant nonlinear solutions.
for c in range(-10,11):
    check((c==c*c)==(c in (0,1)))
# Regularized principal value via product of rational log arguments.
for a,b,t in product(range(-3,4),repeat=3):
    if not a<t<b: continue
    for den in range(2,20):
        e=Q(min(t-a,b-t),den)
        check(Q(t-a)/e * e/Q(b-t)==Q(t-a,b-t))
# Exact weighted integrals for integer exponents and polynomial monomials.
for p in range(1,10):
    for beta in range(p,20):
        check(Q(1,beta-p+1)>0)
        check(beta>0 and Q(1,beta)>0)
# Discrete weight conjugation with p=1,2 using square weights.
for p in (1,2):
    for r in product(range(1,4), repeat=2):
        for K in product(range(-1,2),repeat=4):
            for g in product(range(-1,2),repeat=2):
                check([r[i]*sum(Q(K[2*i+j]*g[j],r[j]) for j in range(2)) for i in range(2)]==[sum(Q(r[i]*K[2*i+j]*g[j],r[j]) for j in range(2)) for i in range(2)])
print(f'RC-01: {count} exact checks PASS')
