"""Finite exact checks for Tate algebras and weighted norms."""
from fractions import Fraction as Q
from itertools import product
from math import prod
checks=0
def ck(x):
    global checks
    assert x
    checks+=1
def ap(a,p):
    a=Q(a)
    if a==0:return Q(0)
    n,d=abs(a.numerator),a.denominator
    v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return Q(p)**(-v)
def norm(f,r,p):
    return max((ap(a,p)*prod(x**i for x,i in zip(r,j)) for j,a in f.items()),default=Q(0))
def add(f,g):
    return {i:f.get(i,0)+g.get(i,0) for i in f.keys()|g.keys()}
def mul(f,g):
    h={}
    for i,a in f.items():
        for j,b in g.items():
            k=tuple(x+y for x,y in zip(i,j));h[k]=h.get(k,0)+a*b
    return h
# Weighted norms, convolving polynomials and scaling.
indices=[(0,0),(1,0),(0,1),(1,1)]
forms=[dict(zip(indices,c)) for c in product((-2,-1,0,1,2),repeat=4)]
for p in (2,3,5):
    r=(Q(1,p),Q(3,2));c=(Q(p),Q(1,p));s=tuple(x/ap(y,p) for x,y in zip(r,c))
    for f in forms:
        g={a:v*prod(y**i for y,i in zip(c,a)) for a,v in f.items()}
        ck(norm(f,r,p)==norm(g,s,p))
        f0={a:v for a,v in f.items() if sum(a)<=1}
        tail={a:v for a,v in f.items() if sum(a)>1}
        for q in ({(0,0):Q(1)},{(1,0):Q(p)},{(0,1):Q(1,p)}):
            difference=add(f,{a:-v for a,v in q.items()})
            head=add(f0,{a:-v for a,v in q.items()})
            ck(norm(difference,r,p)==max(norm(head,r,p),norm(tail,r,p)))
    for f,g in product(forms[::25],repeat=2):
        ck(norm(mul(f,g),r,p)==norm(f,r,p)*norm(g,r,p))
# Exact restriction operator bound for sample polynomial families.
for p in (2,3,5):
    r=(Q(1,p),Q(1,3));s=(Q(2),Q(1))
    theta=max(x/y for x,y in zip(r,s))
    for N in range(6):
        for i,j in product(range(8),repeat=2):
            if i+j>N:
                ratio=(r[0]/s[0])**i*(r[1]/s[1])**j
                ck(ratio<=theta**(N+1))
        k=max(range(2),key=lambda j:r[j]/s[j])
        alpha=tuple(N+1 if j==k else 0 for j in range(2))
        ck(norm({alpha:1},r,p)/norm({alpha:1},s,p)==theta**(N+1))
# Matrix example: evaluation a0 I+a1 b, nilpotent b^2 and exact norm.
for p in (2,3,5):
    c=Q(1,p)
    for a0,a1 in product(range(-6,7),repeat=2):
        matrix=(a0,c*a1,0,a0)
        ck(max(ap(x,p) for x in matrix)==max(ap(a0,p),ap(a1,p)*ap(c,p)))
        ck(max(ap(x,p) for x in matrix)<=ap(c,p)*max(ap(a0,p),ap(a1,p)))
    ck(ap(c,p)>1)
# Rational exponents and common denominator for scaling.
for u1,u2 in product([Q(i,j) for i in range(-4,5) for j in range(1,8)],repeat=2):
    m=u1.denominator*u2.denominator
    ck((m*u1).denominator==1 and (m*u2).denominator==1)
# Nonrestricted sequence coefficients in a discrete value group:
# r=1/2, d=3/4, s=1, rho=1/2.
r,d,s,rho=Q(1,2),Q(3,4),Q(1),Q(1,2)
for n in range(1,60):
    k=0
    while rho**k>d**(-n):k+=1
    while rho**(k-1)<=d**(-n):k-=1
    ck(rho*d**(-n)<rho**k<=d**(-n))
    ck(rho**k*r**n<=(r/d)**n)
    ck(rho**k*s**n>rho*(s/d)**n)
# Multiplicative norms and power bounds: any ratio > 1 eventually exceeds a fixed bound.
for x,y,c in product(range(1,8),range(1,8),range(1,15)):
    if x>y:
        m=1
        while Q(x,y)**m<=c:m+=1
        ck(Q(x,y)**m>c)
        ck(m==1 or Q(x,y)**(m-1)<=c)
# Exact lattice-counting bounds in dimensions 1--3.
from math import factorial,comb
for n in (1,2,3):
    for weights in product((1,2,3),repeat=n):
        d=factorial(n)*prod(weights);A=sum(weights)
        for t in range(0,16):
            N=sum(sum(a*b for a,b in zip(weights,alpha))<=t for alpha in product(range(t+1),repeat=n))
            ck(t**n<=N*d<=(t+A)**n)
        N=lambda t:sum(sum(a*b for a,b in zip(weights,alpha))<=t for alpha in product(range(t+1),repeat=n))
        if all(a==1 for a in weights):
            for t in range(12):ck(N(t)==comb(t+n,n))
print(f"ANI4-02: {checks} exact assertions PASS")
