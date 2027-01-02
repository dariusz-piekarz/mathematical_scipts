from math import gcd,isqrt
from itertools import product

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

def vp(n,p):
    assert n!=0
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

for p in (3,5,7,11,13):
    for a,b in product(range(-15,16),repeat=2):
        if a!=b and a*b%p and (a-b)%p==0:
            for n in range(1,21):
                check(vp(a**n-b**n,p)==vp(a-b,p)+vp(n,p))
        if a+b!=0 and a*b%p and (a+b)%p==0:
            for n in range(1,21,2):
                check(vp(a**n+b**n,p)==vp(a+b,p)+vp(n,p))
for a,b in product(range(1,28,2),repeat=2):
    if a==b:
        continue
    for n in range(1,31):
        expected=(vp(a-b,2) if n%2 else
                  vp(a-b,2)+vp(a+b,2)+vp(n,2)-1)
        check(vp(a**n-b**n,2)==expected)
        if n%2:
            check(vp(a**n+b**n,2)==vp(a+b,2))
for n in range(1,101):
    check(vp(4**n-1,3)==1+vp(n,3))
    check(vp(3**(2*n)-1,2)==3+vp(n,2))
# Finite checks are additional to the descent proof, never a proof of absence.
for x,y in product(range(1,101),repeat=2):
    z2=x**4+y**4
    check(isqrt(z2)**2!=z2)
for m in range(2,81):
    for n in range(1,m):
        if gcd(m,n)!=1 or (m+n)%2!=1:
            continue
        a,b,c=m*m-n*n,2*m*n,m*m+n*n
        check(not (isqrt(a)**2==a and isqrt(b)**2==b))
solutions1={(x,y) for x,y in product(range(1,41),repeat=2) if 2**x-3**y==1}
solutions2={(x,y) for x,y in product(range(1,41),repeat=2) if 3**x-2**y==1}
check(solutions1=={(2,1)})
check(solutions2=={(1,1),(2,3)})
for k in range(1,14):
    d=2**k
    pred={(2**(k-r-1)-2**(r-1),2**(k-r-1)+2**(r-1))
          for r in range(1,(k-1)//2+1)}
    ref=set()
    for x in range(1,d//2+1):
        y=isqrt(x*x+d)
        if y*y==x*x+d:
            ref.add((x,y))
    check(pred==ref and len(ref)==(k-1)//2)
print(f"TL-25: {checks} exact checks PASS")
