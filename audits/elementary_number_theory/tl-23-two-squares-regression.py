from math import gcd,isqrt,prod
from functools import lru_cache

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

@lru_cache(maxsize=None)
def factor(n):
    k=2
    out=[]
    while k*k<=n:
        v=0
        while n%k==0:
            n//=k
            v+=1
        if v:
            out.append((k,v))
        k+=1
    if n>1:
        out.append((n,1))
    return tuple(out)

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def r2(n,primitive=False):
    count=0
    m=isqrt(n)
    for x in range(-m,m+1):
        a=n-x*x
        y=isqrt(a)
        if y*y==a and (not primitive or gcd(x,y)==1):
            count+=1 if y==0 else 2
    return count

def chi4(d):
    return 0 if d%2==0 else 1 if d%4==1 else -1

for n in range(1,1801):
    fs=factor(n)
    ok=all(p%4!=3 or e%2==0 for p,e in fs)
    count=4*prod(e+1 for p,e in fs if p%4==1) if ok else 0
    check(r2(n)==count)
    check(count==4*sum(chi4(d) for d in range(1,n+1) if n%d==0))
    ok_primitive=all(p%4!=3 and (p!=2 or e<=1) for p,e in fs)
    count_p=4*2**sum(p%4==1 for p,e in fs) if ok_primitive else 0
    check(r2(n,True)==count_p)
for p in range(3,350):
    if not prime(p):
        continue
    if p%4==1:
        t=next(t for t in range(p) if (t*t+1)%p==0)
        M=isqrt(p)
        seen={}
        found=False
        for u in range(M+1):
            for v in range(M+1):
                k=(u+t*v)%p
                if k in seen:
                    x,y=u-seen[k][0],v-seen[k][1]
                    check(x*x+y*y==p)
                    found=True
                else:
                    seen[k]=(u,v)
        check(found)
    else:
        check(r2(p)==0)
for c in range(2,401):
    actual=0
    for a in range(1,c):
        b=isqrt(c*c-a*a)
        if a<b and a*a+b*b==c*c and gcd(a,b)==1:
            actual+=1
    fs=factor(c)
    predicted=2**(len(fs)-1) if all(p%4==1 for p,e in fs) else 0
    check(actual==predicted)
check(r2(65)==16)
check(r2(46)==0)
check(r2(65**2,True)==16)
print(f"TL-23: {checks} exact checks PASS")
