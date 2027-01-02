"""Finite exact regressions for AP-40; not substitutes for proofs."""
from itertools import product
from fractions import Fraction
from math import gcd

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1

# Kernel projection and colon exact sequence over rings with zero divisors.
for n in range(2,26):
    R=range(n)
    for a,b in product(R,repeat=2):
        I={(a*x)%n for x in R}
        J={(b*x)%n for x in R}
        colon={x for x in R if (b*x)%n in I}
        ann={x for x in R if (b*x)%n==0}
        check({(b*x)%n for x in colon}==I&J)
        check(len(colon)==len(ann)*len(I&J))
        ker={(x,y) for x,y in product(R,repeat=2) if (a*x+b*y)%n==0}
        check({y for x,y in ker}==colon)
        check({x for x,y in ker if y==0}=={x for x in R if a*x%n==0})
        check(len(ker)==gcd(a,n)*len(colon))

# Matrix kernels over small rings: the columns induced by component
# relations in a free module satisfy the equational criterion and its transpose.
for n in (2,3,4,6):
    R=range(n)
    for c in product(R,repeat=4):
        A=[c[:2],c[2:]]
        def times(v):
            return tuple(sum(t*w for t,w in zip(row,v))%n for row in A)
        K=[v for v in product(R,repeat=2) if times(v)==(0,0)]
        for v,w in product(K,repeat=2):
            B=[[v[0],w[0]],[v[1],w[1]]]
            AB=[[sum(A[i][k]*B[k][j] for k in range(2))%n
                 for j in range(2)] for i in range(2)]
            check(AB==[[0,0],[0,0]])
            # Matrix for the map between finite free modules:
            Bt=list(zip(*B));At=list(zip(*A))
            check(all(sum(Bt[i][k]*At[k][j] for k in range(2))%n==0
                      for i,j in product(range(2),repeat=2)))

# von Neumann regular finite products: generator of a principal ideal,
# and the idempotent generator of the sum of two principal ideals.
for p,m in [(2,4),(3,3),(5,2)]:
    R=list(product(range(p),repeat=m))
    def mul(a,b):return tuple(x*y%p for x,y in zip(a,b))
    def add(a,b):return tuple((x+y)%p for x,y in zip(a,b))
    one=(1,)*m
    def sub(a,b):return tuple((x-y)%p for x,y in zip(a,b))
    for a in R:
        b=tuple(pow(x,-1,p) if x else 0 for x in a)
        e=mul(a,b)
        check(mul(mul(a,a),b)==a)
        check(mul(e,e)==e and mul(a,e)==a)
        I={mul(a,x) for x in R}
        check(I=={mul(e,x) for x in R})
        check({add(mul(e,x),mul(sub(one,e),x)) for x in R}==set(R))
    for a,b in product(R,repeat=2):
        e=tuple(int(x!=0) for x in a);f=tuple(int(x!=0) for x in b)
        h=sub(one,mul(sub(one,e),sub(one,f)))
        check(mul(h,h)==h and mul(h,e)==e and mul(h,f)==f)
        check(h==tuple(int(x!=0 or y!=0) for x,y in zip(a,b)))

# Idempotent maximal ideal for a nondiscrete valuation with rational values.
for a,b in product(range(1,151),range(1,51)):
    v=Fraction(a,b)
    h=v/2
    check(h>0 and v-h>0 and h+(v-h)==v)
print(f'AP-40: {checks} exact checks PASS')
