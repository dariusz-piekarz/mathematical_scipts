"""Finite exact checks for nodal simplex and affine scaling identities."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import product
n=0
def check(b):
    global n
    assert b
    n+=1
# Tensor Bernstein (no interior knots): exact partitions and reproduction.
for p in range(1,6):
    for x in [F(i,13) for i in range(14)]:
        for y in [F(j,11) for j in range(12)]:
            w=[(i,j,comb(p,i)*x**i*(1-x)**(p-i)*comb(p,j)*y**j*(1-y)**(p-j)) for i,j in product(range(p+1),repeat=2)]
            check(sum(a[2] for a in w)==1)
            check(sum(F(i,p)*v for i,j,v in w)==x)
            check(sum(F(j,p)*v for i,j,v in w)==y)
# Face consistency of nodal grids under vertex permutation and affine map.
def nodes(v,m):
    d=len(v)-1;r=set()
    for a in product(range(m+1),repeat=d+1):
        if sum(a)==m:
            r.add(tuple(sum(F(a[j],m)*v[j][k] for j in range(d+1)) for k in range(len(v[0]))))
    return r
for m in range(1,9):
    T=[(0,0),(1,0),(0,1)]
    U=[(1,0),(1,1),(0,1)]
    Z=nodes(T,m);W=nodes(U,m)
    check(len(Z)==comb(m+2,2))
    check(Z==nodes(list(reversed(T)),m))
    check(Z&W==nodes([(1,0),(0,1)],m))
    check(len(Z|W)==(m+1)**2)
# Skinny triangle interpolant: values and gradient blow-up.
for k in range(2,50):
    d=F(1,k);eps=d**3;B=-d*d/(4*eps)
    check(d*(d/2)+B*eps==d*d/4)
    check(abs(B)==F(k,4))
    # linear barycentric weights at rational interior points
    for i in range(5):
        for j in range(5-i):
            a=F(i,4);b=F(j,4);c=1-a-b
            x=b*d+c*d/2;y=c*eps
            P=d*x+B*y
            check(P==b*d*d+c*d*d/4)
            check(P>=x*x)
print(f"TA-19: {n} exact assertions PASS")
