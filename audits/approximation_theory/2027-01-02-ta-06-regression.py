"""Finite exact tests of binomial difference identities and examples."""
from fractions import Fraction as Q
from math import comb,factorial
from itertools import product
import random
checks=0
def check(x):
    global checks
    assert x
    checks+=1

def diff(f,x,h,r):return sum((-1)**(r-j)*comb(r,j)*f(x+j*h) for j in range(r+1))
# Polynomial finite differences, binomial reflection, exact rth derivative of x^r.
for r in range(1,9):
    for i,j in product(range(-6,7),range(1,7)):
        x=Q(i,3);h=Q(j,5)
        for k in range(r):check(diff(lambda z:z**k,x,h,r)==0)
        check(diff(lambda z:z**r,x,h,r)==factorial(r)*h**r)
        check(diff(lambda z:(z+1)**(r+1),x+r*h,-h,r)==(-1)**r*diff(lambda z:(z+1)**(r+1),x,h,r))
# Dyadic identity on arbitrary finite data, exact for every possible stencil in deterministic samples.
rng=random.Random(17)
for k in range(1,9):
    c=[sum(comb(k,j) for j in range(l+1,k+1)) for l in range(k)]
    check(sum(c)==k*2**(k-1))
    for _ in range(300):
        a=[Q(rng.randint(-9,9),rng.randint(1,9)) for j in range(2*k+1)];f=lambda i:a[i]
        b=diff(f,0,2,k);q=2**k*diff(f,0,1,k)+sum(c[l]*diff(f,l,1,k+1) for l in range(k))
        check(b==q)
# Recurrence of equally spaced exact values and polynomial reproduction.
for r in range(2,7):
    for m in range(2,8):
        N=(r-1)*m;f=lambda x: sum(Q(i+1,3)*x**i for i in range(r))
        a=[f(Q(j,N)) for j in range(r)]
        for i in range(N-r+1):
            v=-sum((-1)**(r-j)*comb(r,j)*a[i+j] for j in range(r));a.append(v)
        check(a==[f(Q(j,N)) for j in range(N+1)])
# Absolute value example, sharp lower bound for r=2.
for j in range(1,61):
    h=Q(j,60);check(diff(abs,-h,h,2)==2*h)
    for k in range(121-2*j):
        x=-1+Q(k,60);check(diff(abs,x,h,2)==2*max(Q(0),h-abs(x+h)))
for a,b in product(range(-30,31),repeat=2):
    aa,bb=Q(a,10),Q(b,10);check(max(abs(aa),abs(1-aa-bb),abs(1-aa+bb))>=Q(1,2))
# Exact discrete analogue of cell averaging (Jensen for p=2).
for _ in range(200):
    m=rng.randint(1,10);a=[Q(rng.randint(-9,9),3) for _ in range(m)];mean=sum(a)/m
    check(sum((x-mean)**2 for x in a)<=sum(x*x for x in a));check(sum((x-mean)**2 for x in a)==sum((x-y)**2 for x,y in product(a,a))/(2*m))
print(f'TA-06: {checks} exact assertions PASS')
