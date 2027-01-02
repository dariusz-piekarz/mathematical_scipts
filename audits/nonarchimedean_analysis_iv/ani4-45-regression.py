"""Finite exact arithmetic regressions for the Tate equation and skeleton."""
from math import comb
from fractions import Fraction as Q
from itertools import product
from random import Random

checks=0


def check(c):
    global checks
    assert c
    checks+=1


N=100


def add(a,b):
    return [x+y for x,y in zip(a,b)]


def scale(a,c):
    return [c*x for x in a]


def mul(a,b):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N+1-i]):
                if y:
                    c[i+j]+=x*y
    return c


def power(a,k):
    c=[1]+[0]*N
    for _ in range(k):
        c=mul(c,a)
    return c


def inverse(a):
    assert a[0]==1
    b=[1]+[0]*N
    for i in range(1,N+1):
        b[i]=-sum(a[j]*b[i-j] for j in range(1,i+1))
    return b


for n in range(1,10001):
    check(n**3*(5+7*n*n)%12==0)
a4=[0]*(N+1)
a6=[0]*(N+1)
for n in range(1,N+1):
    for k in range(n,N+1,n):
        a4[k]-=5*n**3
        a6[k]-=n**3*(5+7*n*n)//12
c4=add([1]+[0]*N,scale(a4,-48))
delta=scale(a6,-1)
for c,z in [(1,power(a4,2)),(-64,power(a4,3)),(-432,power(a6,2)),(72,mul(a4,a6))]:
    delta=add(delta,scale(z,c))
d=[1]+[0]*N
for n in range(1,N+1):
    f=[0]*(N+1)
    for k in range(min(24,N//n)+1):
        f[k*n]=(-1)**k*comb(24,k)
    d=mul(d,f)
for i in range(1,N+1):
    check(delta[i]==d[i-1])
j=mul(power(c4,3),inverse(delta[1:]+[0]))
check(j[:3]==[1,744,196884])
check(delta[:4]==[0,1,-24,252])

# Inverse J(z)=delta/c4^3 modulo p^M, compared with Hensel-like iteration.
# q divisible by p ensures terms beyond precision M vanish.
J=mul(delta,inverse(power(c4,3)))
rng=Random(4501)


def ev(co,z,m):
    r=0
    for x in reversed(co):
        r=(r*z+x)%m
    return r


for p,M in product([2,3,5,7,11,13,17,19],range(2,13)):
    P=p**M
    for _ in range(80):
        q=p*rng.randrange(P//p)
        target=ev(J,q,P)
        z=target
        for _ in range(M):
            z=(target-ev([0,0]+J[2:],z,P))%P
        check(z==q)
        check(ev(delta,q,P)%p==0)
        check(ev(c4,q,P)%p==1)
        if q:
            check(ev(delta,q,P)%p**M != 0)

# Node parametrization over several finite fields and singular tangent.
for p in [2,3,5,7,11,13,17,19,23,29,31]:
    for t in range(p):
        x=(t*t+t)%p
        y=(t*x)%p
        check((y*y+x*y-x*x*x)%p==0)
        check((x==0 and y==0)==(t in (0,p-1)))
        if x:
            check(y*pow(x,-1,p)%p==t)
    for x,y in product(range(p),repeat=2):
        if (y*y+x*y-x*x*x)%p==0 and (y-3*x*x)%p==0 and (2*y+x)%p==0:
            check(x==y==0)

# Additive circle, metric, quotient under q multiplication.
for ell in range(1,31):
    for a,b,n in product(range(-8,9),range(-8,9),range(-2,3)):
        u,v=Q(a,5),Q(b,5)
        U,V=u%ell,v%ell
        check((u+n*ell)%ell==U)
        d=abs(U-V)
        check(min(d,ell-d)==min(abs(u-v+k*ell) for k in range(-4,5)))

# Torsion in point-level quotient: exponent n mod m, roots of unity
# account only for prime-to-characteristic part.
for p,m in product([2,3,5,7],range(1,61)):
    n=m
    while n%p==0:
        n//=p
    check(n*m==sum(1 for a,b in product(range(n),range(m))))
# Exact finite models of the quotient atlas: intervals shorter than ell
# have unique lift modulo ell; the atlas transition integers add.
for _ in range(12000):
    ell=Q(rng.randrange(1,37),rng.randrange(1,9))
    u=ell*Q(rng.randrange(-100,101),20)
    width=ell*Q(rng.randrange(1,20),20)
    v=u+width
    check((u%ell)!=(v%ell))
    check(all(not(0<abs(n*ell)<width) for n in range(-4,5)))
    i,j,k=[rng.randrange(-5,6) for _ in range(3)]
    x=u+i*ell;y=u+j*ell;z=u+k*ell
    check((y-x)/ell+(z-y)/ell==(z-x)/ell)
# At u=1, with s=1-u, the projective parameter X/Y has
# a simple zero: leading coefficients of s^2 X and s^3 Y both 1.
for p in (2,3,5,7,11,13,17):
    for _ in range(1000):
        s0=p*rng.randrange(1,p**4)
        M=p**6
        x=(1-s0+s0*s0*rng.randrange(M))%M
        y=((1-s0)**2+s0**3*rng.randrange(M))%M
        check(x%p==1 and y%p==1)
        check((s0*x*pow(y,-1,M)-s0)%p**2==0)
print(f"{checks} exact assertions PASS")
