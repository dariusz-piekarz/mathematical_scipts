"""Finite models: algebraic Young, Hölder p=2, LC partition bounds and Cauchy witnesses."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
v=(Q(0),Q(1,3),Q(1,2),Q(1),Q(2),Q(3))
for m in range(2,15):
    for r in range(1,m):
        for a,b in product(v,repeat=2):
            check(a**r*b**(m-r)<=Q(r,m)*a**m+Q(m-r,m)*b**m)
for w in ((Q(1),Q(1),Q(1)),(Q(1,3),Q(1,2),Q(1,7))):
    for f,g in product(product(v,repeat=3),repeat=2):
        a=sum(wi*x*x for wi,x in zip(w,f));b=sum(wi*y*y for wi,y in zip(w,g))
        c=sum(wi*x*y for wi,x,y in zip(w,f,g))
        check(c*c<=a*b)
        # Minkowski squared: norm sum squared <= a+b+2sqrt(ab).
        h=sum(wi*(x+y)**2 for wi,x,y in zip(w,f,g))
        check(h-a-b>=0 and (h-a-b)**2<=4*a*b)
for t in (Q(1,5),Q(1,7),Q(1,11)):
    for p in (1,2,3,4):
        for k in range(1,25):
            for m in (k,k+3,k+7):
                bound=sum(2*t**(2*j*p) for j in range(k,m+1))
                check(bound<=2*t**(2*k*p)/(1-t**(2*p)))
                check(sum(t**j for j in range(k,m+1))<=t**k/(1-t))
                # Old step Cauchy sequence: each ring has real length.
                old=sum(t**(j*p)*Q(1,j*(j+1)) for j in range(k,m+1))
                check(old<=t**(k*p))
                # d^j distinct, and old finite step supports leave positive real length.
                check(t**j!=t**(j+1) if (j:=m) else False)
    for n in range(1,40):
        check(sum(Q(1,j*(j+1)) for j in range(1,n+1))==1-Q(1,n+1))
# Exact integral embedding bounds after taking p*r powers.
for p,r in ((2,1),(3,1),(3,2),(4,1),(4,2),(4,3)):
    for w in ((Q(1),Q(1),Q(1)),(Q(1,3),Q(1,2),Q(1,7))):
        for f in product(v,repeat=3):
            mass=sum(w);ap=sum(wi*x**p for wi,x in zip(w,f));ar=sum(wi*x**r for wi,x in zip(w,f))
            check(ar**p<=ap**r*mass**(p-r))
        for c0 in v:
            check((mass*c0**r)**p==(mass*c0**p)**r*mass**(p-r))
print(f'{count} exact assertions PASS')
