"""Finite exact regressions; no replacement for general Haar proofs."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import prod
checks=0
def check(x):
    global checks
    assert x
    checks+=1

def det(a):
    a=[list(map(Q,r)) for r in a];d=Q(1)
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return Q(0)
        if k!=i:a[k],a[i]=a[i],a[k];d=-d
        v=a[i][i];d*=v
        for k in range(i+1,len(a)):
            u=a[k][i]/v
            for j in range(i,len(a)):a[k][j]-=u*a[i][j]
    return d
# Cofactors and their signs for ordered rational nodes, monomial Haar families.
for n in range(1,6):
    for xs in combinations(range(-5,6),n+1):
        a=[[Q(x)**i for i in range(n)] for x in xs]
        cof=[det(a[:j]+a[j+1:]) for j in range(n+1)]
        for j in range(n+1):
            yy=xs[:j]+xs[j+1:]
            check(cof[j]==prod(y-x for x,y in combinations(yy,2)) and cof[j]>0)
        w=[(-1)**j*cof[j] for j in range(n+1)]
        for i in range(n):check(sum(wj*row[i] for wj,row in zip(w,a))==0)
# Non-Haar example: bounds on two residual functions and equal evaluation.
for i in range(-400,401):
    x=Q(i,400);h=x*x-Q(1,4);g=max(-1,min(1,2*x));f=h/2+(1-abs(h)/2)*g
    check(abs(f)<=1);check(abs(f-h)<=1)
    if abs(x)==Q(1,2):check(f==2*x and h==0)
for a,b in product(range(-20,21),repeat=2):
    m=Q(a)+Q(b,4);check(max(abs(1-m),abs(-1-m))>=1)
# Exponential Haar example after monotone variable t=e^x in [1,3].
for i in range(401):
    t=1+Q(i,200);f=(t-2)**2;l0=(3-t)/2;l2=(t-1)/2
    check(abs(f-Q(1,2))<=Q(1,2));check(l0>=0 and l2>=0 and l0+l2==1)
for i,j in product(range(-25,26),repeat=2):
    h=[Q(i+j*t,10) for t in (1,2,3)];D=max(-h[0],h[1],-h[2]);
    check(h[0]/4-h[1]/2+h[2]/4==0);check(D>=max(abs(h[0]),abs(h[2]))/4)
# Complex roots represented exactly by a+b*sqrt(-3).
z=[(Q(1),Q(0)),(-Q(1,2),Q(1,2)),(-Q(1,2),-Q(1,2))]
def sq(v):return v[0]**2+3*v[1]**2
for j in range(2):
    for i in range(201):
        t=Q(i,200);v=tuple((1-t)*a+t*b for a,b in zip(z[j],z[j+1]));check(sq(v)==1-3*t*(1-t))
for a,b in product(range(-25,26),repeat=2):
    c=(Q(a,5),Q(b,5));d=[sq((x-c[0],y-c[1])) for x,y in z]
    check(sum(d)/3==1+sq(c));check(max(d)>=1+sq(c))
print(f'TA-02: {checks} exact assertions PASS')
