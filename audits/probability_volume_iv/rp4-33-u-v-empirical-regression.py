"""Finite exact calculations for U/V projections and bootstrap quantiles."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy import stats

exact = numeric = 0
for n in range(2, 13):
    for m in range(1, n+1):
        for p in (Q(1, 4), Q(1, 2), Q(3, 5)):
            weights = [comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
            values = [Q(comb(k,m) if k>=m else 0,comb(n,m))
                      for k in range(n+1)]
            theta = p**m
            var = sum(Q(comb(m,r)**2,comb(n,r))*p**(2*m-2*r)*(p*(1-p))**r
                      for r in range(1,m+1))
            assert sum(w*v for w,v in zip(weights,values)) == theta
            assert sum(w*(v-theta)**2 for w,v in zip(weights,values)) == var
            exact += 2
# projection identities, canonical centering, exact variance for a non-product kernel.
space = (0,1,2)
for m in (2,3,4):
    def h(xs):
        return Q(sum(xs)+sum(a*b for a,b in combinations(xs,2))+
                 3*(len(set(xs))==1))
    @lru_cache(maxsize=None)
    def g(xs):
        return sum(h(xs+ys) for ys in product(space,repeat=m-len(xs)))/3**(m-len(xs))
    @lru_cache(maxsize=None)
    def hr(xs):
        r=len(xs)
        return sum((-1)**(r-j)*g(tuple(xs[i] for i in J))
                   for j in range(r+1) for J in combinations(range(r),j))
    for r in range(1,m+1):
        for xs in product(space,repeat=r):
            assert sum(hr(tuple(xs[i] for i in J)) for j in range(r+1)
                       for J in combinations(range(r),j))==g(xs)
            exact+=1
        for xs in product(space,repeat=r-1):
            assert sum(hr(xs+(x,)) for x in space)==0
            exact+=1
    n=m+2
    projections=[sum(hr(x)**2 for x in product(space,repeat=r))/3**r
                 for r in range(1,m+1)]
    theta=g(())
    V=sum(Q(comb(m,r)**2,comb(n,r))*projections[r-1] for r in range(1,m+1))
    values=[]
    for xs in product(space,repeat=n):
        u=sum(h(tuple(xs[i] for i in J)) for J in combinations(range(n),m))/comb(n,m)
        decomp=sum(Q(comb(m,r),comb(n,r))*sum(hr(tuple(xs[i] for i in J))
                  for J in combinations(range(n),r)) for r in range(1,m+1))
        assert u-theta==decomp
        values.append(u);exact+=1
    assert sum(values)/len(values)==theta
    assert sum((u-theta)**2 for u in values)/len(values)==V
    exact+=2
# Degenerate spectral identity for a finite-rank kernel.
rng=np.random.default_rng(433)
for _ in range(100):
    n=int(rng.integers(3,35)); e=rng.choice((-1,1),(n,2))
    lamb=np.array([.5,-1.2]); kernel=(e*lamb)@e.T
    stat=np.triu(kernel,1).sum()/comb(n,2)
    formula=n/(n-1)*np.sum(lamb*((e.sum(axis=0)/np.sqrt(n))**2-
                                 (e**2).mean(axis=0)))
    np.testing.assert_allclose(n*stat,formula,atol=1e-12);numeric+=1
# Bootstrap quantile composition at all deterministic p-grid points with ties.
for n in range(4,51):
    x=np.sort(rng.integers(0,7,n));u=np.sort(rng.uniform(size=n))
    q=lambda p: x[max(0,min(n-1,int(np.ceil(n*p))-1))]
    boot=np.sort([q(t) for t in u])
    for j in range(1,n+1):
        assert boot[j-1]==q(u[j-1]);exact+=1
# Quantile first-order covariance using exact rational probabilities.
p1,p2=Q(1,4),Q(3,4)
assert p1*(1-p1)+p2*(1-p2)-2*(min(p1,p2)-p1*p2)==Q(1,4)
exact+=1
# Check U and V formulas with bounded kernels.
for _ in range(100):
    n=int(rng.integers(3,15)); x=rng.uniform(size=n)
    H=abs(x[:,None]-x[None,:]);u=np.triu(H,1).sum()/comb(n,2);v=H.mean()
    assert abs(v-u)<=2/n+1e-12;numeric+=1
    np.testing.assert_allclose(np.triu((x[:,None]-x[None,:])**2/2,1).sum()/comb(n,2),
                               np.var(x,ddof=1));numeric+=1
print(f"RP4-33: {exact} exact and {numeric} numeric checks PASS")
