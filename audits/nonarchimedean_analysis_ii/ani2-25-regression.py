"""Finite exact models of weighted Mahler duality, derivatives and growth."""
from fractions import Fraction as F
from random import Random
from itertools import product
from math import factorial
rng=Random(2501)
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

def mul(a,b,cap=None):
    n=len(a)+len(b)-1
    if cap is not None:n=min(n,cap)
    c=[F(0)]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b[:max(0,n-i)]):
            c[i+j]+=x*y
    return c

for p,r,s in product((2,3,5),(0,1,2,3),(0,1,2)):
    N=12
    for _ in range(10):
        f=[F(rng.randrange(-7,8),p**rng.randrange(4)) for i in range(N)]
        b=[F(rng.randrange(-7,8),p**rng.randrange(4)) for i in range(N)]
        c=[F(rng.randrange(-7,8),p**rng.randrange(4)) for i in range(N)]
        fr=max((1+i)**r*abs_p(x,p) for i,x in enumerate(f))
        br=max(abs_p(x,p)/(1+i)**r for i,x in enumerate(b))
        cs=max(abs_p(x,p)/(1+i)**s for i,x in enumerate(c))
        check(abs_p(sum(x*y for x,y in zip(f,b)),p)<=fr*br)
        j=max(range(N),key=lambda i:abs_p(b[i],p)/(1+i)**r)
        check(abs_p(b[j],p)/(1+j)**r==br)
        bc=mul(b,c)
        check(max(abs_p(x,p)/(1+i)**(r+s) for i,x in enumerate(bc))<=br*cs)
        if r>=1:
            deriv=[sum(f[n]*F((-1)**(n-i-1),n-i) for n in range(i+1,N)) for i in range(N-1)]
            check(max((1+i)**(r-1)*abs_p(x,p) for i,x in enumerate(deriv))<=fr)

# Derivatives at zero: independent polynomial coefficients vs formal log^k.
for p in (2,3,5):
    N=20
    log=[F(0)]+[F((-1)**(n-1),n) for n in range(1,N+1)]
    powers=[[F(1)]+[F(0)]*N]
    for k in range(1,5):powers.append(mul(powers[-1],log,N+1))
    for n in range(1,N+1):
        poly=[F(1)]
        for j in range(n):poly=mul(poly,[F(-j),F(1)])
        poly=[x/factorial(n) for x in poly]
        check(poly[1]==F((-1)**(n-1),n))
        for k in range(1,5):
            direct=factorial(k)*poly[k] if k<=n else F(0)
            check(direct==powers[k][n])
            check(abs_p(direct,p)<=(1+n)**k)

# Finite weighted Gauss multiplication, including lower bounds at N=p^j.
# Test exact rational rho=N/(N+1); test degree k=2,3.
for p,j in [(2,2),(2,3),(2,4),(3,2),(3,3),(5,2)]:
    N=p**j;rho=F(N,N+1)
    log=[F(0)]+[F((-1)**(n-1),n) for n in range(1,N+1)]
    g=lambda a:max(abs_p(x,p)*rho**i for i,x in enumerate(a))
    L=g(log)
    check(L>=N*rho**N)
    for k in (2,3):
        powlog=[F(1)]
        for _ in range(k):powlog=mul(powlog,log)
        check(g(powlog)==L**k)
        check(g(powlog)>=(N*rho**N)**k)
    # First derivative has exact order 1 along p-power indices.
    for n in range(1,N+1):
        check(abs_p(F(1,n),p)<=n)
    check(abs_p(F(1,N),p)==N)
# Nonintegral exact order r=a/b: compare b-th powers of all norms,
# avoiding floating-point weights. Lower r'=(a-1)/b yields growth.
for p,a,b in product((2,3,5),(1,3,5),(2,3,4)):
    for j in range(1,12):
        n=p**j
        moment=F(p)**(-(j*a//b))
        weighted=abs_p(moment,p)**b
        check(weighted<=(1+n)**a)
        check(weighted*p**b*2**(a-1)>=(1+n)**(a-1)*p**j)
# Exact Taylor remainder bound for binomial polynomials and integer/fractional orders.
for p,n,x,h in product((2,3,5),range(1,9),(0,1,4,9),range(1,4)):
    coeff=[F(1)]
    for j in range(n): coeff=mul(coeff,[F(x-j),F(1)])
    coeff=[z/factorial(n) for z in coeff]
    for j,c in enumerate(coeff): check(abs_p(c,p)<=(1+n)**j)
    y=p**h
    for a,b in [(0,1),(1,2),(1,1),(3,2),(2,1)]:
        m=a//b
        rem=sum(c*y**j for j,c in enumerate(coeff) if j>m)
        check(abs_p(rem,p)**b<=(F(1+n,p**h))**a)
# Functions polynomial separately on residue classes: finite-difference decay.
for p,h,m in product((2,3,5),(0,1,2),(0,1,2)):
    Q=p**h; L=Q*(m+1)
    coeff=[[rng.randrange(-5,6) for _ in range(m+1)] for _ in range(Q)]
    # polynomial in the integer coordinate (x-b)/Q gives integral values.
    values=[sum(c*((x-x%Q)//Q)**j for j,c in enumerate(coeff[x%Q])) for x in range(2*L+10)]
    for n in range(2*L+1):
        check(all(abs_p(F(v),p)<=F(p)**(-(n//L)) for v in values))
        values=[b-a for a,b in zip(values,values[1:])]
print(f"{checks} exact finite-model checks PASS")
