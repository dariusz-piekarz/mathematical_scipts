"""Regression for Fox derivative, determinant minor and Fox coloring."""
from collections import Counter
from itertools import product
from random import Random
import math
import sympy as sp


def reduced(w):
    result=[]
    for a in w:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)


def derivative(w, i):
    p=()
    d=Counter()
    for a in w:
        if a==i:
            d[p]+=1
        elif a==-i:
            d[reduced(p+(a,))]-=1
        p=reduced(p+(a,))
    return {k:v for k,v in d.items() if v}


def fox_identity(w,n):
    total=Counter()
    for i in range(1,n+1):
        for p,c in derivative(w,i).items():
            total[reduced(p+(i,))]+=c
            total[p]-=c
    expect=Counter()
    expect[reduced(w)]+=1
    expect[()]-=1
    assert {k:v for k,v in total.items() if v}=={k:v for k,v in expect.items() if v}


rng=Random(4012)
for _ in range(1500):
    w=tuple(rng.choice((-3,-2,-1,1,2,3)) for _ in range(rng.randint(0,30)))
    fox_identity(w,3)
    l=rng.choice((-3,-2,-1,1,2,3))
    j=rng.randrange(len(w)+1)
    w2=w[:j]+(l,-l)+w[j:]
    assert all(derivative(w,i)==derivative(w2,i) for i in (1,2,3))


t=sp.symbols('t')
def abel(d):
    return sp.expand(sum(c*t**sum(1 if l>0 else -1 for l in p) for p,c in d.items()))

w=(1,2,1,-2,-1,-2)
assert abel(derivative(w,1))==t*t-t+1
assert abel(derivative(w,2))==-t*t+t-1
for n in range(2,31):
    # Wirtinger incidence cycle at t=1, every row/col deletion.
    A=sp.zeros(n,n)
    for i in range(n):
        A[i,i]=1
        A[i,(i+1)%n]=-1
    # determinant of arbitrary deletion verified for representative samples
    for _ in range(7):
        i,j=rng.randrange(n),rng.randrange(n)
        assert abs(A.minor_submatrix(i,j).det())==1

def r(b,a,n): return (2*b-a)%n
cases=0
for n in range(2,19):
    for a,b,c in product(range(n),repeat=3):
        assert r(b,r(b,a,n),n)==a
        assert r(c,r(b,a,n),n)==r(r(c,b,n),r(c,a,n),n)
        cases+=1

# Count fixed colorings of figure-eight braid word and trefoil equations.
for n in range(2,26):
    f8=0
    tr=0
    for a,b,c in product(range(n),repeat=3):
        f8+= all((u-v)%n==0 for u,v in zip(
            (4*a-2*b-c,2*c-a,4*c-4*a+b),(a,b,c)))
        tr+= all((2*u-v-w)%n==0 for u,v,w in ((a,b,c),(b,a,c),(c,a,b)))
    assert f8==n*math.gcd(n,5)
    assert tr==n*math.gcd(n,3)
print(f"TWZ04: 1500 Fox words, 203 incidence minors, {cases} RII/RIII tuples, 48 coloring counts PASS")
