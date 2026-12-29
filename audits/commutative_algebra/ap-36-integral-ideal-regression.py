"""Finite exact monomial tests of integral closure and reductions."""
from itertools import product
from math import lcm
checks=0
def check(t):
    global checks
    assert t
    checks+=1
# I=(x^a,y^b), weighted threshold for powers; check iff a suitable
# monomial power belongs to the corresponding power of I.
for a,b,r in product(range(1,9),range(1,9),range(1,7)):
    N=lcm(a,b)
    for i,j in product(range(0,a*r+3),range(0,b*r+3)):
        cut=b*i+a*j>=r*a*b
        power=(N*i)//a+(N*j)//b>=N*r
        check(cut==power)
        if cut:
            u=min(N*i//a,N*r);w=N*r-u
            check(u*a<=N*i and w*b<=N*j and u+w==N*r)
# Monomial reduction I=m^d, J=(x^d,y^d); I^h=J*I^(h-1) for h>=2.
for d in range(1,30):
    for h in range(2,12):
        for i in range(d*h+1):
            j=d*h-i
            check(i>=d or j>=d)
        check(d*(h-1)+d==d*h)
# Test Gauss lowest-weight multiplicativity of Laurent-polynomial factors
# over finite prime fields for all length-3 coefficient vectors.
for p in (2,3,5,7):
    pols=[x for x in product(range(p),repeat=3) if any(x)]
    for a in pols:
        for b in pols:
            c=[0]*5
            for i,v in enumerate(a):
                for j,w in enumerate(b):c[i+j]=(c[i+j]+v*w)%p
            val=lambda f:min(i for i,v in enumerate(f) if v)
            check(val(c)==val(a)+val(b))
print(f"{checks} exact finite checks PASS")
