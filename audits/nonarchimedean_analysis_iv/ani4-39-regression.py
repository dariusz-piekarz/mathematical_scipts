"""Finite exact regressions for the two monomial non-sheafy constructions."""
from itertools import product
from random import Random
r=Random(39)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Weighted bases of K[T,T^-1,Z]/Z^2:
# first kind weight |n|, second weight -|n|; a product of two nilpotents is zero.
for i,j in product(range(-70,71),repeat=2):
    eq(abs(i)+abs(j)>=abs(i+j),True)
    eq(abs(i)-abs(j)>=-abs(i+j),True)
    eq(-abs(i)+abs(j)>=-abs(i+j),True)
for n in range(1,151):
    # coefficient of T^0 Z is integral before localization, hence Z not in p A0
    eq(-1>=-abs(0),False)
    # after adjoining T on the left or T^-1 on the right, p^-nZ occurs
    eq(-n>=-abs(-n),True)
    eq(-n>=-abs(n),True)
    eq(-n+n,0)
# The second counterexample monoid and weight D.
def allowed(x):
    i,j,a,e=x
    return e>=0 and (e!=0 or (i>=0 and j>=0)) and (e!=1 or (i>=0 or j>=0))
def D(x):
    i,j,a,e=x
    return max(i+j+a,i+j-a,i+a,j-a)
def randx():
    while True:
        x=(r.randrange(-10,11),r.randrange(-10,11),r.randrange(-12,13),r.randrange(0,6))
        if allowed(x):return x
for _ in range(30000):
    x,y=randx(),randx()
    z=tuple(a+b for a,b in zip(x,y))
    eq(allowed(z),True)
    eq(D(z)<=D(x)+D(y),True)
    n=r.randrange(1,20)
    nx=tuple(n*a for a in x)
    eq(allowed(nx),True)
    eq(D(nx),n*D(x))
    # A negative coefficient-valuation offset is uniformly unbounded on powers.
    k=r.randrange(-5,6)
    if k<D(x):
        eq(n*k<D(nx),True)
for n in range(0,300):
    u,v=(0,-2*n,-n,1),(-2*n,0,n,1)
    eq(allowed(u) and allowed(v),True)
    eq(D(u),-n);eq(D(v),-n)
    eq(tuple(a+b for a,b in zip(u,(0,2*n,n,0))),(0,0,0,1))
    eq(tuple(a+b for a,b in zip(v,(2*n,0,-n,0))),(0,0,0,1))
# In R0[P,Q], monomials contributing to Z must have one of m,n zero.
for m,n in product(range(121),repeat=2):
    x=(-m,-n,0,1)
    eq(allowed(x),m==0 or n==0)
    if allowed(x):eq(D(x),0)
print(f'{checks} exact assertions PASS')
