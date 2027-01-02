"""Finite exact regressions; proofs of convergence and order claims are in chapter."""
from fractions import Fraction as Q
from math import factorial
from itertools import product
import random
rng=random.Random(30)
checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
def series(N,a=0):
    return [Q(a)]+[Q(0)]*N
def mul(a,b,N):
    return [sum(a[j]*b[n-j] for j in range(n+1)) for n in range(N+1)]
def add(a,b):
    return [x+y for x,y in zip(a,b)]
def scale(a,c):
    return [c*x for x in a]
def compose(a,b,N):
    assert b[0]==0
    y=series(N)
    p=series(N,1)
    for j in range(N+1):
        y=add(y,scale(p,a[j]))
        p=mul(p,b,N)
    return y
def power(a,n,N):
    p=series(N,1)
    for _ in range(n):
        p=mul(p,a,N)
    return p
def exp(N):
    return [Q(1,factorial(i)) for i in range(N+1)]
def log1(N):
    return [Q(0)]+[Q((-1)**(n-1),n) for n in range(1,N+1)]
def binomial(r,N):
    a=[Q(1)]
    for n in range(1,N+1):
        a.append(a[-1]*(r-n+1)/n)
    return a
# Formal identities in truncation degree N.
for N in range(1,21):
    ex=exp(N)
    ex0=ex.copy();ex0[0]=0
    lg=log1(N)
    X=series(N);X[1]=1
    check(compose(lg,ex0,N)==X)
    check(compose(ex,lg,N)==add(series(N,1),X))
    cos=[Q((-1)**(j//2),factorial(j)) if j%2==0 else Q(0) for j in range(N+1)]
    sin=[Q((-1)**((j-1)//2),factorial(j)) if j%2 else Q(0) for j in range(N+1)]
    ch=[Q(1,factorial(j)) if j%2==0 else Q(0) for j in range(N+1)]
    sh=[Q(1,factorial(j)) if j%2 else Q(0) for j in range(N+1)]
    check(add(mul(cos,cos,N),mul(sin,sin,N))==series(N,1))
    check(add(mul(ch,ch,N),scale(mul(sh,sh,N),-1))==series(N,1))
    check(add(ch,sh)==ex)
    check(add(ch,scale(sh,-1))==[(-1)**j*ex[j] for j in range(N+1)])
    for a,b in product([Q(-2),Q(1,2),Q(5,3),Q(0)],repeat=2):
        check(mul([a**j*ex[j] for j in range(N+1)],[b**j*ex[j] for j in range(N+1)],N)==[(a+b)**j*ex[j] for j in range(N+1)])
        check(mul(binomial(a,N),binomial(b,N),N)==binomial(a+b,N))
    for p,q in [(-3,2),(1,2),(4,3),(-7,5),(0,1)]:
        r=Q(p,q)
        root=binomial(r,N)
        check(power(root,q,N)==binomial(Q(p),N))
        check(root==compose(ex,scale(lg,r),N))
        check(all((j+1)*root[j+1]==r*binomial(r-1,N)[j] for j in range(N)))
# Exact polynomial Taylor coefficients and composition, with rational shifts.
def shift(a,c):
    from math import comb
    return [sum(a[n]*comb(n,j)*c**(n-j) for n in range(j,len(a))) for j in range(len(a))]
for _ in range(100):
    N=12
    a=[Q(rng.randrange(-4,5),rng.randrange(1,5)) for _ in range(5)]
    b=[Q(rng.randrange(-4,5),rng.randrange(1,5)) for _ in range(4)]
    a += [Q(0)]*(N+1-len(a))
    b += [Q(0)]*(N+1-len(b))
    c=Q(rng.randrange(-3,4),rng.randrange(1,5))
    # ordinary composition by allowing arbitrary constant term in b;
    # degree ≤12 so all coefficients known
    out=series(N);p=series(N,1)
    for j in range(5):
        out=add(out,scale(p,a[j]))
        p=mul(p,b,N)
    bc=shift(b,c)
    ac=shift(a,bc[0])
    bc[0]=0
    check(shift(out,c)==compose(ac,bc,N))
# Valuation checks for rational powers: exact rational exponents and
# positive leading scalars (no claim of proving order obstruction finitely).
for gamma in [Q(-5,3),Q(-1),Q(0),Q(3),Q(5,7)]:
    for p,q in product(range(-4,5),range(1,6)):
        r=Q(p,q)
        check(q*(r*gamma)==p*gamma)
        check((r+1)*gamma==r*gamma+gamma)
# sqrt(t^3(4+4t)) normalized unit squared.
N=14
root=scale(binomial(Q(1,2),N),2)
expected=series(N,4);expected[1]=4
check(mul(root,root,N)==expected)
# Cauchy example exp(t^-1) finite initial coefficient cutoff.
for n in range(1,100):
    M=n+4
    a={Q(-j):Q(1,factorial(j)) for j in range(n+1,M+1)}
    check(max(a.values())==Q(1,factorial(n+1)))
# On the infinitesimal monad, exp and log preserve the first
# nonzero degree and coefficient of differences.
N=10
for _ in range(75):
    a=series(N); b=series(N)
    for j in range(1,N+1):
        a[j]=Q(rng.randrange(-3,4),rng.randrange(1,5))
        b[j]=a[j]
    j=rng.randrange(1,N+1);b[j]+=Q(1,3)
    for F in (exp(N),log1(N)):
        diff=add(compose(F,a,N),scale(compose(F,b,N),-1))
        check(all(x==0 for x in diff[:j]))
        check(diff[j]==-Q(1,3))
print(f"{checks} exact checks PASS")
