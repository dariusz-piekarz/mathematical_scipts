"""Exact finite coefficient regressions; not a substitute for the general proofs."""
from fractions import Fraction as Q
from itertools import product
from math import lcm
import random

rng = random.Random(26)
checks = 0

def check(ok):
    global checks
    assert ok
    checks += 1

def add(a,b):
    c = a.copy()
    for q,z in b.items():
        c[q] = c.get(q,0)+z
    return {q:z for q,z in c.items() if z}

def scale(a,z):
    return {q:c*z for q,c in a.items() if c*z}

def mul(a,b):
    c = {}
    for q,z in a.items():
        for r,w in b.items():
            c[q+r] = c.get(q+r,0)+z*w
    return {q:z for q,z in c.items() if z}

def power(a,n):
    b = {Q(0):1}
    for _ in range(n):
        b=mul(a,b)
    return b

def v(a):
    return min(a,default=float("inf"))

def trunc(a,s):
    return {q:z for q,z in a.items() if q<=s}

def grid(a,n):
    return all((q*n).denominator==1 for q in a)

def deriv(a):
    return {q-1:q*z for q,z in a.items() if q*z}

def primitive(a):
    assert Q(-1) not in a
    return {q+1:z/(q+1) for q,z in a.items()}

def sample(n,lo=-5,hi=9):
    return {Q(j,n):z for j in range(lo,hi) if (z:=rng.randrange(-2,3))}

# Test exact stages and coefficient truncation criteria.
for n,m in product(range(1,11),repeat=2):
    for _ in range(10):
        a,b = sample(n),sample(m)
        c = add(a,scale(b,-1))
        check(grid(add(a,b),lcm(n,m)))
        check(grid(mul(a,b),lcm(n,m)))
        for s in [Q(-3,2),Q(0),Q(1,3),Q(7,2)]:
            check((trunc(a,s)==trunc(b,s))==(v(c)>s))
        check(deriv(mul(a,b))==add(mul(deriv(a),b),mul(a,deriv(b))))
        check(grid(deriv(a),n))
        check(not deriv(a) or v(deriv(a))>=v(a)-1)
        f={q:z for q,z in a.items() if q!=-1}
        u=primitive(f)
        check(deriv(u)==f and Q(0) not in u)
        check(grid(u,n))
        check(not f or v(u)==v(f)+1)

# All tested finite prefixes with known exact first omitted exponent.
h={Q(j)+Q(1,j):1 for j in range(2,81)}
points=[trunc(h,Q(n)+Q(1,n)) for n in range(2,30)]
points += [add(trunc(h,n),{Q(n)+Q(3,5):2}) for n in range(2,30)]
points += [{}, {Q(0):1}]
def F(x):
    w=v(add(x,scale(h,-1)))
    assert w!=float("inf")
    return trunc(h,w.numerator//w.denominator+2)
for x in points:
    wx=v(add(x,scale(h,-1)))
    fx=F(x)
    check(x!=fx)
    check(v(add(fx,scale(h,-1)))>wx+1)
    for y in points:
        fy=F(y)
        if x!=y and fx!=fy:
            check(v(add(fx,scale(fy,-1)))>v(add(x,scale(y,-1)))+1)
        else:
            check(x!=y or fx==fy)
for n in range(2,30):
    prefix=trunc(h,Q(n)+Q(1,n))
    check(v(add(h,scale(prefix,-1)))==Q(n+1)+Q(1,n+1))
    w={Q(n)+Q(1,n):1}
    check(add(w,scale(w,-1))=={})

# Prime cosets: leading terms cannot cancel across distinct denominators.
primes=[2,3,5,7,11,13,17,19,23,29,31]
for M in range(1,51):
    for ell in primes:
        if M%ell==0: continue
        for ell2 in primes:
            if ell2!=ell:
                check(((Q(1,ell)-Q(1,ell2))*M).denominator!=1)
        for j in range(-10,11):
            q=Q(ell*ell)+Q(1,ell)+ell*Q(j,M)
            check(q.denominator%ell==0)

# Inverse iteration, truncating only above a specified valuation cutoff.
u={Q(1,3):1}
b={Q(1,2):1}
x={}
cut=Q(12)
for i in range(20):
    y=trunc(add(u,scale(mul(b,mul(x,x)),-1)),cut)
    check(grid(y,6))
    check(not y or v(y)>=0)
    if i>=1:
        check(v(add(y,scale(x,-1)))>=Q(i,2))
    x=y
check(trunc(add(add(x,mul(b,mul(x,x))),scale(u,-1)),cut)=={})

# Perfect positive-characteristic coefficient fields F_p: pth root of finite sums.
for p in (2,3,5,7):
    for n in range(1,8):
        for _ in range(8):
            f={q:z%p for q,z in sample(n,0,5).items() if z%p}
            g={q/p:z for q,z in f.items()}
            check(grid(g,n*p))
            gp={q:z%p for q,z in power(g,p).items() if z%p}
            check(gp==f)
from math import gcd,lcm
for M in range(1,21):
    for N in range(1,21):
        g,J=gcd(M,N),lcm(M,N)
        check(gcd(J//M,J//N)==1)
        for m in range(-J,J+1):
            q=Q(m,J)
            check((q.denominator and M%q.denominator==0 and N%q.denominator==0)==(g%q.denominator==0))
            j,i=divmod(m,J//N)
            check(q==Q(j,N)+Q(i,J))
print(f"{checks} exact checks PASS")
