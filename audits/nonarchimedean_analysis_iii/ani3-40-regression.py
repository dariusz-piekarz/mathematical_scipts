"""Finite models: Gauss refinement, class carries, coefficient functionals, convolution."""
from itertools import product
from math import comb
from fractions import Fraction as Q
count=0
def check(c):
    global count
    assert c
    count+=1
def abs_p(x,p):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;k=0
    while n%p==0:n//=p;k+=1
    while d%p==0:d//=p;k-=1
    return Q(p)**(-k)
def ev(c,z):return sum(a*z**j for j,a in enumerate(c))
def refine(c,b,p):
    return tuple(p**j*sum(c[k]*comb(k,j)*b**(k-j) for k in range(j,len(c))) for j in range(len(c)))
for p in (2,3,5,7):
    vals=(Q(0),Q(1),Q(-1),Q(p),Q(1,p))
    for c in product(vals,repeat=4):
        norm=max(abs_p(x,p) for x in c)
        for b in range(p):
            d=refine(c,b,p)
            for j,a in enumerate(d):check(abs_p(a,p)<=Q(p)**(-j)*norm)
            for w in (-2,0,1,3):check(ev(d,w)==ev(c,b+p*w))
    for m in range(1,4):
        q=p**m
        for a,b in product(range(min(q,11)),repeat=2):
            c=(a+b)%q;u=(a+b-c)//q
            for z,w in product(range(-2,3),repeat=2):
                check(a+q*z+b+q*w==c+q*(z+w+u))
# Monomial convolution: eval(a) * derivative(b) = derivative(a+b).
for a,b in product(range(-4,5),repeat=2):
    for n in range(1,12):
        check(sum(comb(n,j)*a**j*(n-j)*b**(n-j-1) for j in range(n))==n*(a+b)**(n-1))
        check(sum(comb(n,j)*a**j*b**(n-j) for j in range(n+1))==(a+b)**n)
# Associate Dirac triples and test coefficient compatibility for binomial translations.
for a,b,c in product(range(-3,4),repeat=3):
    for n in range(8):
        check(sum(comb(n,j)*(a+b)**j*c**(n-j) for j in range(n+1))==
              sum(comb(n,j)*a**j*(b+c)**(n-j) for j in range(n+1)))
# Factorial weights and regrouping the strict affinoid presentation.
from math import factorial
for p in (2,3,5,7):
    for m in range(5):
        for n in range(200):
            q=n//p**m
            v=0;t=q
            while t:
                t//=p;v+=t
            check(abs_p(factorial(q),p)==Q(p)**(-v))
            check(v*(p-1)*p**m<=n)
    for j in range(1,12):
        for n in range(100):
            b,g=divmod(n,j)
            check(n==j*b+g and 0<=g<j)
            # Weight to the j-th power: exact rational comparison
            check((Q(p)**(-b))**j*Q(p)**(-g)==Q(p)**(-n))
# Vandermonde's identity, including negative integer arguments.
def binom(x,n):
    r=Q(1)
    for i in range(n):r*=Q(x-i,i+1)
    return r
for x,y,n in product(range(-4,5),range(-4,5),range(15)):
    check(binom(x+y,n)==sum(binom(x,j)*binom(y,n-j) for j in range(n+1)))
print(f'{count} exact assertions PASS')
