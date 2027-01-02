"""Finite models for exact functional bounds, matrix row sums, approximation."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def n1(x):return sum(map(abs,x))
def ninf(x):return max(map(abs,x))
def n2sq(x):return dot(x,x)
def sgn(x):return (x>0)-(x<0)
v=(Q(-2),Q(-1),Q(0),Q(1),Q(2))
for a in product(v,repeat=3):
    sig=tuple(sgn(x) for x in a)
    check(dot(a,sig)==n1(a))
    for x in product(v,repeat=3):
        check(abs(dot(a,x))<=ninf(a)*n1(x))
        check(abs(dot(a,x))<=n1(a)*ninf(x))
        check(dot(a,x)**2<=n2sq(a)*n2sq(x))
    check(dot(a,a)==n2sq(a))
for entries in product(v,repeat=4):
    A=(entries[:2],entries[2:])
    bound=max(map(n1,A));i=max(range(2),key=lambda j:n1(A[j]))
    x=tuple(sgn(z) for z in A[i])
    check(ninf(tuple(dot(r,x) for r in A))==bound)
    for x in product(v,repeat=2):
        check(ninf(tuple(dot(r,x) for r in A))<=bound*ninf(x))
# Exact finite substitution for witness sequences: 1/n and 1/(1-d^n).
# Positive rational specialization of d checks algebraic identities, not infinitesimal order.
for d in (Q(1,2),Q(1,3),Q(1,7)):
    prev=None
    for n in range(1,101):
        u=(Q(1,n),)*n
        check(sum(u)==1 and ninf(u)==Q(1,n))
        a=1-d**n;x=1/a
        check(a*x==1 and x>1)
        check(x-d**n*x==1)
        if prev is not None:check(x<prev)
        prev=x
# Exact finite truncation error and monotone row sums.
for a in product(v,repeat=4):
    for d in range(4):
        b=sum(abs(x) for x in a[d:])
        for k in range(d,4):
            check(b>=abs(a[k]))
        x=tuple(0 if k<d else sgn(a[k]) for k in range(4))
        check(dot(a,x)==b)
    for k in range(4):
        check(sum(abs(x) for x in a[:k+1])==sum(abs(x) for x in a[:k])+abs(a[k]))
print(f'{count} exact assertions PASS')
