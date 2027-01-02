"""Finite exact regressions for minimal and isolated primary decomposition."""
from itertools import product
checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
# Exact membership tests for bounded-degree polynomials in the two different
# decompositions (x) cap (x^2,y) and (x) cap (x^2,x+y).
for p in (2,3,5,7):
    for a,b,c,d,e,f in product(range(p),repeat=6):
        # a+b*x+c*y+d*x^2+e*x*y+f*y^2
        in_x=(a==c==f==0)
        in_I=(a==b==c==f==0)
        in_Q=(a==b==0)
        in_Qprime=(a==0 and (b-c)%p==0)
        check(in_I==(in_x and in_Q))
        check(in_I==(in_x and in_Qprime))
    for a,b,c,d in product(range(p),repeat=4):
        # Primary property of k[x]/(x^2).
        if (a,b)!=(0,0) and (a*c%p,(a*d+b*c)%p)==(0,0):
            check(c==0)
# isolated p-primary components in Z/n by prime powers:
from math import gcd
for n in range(2,201):
    powers=[];m=n
    for p in range(2,n+1):
        if m%p:continue
        pe=1
        while m%p==0:m//=p;pe*=p
        powers.append((p,pe))
    for x in range(n):
        check((x==0)==all(x%pe==0 for p,pe in powers))
    for p,pe in powers:
        units=[s for s in range(n) if s%p]
        for x in range(n):
            check(any(s*x%n==0 for s in units)==(x%pe==0))
print(f'AP-10 supplement: {checks} exact checks PASS')
