from functools import lru_cache
from math import comb, factorial, prod

checks = 0

def check(condition):
    global checks
    assert condition
    checks += 1

def vp(n, p):
    assert n > 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def digits(n,p):
    out=[]
    while n:
        n,r=divmod(n,p)
        out.append(r)
    return out or [0]

def choose(n,k):
    return comb(n,k) if 0 <= k <= n else 0

def lucas(n,k,p):
    res=1
    while n or k:
        n,a=divmod(n,p)
        k,b=divmod(k,p)
        res=res*choose(a,b)%p
    return res

def carry(xs,p):
    c=total=0
    while any(xs) or c:
        c=(sum(x%p for x in xs)+c)//p
        total+=c
        xs=[x//p for x in xs]
    return total

@lru_cache(maxsize=None)
def B(n,p,q):
    return prod(i for i in range(1,n+1) if i%p)%q

@lru_cache(maxsize=None)
def U(n,p,q):
    w=B(q,p,q)
    res=1
    while n:
        a,r=divmod(n,q)
        res=res*pow(w,a,q)*B(r,p,q)%q
        n//=p
    return res

def legendre(n,p):
    v=0
    while n:
        n//=p
        v+=n
    return v

def binom_mod(n,k,p,e):
    v=legendre(n,p)-legendre(k,p)-legendre(n-k,p)
    if v>=e:
        return 0
    q=p**(e-v)
    return p**v*(U(n,p,q)*pow(U(k,p,q)*U(n-k,p,q),-1,q)%q)

for p in (2,3,5,7,11,13):
    for n in range(151):
        nonzero=0
        for k in range(n+3):
            c=choose(n,k)
            check(lucas(n,k,p)==c%p)
            if k<=n:
                v=vp(c,p)
                check(v==carry([k,n-k],p))
                check(v*(p-1)==sum(digits(k,p))+sum(digits(n-k,p))-sum(digits(n,p)))
                nonzero+=bool(c%p)
        check(nonzero==prod(d+1 for d in digits(n,p)))
    for a in range(16):
        for b in range(16-a):
            for d in range(16-a-b):
                n=a+b+d
                c=factorial(n)//prod(factorial(x) for x in (a,b,d))
                check(vp(c,p)==carry([a,b,d],p))
                z=n
                xs=[a,b,d]
                res=1
                while z or any(xs):
                    ds=[x%p for x in xs]
                    if sum(ds)!=z%p:
                        res=0
                        break
                    res=res*(factorial(z%p)//prod(factorial(x) for x in ds))%p
                    z//=p
                    xs=[x//p for x in xs]
                check(res==c%p)
    if p>2:
        for n in range(51):
            for k in range(n+1):
                check(comb(p*n,p*k)%p**2==comb(n,k)%p**2)
    if p>=5:
        check(comb(2*p-1,p-1)%p**3==1)
        check(comb(2*p,p)%p**3==2)
    for e in range(1,5):
        q=p**e
        for n in range(61):
            f=factorial(n)
            check(U(n,p,q)==(f//p**vp(f,p))%q)
            for k in range(n+1):
                check(binom_mod(n,k,p,e)==comb(n,k)%q)
check(binom_mod(10,3,3,3)==12)
print(f"TL-09: {checks} exact checks PASS")
