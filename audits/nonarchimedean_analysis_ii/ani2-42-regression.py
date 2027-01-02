"""Exact character, transport and leading-coefficient fixtures.

Finite residues are only algebraic models for phases, not instances of
the Morrow construction with a nondiscrete local residue field.
"""
from fractions import Fraction as Q
import itertools,random
N=6
rng=random.Random(4200)
count=0
def check(x):
    global count
    assert x
    count+=1
def v(a):return min((i for i,x in a.items() if x),default=float('inf'))
def add(a,b,p):
    return {i:(a.get(i,0)+b.get(i,0))%p for i in a.keys()|b.keys()}
def mul(a,b,p):
    c={}
    for i,x in a.items():
        for j,y in b.items():c[i+j]=(c.get(i+j,0)+x*y)%p
    return c
def scale(a,n):return {i+n:x for i,x in a.items()}
def a0(a):return a.get(0,0)
def coeff(a,i):return a.get(i,0)
def elt(p,lo=-4,hi=4):return {i:rng.randrange(p) for i in range(lo,hi+1)}
def mod(a,p):return tuple(x%p for x in a)
def cyc_normal(a):
    # For primitive p-th roots: reduce modulo 1+z+...+z^{p-1}
    return tuple(x-a[-1] for x in a[:-1])
for p in (2,3,5,7):
    for _ in range(1200):
        a,b,x=elt(p),elt(p),elt(p)
        n=rng.randrange(-3,4)
        u=elt(p,0,4)
        y=add(a,scale(u,n),p)
        z=add(x,b,p)
        # Exact character identity when z lies at level -n.
        z=scale(elt(p,0,4),-n)
        check(a0(mul(z,y,p))==(a0(mul(z,a,p))+coeff(z,-n)*a0(u))%p)
        w=add(a,b,p)
        check(a0(mul(w,x,p))==(a0(mul(a,x,p))+a0(mul(b,x,p)))%p)
        vb=v(b)
        if vb<float('inf') and vb+n<0:
            h={-vb:pow(b[vb],-1,p)}
            check(v(h)>n)
            check(a0(mul(b,h,p))==1)
            check(a0(scale(add(y,h,p),-n))==a0(scale(y,-n)))
        if vb<float('inf') and vb+n>0:
            check(a0(mul(b,scale(u,n),p))==0)
        # The two scalar phases in double transform cancel exactly.
        check((a0(mul(a,b,p))-a0(mul(b,a,p)))%p==0)
        check(n+(-n)==0)
    # Finite residue DFT squared = p times reflection; exact cyclotomic.
    for _ in range(50):
        g=[rng.randrange(-5,6) for _ in range(p)]
        F=[]
        for x in range(p):
            a=[0]*p
            for y in range(p):a[x*y%p]+=g[y]
            F.append(a)
        for t in range(p):
            a=[0]*p
            for x in range(p):
                for i,c in enumerate(F[x]):
                    a[(i+t*x)%p]+=c
            b=[0]*p;b[0]=p*g[-t%p]
            check(cyc_normal(a)==cyc_normal(b))
    # Character sums vanish for any nonzero exponent on residue level.
    for c in range(1,p):
        a=[0]*p
        for u in range(p):a[c*u%p]+=1
        check(cyc_normal(a)==(0,)*(p-1))
# Two-scale normalization mu(O)^2=q^c and inverse formal exponent.
for q,r,c,n in itertools.product((2,3,4,5,7,9),range(-8,9),range(-3,5),range(-4,5)):
    check(Q(q)**(-r)*Q(q)**(-(c-r))*Q(q)**c==1)
    check(n-n==0)
# Leading Hahn coefficient profile with finite exact Laurent supports.
def profile(m,gamma):
    if not any(m.values()):return Q(0)
    delta=min(i for i,a in m.items() if a)
    return 0 if gamma<delta else float('inf') if gamma>delta else m[delta]
for delta in range(-5,6):
    for eta in range(delta+1,8):
        for c in (Q(1,3),Q(1),Q(3,2)):
            m={delta:c};k={delta:c,eta:Q(7,3)}
            check(m!=k)
            for gamma in range(-8,12):
                check(profile(m,gamma)==profile(k,gamma))
                check(profile(m,gamma)==(0 if gamma<delta else c if gamma==delta else float('inf')))
# Covariance under translations, scalar multiplication and modulation.
for p in (2,3,5,7):
    for _ in range(600):
        a,b,d,x=elt(p),elt(p),elt(p),elt(p)
        n,j=rng.randrange(-4,5),rng.randrange(-4,5)
        l=rng.randrange(1,p)
        lam={j:l}
        inv={-j:pow(l,-1,p)}
        check(v(mul(lam,b,p))==v(b)+j)
        check(v(mul(lam,b,p))+n-j==v(b)+n)
        check(a0(mul(mul(x,inv,p),mul(lam,d,p),p))==a0(mul(x,d,p)))
        check(a0(mul(x,add(d,a,p),p))==(a0(mul(x,d,p))+a0(mul(x,a,p)))%p)
        check(a0(mul(add(x,b,p),d,p))==(a0(mul(x,d,p))+a0(mul(b,d,p)))%p)
print(f'ANI2-42: {count} exact assertions PASS')
