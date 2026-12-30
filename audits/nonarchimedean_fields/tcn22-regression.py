"""Exact determinant and trace checks for the different, not a proof."""
from math import comb
from fractions import Fraction
from random import Random
rng=Random(22)
def vp(a,p):
    a=abs(a);j=0
    assert a
    while a%p==0:
        a//=p;j+=1
    return j
def determinant(a):
    a=[list(map(Fraction,row)) for row in a]
    v=Fraction(1)
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return 0
        if k!=i:a[i],a[k]=a[k],a[i];v=-v
        b=a[i][i];v*=b
        for j in range(i+1,len(a)):
            c=a[j][i]/b
            for k in range(i+1,len(a)):
                a[j][k]-=c*a[i][k]
            a[j][i]=0
    assert v.denominator==1
    return v.numerator
def discriminant(c):
    d=len(c)-1
    # Newton sums via the companion recurrence, with c in ascending order.
    s=[d]
    for k in range(1,2*d-1):
        if k<=d:
            a=-k*c[d-k]-sum(c[d-j]*s[k-j] for j in range(1,k))
        else:
            a=-sum(c[d-j]*s[k-j] for j in range(1,d+1))
        s.append(a)
    return determinant([[s[i+j] for j in range(d)] for i in range(d)])
checks=0
for p in (2,3,5,7,11,13,17,19):
    for d in range(1,16):
        c=[-p]+[0]*(d-1)+[1]
        assert vp(discriminant(c),p)==d*vp(d,p)+d-1;checks+=1
    for r in range(1,5):
        d=p**(r-1)*(p-1)
        if d>20:continue
        c=[0]*(d+1)
        for j in range(p):
            k=j*p**(r-1)
            for i in range(k+1):
                c[i]+=comb(k,i)
        assert vp(discriminant(c),p)==r*d-p**(r-1);checks+=1
for d in range(1,15):
    for _ in range(50):
        roots=rng.sample(range(-24,25),d)
        for k in range(d):
            s=Fraction(0)
            for i,t in enumerate(roots):
                den=1
                for j,u in enumerate(roots):
                    if i!=j:den*=t-u
                s+=Fraction(t**k,den)
            assert s==(k==d-1);checks+=1
print(f'{checks} exact discriminant and trace checks PASS')
