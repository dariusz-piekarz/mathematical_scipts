"""Finite exact algebraic tests of Jackson kernels and de la Vallée-Poussin multipliers."""
from fractions import Fraction as Q
from math import comb
from itertools import product
checks=0
def check(x):
    global checks
    assert x
    checks+=1
def convolution(a,b):
    c={}
    for i,j in product(a,b):
        k=i+j
        c[k]=c.get(k,Q(0))+a[i]*b[j]
    return c
for m in range(1,21):
    base={k:Q(m-abs(k),m*m) for k in range(1-m,m)}
    a={0:Q(1)}
    for l in range(1,5):
        a=convolution(a,base)
        check(sum(a.values())==1)
        check(a[0]>0 and max(a)==l*(m-1))
        check(all(a[k]==a[-k] for k in a))
        if l==2:check(a[0]==Q(2*m*m+1,3*m**3))
        J={k:v/a[0] for k,v in a.items()}
        for j in range(1,7):
            push={k//j:v for k,v in J.items() if k%j==0}
            check(push[0]==1 and max(push)<=l*(m-1)//j)
for n in range(1,101):
    for k in range(-2*n-1,2*n+2):
        s=lambda N: max(Q(0),1-Q(abs(k),N+1))
        v=2*s(2*n-1)-s(n-1)
        if abs(k)<=n:check(v==1)
        if abs(k)>=2*n:check(v==0)
        check(0<=v<=1)
# Exact cancellation of the finite difference and Jackson sum on arbitrary data.
for r in range(1,12):
    for i in range(-15,16):
        a=[Q((i+j)**3+2*j,7) for j in range(r+1)]
        diff=sum((-1)**(r-j)*comb(r,j)*a[j] for j in range(r+1))
        P=sum((-1)**(j+1)*comb(r,j)*a[j] for j in range(1,r+1))
        check(a[0]-P==(-1)**r*diff)
print(f"TA-08: {checks} exact assertions PASS")
