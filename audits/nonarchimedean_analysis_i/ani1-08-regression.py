"""Finite exact arithmetic checks, including coincident nodes, not theorem proofs."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, comb, factorial
from functools import lru_cache

def d_rec(f,x):
    if len(x)==1:return Q(f(x[0]))
    return (d_rec(f,x[1:])-d_rec(f,x[:-1]))/(x[-1]-x[0])
def d_exp(f,x):
    return sum(Q(f(a))/prod(a-b for j,b in enumerate(x) if i!=j) for i,a in enumerate(x))
@lru_cache(None)
def h(x,m):
    if m<0:return 0
    if not x:return int(m==0)
    return sum(x[0]**k*h(x[1:],m-k) for k in range(m+1))
def dd_poly(coeff,x):
    n=len(x)-1
    return sum(c*h(x,m-n) for m,c in enumerate(coeff))
def eval_poly(coeff,x):
    return sum(c*x**m for m,c in enumerate(coeff))
def mul(a,b):
    return tuple(sum(a[i]*b[n-i] for i in range(len(a)) if 0<=n-i<len(b))
                 for n in range(len(a)+len(b)-1))
def add(a,b):
    n=max(len(a),len(b))
    return tuple((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n))
def composition(a,b):
    # a(b(T))
    out=(0,)
    for c in reversed(a):out=add((c,),mul(out,b))
    return out
count=0
for n in range(5):
    for xs in combinations(range(-3,4),n+1):
        for m in range(7):
            f=lambda x:x**m
            assert d_rec(f,xs)==d_exp(f,xs)==h(xs,m-n)
            assert d_rec(f,xs[::-1])==h(xs,m-n)
            count+=2
for n in range(4):
    for xs in product((-1,0,1),repeat=n+1):
        a,b=(2,-1,3,1),(-1,4,0,2)
        assert dd_poly(mul(a,b),xs)==sum(dd_poly(a,xs[:i+1])*dd_poly(b,xs[i:]) for i in range(n+1))
        count+=1
        for perm in set(permutations(xs)):
            assert dd_poly(a,perm)==dd_poly(a,xs)
            count+=1
        for u,v in product((-2,2),repeat=2):
            assert dd_poly(a,xs+(u,))-dd_poly(a,xs+(v,))==(u-v)*dd_poly(a,xs+(u,v))
            count+=1
        ys=tuple(eval_poly(b,x) for x in xs)
        # Exact Newton sum with repeated y's.
        newton=(0,)
        term=(1,)
        for i in range(n+1):
            c=dd_poly(a,ys[:i+1])
            newton=add(newton,tuple(c*d for d in term))
            term=mul(term,(-ys[i],1))
        for y in ys:
            assert eval_poly(newton,y)==eval_poly(a,y)
            count+=1
        assert dd_poly(composition(a,b),xs)==dd_poly(composition(newton,b),xs)
        count+=1
for m in range(8):
    for n in range(m+1):
        for a in range(-3,4):
            assert h((a,)*(n+1),m-n)==comb(m,n)*a**(m-n)
            count+=1
            if n<m:
                assert (m-n)*comb(m,n)==(n+1)*comb(m,n+1)
                count+=1
for p in (2,3,5,7):
    for n in range(1,7):
        xs=(0,p**n,p**(n+1))
        f=lambda x:x*x
        assert d_rec(f,xs)==1
        assert factorial(p)%p==0
        count+=2
for m in range(1,8):
    for r in range(1,m+1):
        for a,w in product(range(-3,4),repeat=2):
            c=(0,)*m+(1,)
            rem=(a+w)**m-sum(comb(m,j)*a**(m-j)*w**j for j in range(r+1))
            assert rem==w**(r+1)*dd_poly(c,(a,)*(r+1)+(a+w,))
            count+=1
print(count,'exact cases PASS')
