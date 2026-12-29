from collections import Counter
from math import isqrt

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def chi(a,p):
    x=pow(a,(p-1)//2,p)
    return -1 if x==p-1 else x

def tonelli(a,p,z):
    q=p-1
    s=0
    while q%2==0:
        q//=2
        s+=1
    r,t,c,m=pow(a,(q+1)//2,p),pow(a,q,p),pow(z,q,p),s
    updates=0
    while True:
        check(r*r%p==a*t%p)
        check(pow(t,2**(m-1),p)==1)
        check(pow(c,2**m,p)==1 and pow(c,2**(m-1),p)!=1)
        if t==1:
            check(updates<=s-1)
            return r
        i=1
        while pow(t,2**i,p)!=1:
            i+=1
        check(1<=i<m)
        b=pow(c,2**(m-i-1),p)
        r,t,c,m=r*b%p,t*b*b%p,b*b%p,i
        updates+=1

for p in range(3,350):
    if not prime(p):
        continue
    counts=Counter(x*x%p for x in range(p))
    Q=set(counts)-{0}
    check(len(Q)==(p-1)//2)
    check(sum(chi(x,p) for x in range(p))==0)
    check(chi(-1,p)==(-1)**((p-1)//2))
    z=next(x for x in range(1,p) if x not in Q)
    check(set(z*x%p for x in Q)==set(range(1,p))-Q)
    for a in range(p):
        check(1+chi(a,p)==counts[a])
        if a:
            check(chi(pow(a,-1,p),p)==chi(a,p))
        if a in Q:
            r=tonelli(a,p,z)
            check(r*r%p==a and r!=(-r)%p)
            if p%4==3:
                check(pow(a,(p+1)//4,p)**2%p==a)
            if p%8==5:
                r=pow(a,(p+3)//8,p)
                if r*r%p!=a:
                    r=r*pow(z,(p-1)//4,p)%p
                check(r*r%p==a)
        if p<100:
            for b in range(p):
                check(chi(a*b,p)==chi(a,p)*chi(b,p))
    n=Counter((x*x+y*y)%p for x in range(p) for y in range(p))
    for d in range(p):
        check(n[d]==(p+(p-1)*chi(-1,p) if d==0 else p-chi(-1,p)))
    if p<35:
        for a in range(1,p):
            for b in range(p):
                check(sum(chi(a*x+b,p) for x in range(p))==0)
                for c in range(p):
                    delta=(b*b-4*a*c)%p
                    check(sum(chi(a*x*x+b*x+c,p) for x in range(p))==
                          ((p-1)*chi(a,p) if delta==0 else -chi(a,p)))
check(pow(7,11,23)==22)
check(tonelli(13,17,3)==8)
print(f"TL-10: {checks} exact checks PASS")
