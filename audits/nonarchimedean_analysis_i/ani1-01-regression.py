"""Exact rational checks for ANI1-01 examples and estimates, not theorem proofs."""
from fractions import Fraction as Q
from itertools import product

def abs_p(x,p=3):
    x=Q(x)
    if not x: return Q(0)
    n,m=abs(x.numerator),x.denominator
    e=0
    while n%p==0: n//=p; e+=1
    while m%p==0: m//=p; e-=1
    return Q(p)**(-e)

def norm(x): return max(map(abs_p,x))
def weighted(x): return max(2*abs_p(x[0]),Q(1,5)*abs_p(x[1]))
xs=list(product([Q(-3),Q(-1),Q(0),Q(1,3),Q(1),Q(3)],repeat=2))
n=0
for x,y in product(xs,repeat=2):
    z=tuple(a+b for a,b in zip(x,y))
    assert norm(z)<=max(norm(x),norm(y))
    if norm(x)!=norm(y): assert norm(z)==max(norm(x),norm(y))
    assert weighted(z)<=max(weighted(x),weighted(y))
    n+=1
for a,b in xs:
    v=(a+b,3*b)
    assert Q(1,3)*norm((a,b))<=norm(v)<=norm((a,b))
    assert Q(1,5)*norm((a,b))<=weighted((a,b))<=2*norm((a,b))
    n+=1
assert norm((9,Q(1,3)))==norm((3,Q(-1,3)))==3
assert norm((12,0))==Q(1,3)
assert norm((1-1,-3))==Q(1,3)
assert norm((1,0))==1
# Exact scaling used in the converse of equivalence of norm topologies.
for rho in (Q(1,2),Q(1,3),Q(1,5)):
    for d in (Q(1,7),Q(2,3),Q(1),Q(7,3),Q(10)):
        for t in (Q(1,243),Q(1,7),Q(1),Q(3,2),Q(10),Q(243)):
            k=0
            while rho**k*t>=d:k+=1
            while rho**(k-1)*t<d:k-=1
            assert rho*d<=rho**k*t<d
            assert rho**(-k)<=t/(rho*d)
            n+=2
# Trivial scalar norm: finitely supported vectors with all weights >= 1
# have a discrete topology, whereas increasing weights give unbounded ratios.
for j in range(1,101):
    e=[0]*j;e[-1]=1
    assert max(map(bool,e))==1
    assert max((i+1)*bool(x) for i,x in enumerate(e))==j
    n+=2
print(f'{n+4} exact cases PASS')
