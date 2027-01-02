"""Finite models for reduction, discrete rounding and lifted basis estimates."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(cond):
    global count
    assert cond
    count+=1

def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)

def nrm(x,w):return max(wi*a3(xi) for wi,xi in zip(w,x))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)

# Every matrix over Z with determinant a 3-adic unit has orthonormal columns.
coords=(Q(0),Q(1),Q(-1),Q(3),Q(1,3))
for a,b,c,d in product(range(-2,3),repeat=4):
    if (a*d-b*c)%3:
        A=((a,b),(c,d))
        for x in product(coords,repeat=2):
            check(nrm(mv(A,x),(1,1))==nrm(x,(1,1)))
# Exact discrete rounding and homogeneity.
levels=[Q(3)**j for j in range(-20,21)]
def ceiling(q):
    return min(v for v in levels if v>=q) if q else Q(0)
xs=list(product(coords,repeat=2))
for w,x in product(((Q(1,2),Q(7)),(Q(3,2),Q(1,3)),(Q(9),Q(1))),xs):
    q=nrm(x,w);d=ceiling(q)
    if q:check(q<=d<3*q)
    else:check(d==0)
    for a in coords:
        check(ceiling(nrm(tuple(a*t for t in x),w))==a3(a)*d)
    for y in xs:
        check(ceiling(nrm(tuple(a+b for a,b in zip(x,y)),w))<=max(d,ceiling(nrm(y,w))))
# Reduction/digit lifting model: each step improves precision by rho.
for N in range(1,8):
    for x in range(3**N):
        r=x
        for n in range(N):
            check(r%3**n==0)
            lift=((r//3**n)%3)*3**n
            r-=lift
            check(r%3**(n+1)==0)
        check(r==0)
# Normalization of weights: ratio in value group known from power of 3.
for i,j in product(range(-5,6),repeat=2):
    wi,wj=Q(3)**i,Q(3)**j
    check(wi*a3(Q(3)**i)==1)
    check(wj*a3(Q(3)**j)==1)
# Graded reduction is represented by coordinates whose weight lies
# in the appropriate multiplicative coset of the value group.
w=(Q(1),Q(2),Q(3),Q(2,3))
for r in (Q(1),Q(2),Q(3),Q(2,3),Q(4)):
    eligible={i for i,wi in enumerate(w) if r/wi in levels}
    for x in product(coords,repeat=4):
        if nrm(x,w)<=r:
            H={i for i,t in enumerate(x) if w[i]*a3(t)==r}
            check(H<=eligible)
            check(nrm(tuple(t if j not in H else Q(0) for j,t in enumerate(x)),w)<r)
    for i in eligible:
        check(w[i]*a3(w[i]/r)==r)
print(f"ANI3-15: {count} exact assertions PASS")
