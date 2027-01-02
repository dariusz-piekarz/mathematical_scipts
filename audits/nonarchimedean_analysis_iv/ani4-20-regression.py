"""Finite models: projective charts, diagonals and relative smallness."""
from fractions import Fraction
from itertools import product
from random import Random
r=Random(20);n=0
def check(b):
    global n
    assert b
    n+=1
def v_p(x,p):
    if not x:return 10**6
    a=x.numerator;b=x.denominator;v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v
for p in (2,3,5,7):
    for _ in range(1300):
        d=r.randrange(2,7)
        xx=[Fraction(r.randrange(-12,13),r.randrange(1,13)) for i in range(d)]
        if not any(xx):xx[0]=1
        val=[v_p(x,p) for x in xx];mn=min(val)
        I=[i for i in range(d) if val[i]==mn]
        for j in I:
            chart=[x/xx[j] for x in xx]
            check(all(v_p(z,p)>=0 for z in chart))
            for k in range(d):
                # radius R=|p|^{-1}, larger chart W_k.
                in_large=val[k]<=mn+1
                check(in_large==(v_p(chart[k],p)<=1))
                if in_large:
                    chart_k=[z/chart[k] for z in chart]
                    check(all(v_p(z,p)>=-1 for z in chart_k))
                    check(all(v_p(p*z,p)>=0 for z in chart_k))
                    if k in I:
                        check(chart_k==[x/xx[k] for x in xx])
                        check(chart[k]*chart_k[j]==1)
                        for l in range(d):
                            check(chart[l]==chart[k]*chart_k[l])
        # Homogeneous coordinate change cocycle for arbitrary nonzero anchors.
        nz=[i for i,x in enumerate(xx) if x]
        a,b,c=[r.choice(nz) for i in range(3)]
        aa=[x/xx[a] for x in xx]
        bb=[z/aa[b] for z in aa]
        cc=[z/bb[c] for z in bb]
        check(cc==[x/xx[c] for x in xx])
# Exact equations of the diagonal intersection of charts over finite fields.
for p in (2,3,5,7):
    for d in (2,3,4):
        for i,j in product(range(d),repeat=2):
            if i==j:continue
            for _ in range(130):
                z=[r.randrange(p) for k in range(d)];z[i]=1;z[j]=r.randrange(1,p)
                w=[(a*pow(z[j],-1,p))%p for a in z]
                check(z[j]*w[i]%p==1)
                check(all(z[k]==z[j]*w[k]%p for k in range(d) if k not in (i,j)))
                check([a*pow(w[i],-1,p)%p for a in w]==z)
# Orthogonal Gauss basis remains independent under p-small perturbations.
for p in (2,3,5,7):
    m=p**3
    for _ in range(500):
        v=[r.randrange(m) for i in range(6)]
        if all(x%p==0 for x in v):v[0]=1
        z=[(v[i]+p*sum(r.randrange(m)*x for x in v))%m for i in range(6)]
        check(any(x%p for x in z))
        check(all((x-y)%p==0 for x,y in zip(v,z)))
print(f"{n} exact finite assertions PASS")
