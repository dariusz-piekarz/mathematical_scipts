"""Finite exact regressions; not a substitute for the general proofs."""
from itertools import product
from math import comb
from fractions import Fraction
from random import Random

checks = 0
rng = Random(23)


def eq(a, b):
    global checks
    assert a == b, (a, b)
    checks += 1


def add(a, b, p):
    return [(x+y) % p for x, y in zip(a, b)]


def mul(a, b, p):
    n = len(a)
    out = [0]*n
    for i, x in enumerate(a):
        if x:
            for j in range(n-i):
                out[i+j] = (out[i+j]+x*b[j]) % p
    return out


def compose(a, b, p):
    n = len(a)
    z = [0]*n
    for c in reversed(a):
        z = mul(z, b, p)
        z[0] = (z[0]+c) % p
    return z


def order(a):
    return next((i for i,x in enumerate(a) if x), len(a))


def inv_series(a, p):
    n = len(a)
    b = [0]*n
    b[1] = pow(a[1], -1, p)
    for k in range(2,n):
        b[k] = (-compose(a[:k+1], b[:k+1], p)[k]*b[1]) % p
    return b


for p in (2,3,5,7,11):
    n=21
    x=[0,1]+[0]*(n-2)
    for _ in range(50):
        a=[0,rng.randrange(1,p)]+[rng.randrange(p) for _ in range(n-2)]
        b=inv_series(a,p)
        eq(compose(a,b,p),x)
        eq(compose(b,a,p),x)
        c=[0]+[rng.randrange(p) for _ in range(n-1)]
        eq(compose(compose(a,b,p),c,p),compose(a,compose(b,c,p),p))
        m=rng.randrange(0,5)
        e=rng.randrange(1,5)
        u=[0]*m+[rng.randrange(1,p)]+[rng.randrange(p) for _ in range(n-m-1)]
        v=[0]*e+[rng.randrange(1,p)]+[rng.randrange(p) for _ in range(n-e-1)]
        eq(order(compose(u,v,p)),m*e)
    for m in range(1,201):
        pure=m
        while pure % p==0:
            pure//=p
        eq(all(comb(m,k)%p==0 for k in range(1,m)),pure==1)
    for _ in range(75):
        n=35
        f=[rng.randrange(p) for _ in range(n)]
        for d in (p,p*p):
            g=[f[i::d] for i in range(d)]
            eq([g[m%d][m//d] for m in range(n)],f)
            if d <= n:
                eq(all(all(comb(m,k)%p==0 or f[m]==0
                           for m in range(k,n)) for k in range(1,d)),
                   all(not f[m] for m in range(n) if m%d))
    # parameter substitutions, including positive-degree image coordinates
    # modulo t^N, all Laurent computations shifted here to nonnegative exponents
    for e in range(1,6):
        N=30
        for _ in range(10):
            s=[0]*e+[rng.randrange(1,p)]+[rng.randrange(p) for _ in range(N-e-1)]
            bases=[]
            power=[1]+[0]*(N-1)
            for m in range(N):
                j,i=divmod(m,e)
                if i==0 and j:
                    power=mul(power,s,p)
                bases.append(([0]*i+power)[:N])
                eq(order(bases[-1]),m)
            u=[rng.randrange(p) for _ in range(N)]
            rem=u[:]
            coeffs=[]
            for m in range(N):
                c=rem[m]*pow(bases[m][m],-1,p)%p
                coeffs.append(c)
                rem=[(a-c*b)%p for a,b in zip(rem,bases[m])]
                eq(all(v==0 for v in rem[:m+1]),True)
            rebuilt=[0]*N
            for c,b in zip(coeffs,bases):
                rebuilt=add(rebuilt,[(c*v)%p for v in b],p)
            eq(rebuilt,u)
            if e==1:
                b=inv_series(s,p)
                eq(compose(s,b,p),[0,1]+[0]*(N-2))
                eq(compose(b,s,p),[0,1]+[0]*(N-2))
    # valuation of (X-bX^q) inverse term and critical radius, exactly in exponents
    for f in (1,2,3):
        q=p**f
        for vb in range(-6,7):
            critical=Fraction(-vb,q-1) # log base rho of critical modulus
            prev=0
            for j in range(1,9):
                v=vb+q*prev
                eq(v,vb*(q**j-1)//(q-1))
                for shift in (-2,-1,0,1,2):
                    vx=critical+shift
                    eq(v+q**j*vx,critical+q**j*shift)
                prev=v

# GF(4) = F2[a]/(a^2+a+1), coefficients coded by bits.
def gf_mul(a,b):
    v=0
    while b:
        if b&1:
            v^=a
        a<<=1
        if a&4:
            a^=7
        b>>=1
    return v


def gf_pow(a,n):
    r=1
    while n:
        if n&1:
            r=gf_mul(r,a)
        a=gf_mul(a,a)
        n>>=1
    return r


def lcomp(a,b,q):
    N=len(a)
    out=[0]*N
    for i in range(N):
        for j in range(N-i):
            out[i+j]^=gf_mul(a[i],gf_pow(b[j],q**i))
    return out


for q in (2,4): # q=2 on larger coefficient field tests noncommutativity
    N=6
    ident=[1]+[0]*(N-1)
    for _ in range(200):
        a=[rng.randrange(1,4)]+[rng.randrange(4) for _ in range(N-1)]
        b=[gf_pow(a[0],2)]
        for n in range(1,N):
            c=0
            for i in range(1,n+1):
                c^=gf_mul(a[i],gf_pow(b[n-i],q**i))
            b.append(gf_mul(b[0],c))
        eq(lcomp(a,b,q),ident)
        eq(lcomp(b,a,q),ident)
        c=[rng.randrange(4) for _ in range(N)]
        eq(lcomp(lcomp(a,b,q),c,q),lcomp(a,lcomp(b,c,q),q))
    for a,c in product(range(4),repeat=2):
        eq(gf_pow(a^c,q),gf_pow(a,q)^gf_pow(c,q))
    for a in range(4):
        tau=[0,1]+[0]*(N-2)
        eq(lcomp(tau,[a]+[0]*(N-1),q),
           lcomp([gf_pow(a,q)]+[0]*(N-1),tau,q))
eq(gf_pow(2,2)!=2,True)
eq(gf_pow(2,4),2)
for p in (2,3,5,7):
    for e in range(1,51):
        # t^e(1+t) has a nonzero derivative even when p divides e.
        eq(bool(e%p or (e+1)%p),True)
        eq((e%p==0),all(i%p==0 for i in [e]))
    for _ in range(50):
        exponents=[i for i in range(1,40) if rng.randrange(3)==0]
        derivative_exponents=[i-1 for i in exponents if i%p]
        eq(not derivative_exponents,all(i%p==0 for i in exponents))
print(f"ANI1-23: {checks} exact checks PASS")
