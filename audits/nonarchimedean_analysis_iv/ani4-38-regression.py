"""Finite models: rational intersections, lexicographic coarsening and substitutions."""
from random import Random
r=Random(38)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Multiplicative zero is represented by additive +infinity.
INF=(float('inf'),0)
def mul(a,b):
    if a==INF or b==INF:return INF
    return a[0]+b[0],a[1]+b[1]
def rational(nums,g):
    return g!=INF and all(a>=g for a in nums)
def randv():
    return INF if r.randrange(11)==0 else (r.randrange(-8,9),r.randrange(-8,9))
for _ in range(40000):
    f=[randv() for _ in range(3)]
    h=[randv() for _ in range(4)]
    g,k=randv(),randv()
    z=[mul(a,k) for a in f]+[mul(b,g) for b in h]+[mul(a,b) for a in f for b in h]
    eq(rational(f,g) and rational(h,k),rational(z,mul(g,k)))
# A lexicographic coarsening to the first coordinate respects <=;
# for a strict negative second coordinate the converse need not hold.
for _ in range(30000):
    a,b=randv(),randv()
    if a>=b and b!=INF: eq(a[0]>=b[0],True)
    if a!=INF and b!=INF:
        eq(mul(a,b)[0],a[0]+b[0])
    c=r.randrange(1,15);d=r.randrange(-50,51)
    eq((max(1,d+1),0)>(d,c),True)
# Two-point specialization for Z_p: trivial residual valuation at closed point
# and ordinary valuation at zero support, including zero.
for p in (2,3,5,7,11,13,17):
    for _ in range(1000):
        a,b=r.randrange(-1000,1001),r.randrange(-1000,1001)
        def vp(x):
            if not x:return INF
            k=0
            while x%p==0:k+=1;x//=p
            return k,0
        def vs(x):
            return INF if x%p==0 else (0,0)
        if rational([vs(a)],vs(b)):
            eq(rational([vp(a)],vp(b)),True)
    eq(rational([vp(0)],vp(p)),True)
    eq(rational([vs(0)],vs(p)),False)
# Rational disk substitutions T=pU and annulus T V=p.
for p in (2,3,5,7,11,13):
    for _ in range(1600):
        n=r.randrange(2,8);mod=p**n
        u=r.randrange(mod);t=p*u%mod
        eq((t-p*u)%mod,0)
        f=[r.randrange(-9,10) for _ in range(7)]
        eq(sum(a*t**i for i,a in enumerate(f))%mod,
           sum(a*p**i*u**i for i,a in enumerate(f))%mod)
        if u%p:
            v=pow(u,-1,mod)
            eq(t*v%mod,p)
# Uniform approximation inequalities: if difference val>v', membership
# in comparison with v' is unchanged. Check residue classes exactly.
for p in (2,3,5,7,11):
    for _ in range(1000):
        n=r.randrange(2,7);mod=p**(n+2);b=r.randrange(1,p)*p**n
        a=r.randrange(mod);a1=(a+p**(n+1)*r.randrange(p))%mod
        b1=(b+p**(n+1)*r.randrange(p))%mod
        eq(a%p**n==0,a1%p**n==0)
        eq(b1%p**n==0 and b1%p**(n+1)!=0,True)
# Cut of elements infinitesimal relative to delta=(0,1).
# The first coordinate is nonnegative by the uniform upper bound
# on multiplicative values; positive first coordinate is sent to infinity.
def cut(v):
    return INF if v==INF or v[0]>0 else (0,v[1])
for _ in range(20000):
    a,b=(r.randrange(3),r.randrange(-20,21)),(r.randrange(3),r.randrange(-20,21))
    eq(cut(mul(a,b)),mul(cut(a),cut(b)))
    f=[(0,r.randrange(-20,21))]+[(r.randrange(3),r.randrange(-20,21)) for j in range(3)]
    g=(r.randrange(3),r.randrange(-20,21))
    eq(rational(f,g),rational([cut(x) for x in f],cut(g)))
print(f'{checks} exact assertions PASS')
