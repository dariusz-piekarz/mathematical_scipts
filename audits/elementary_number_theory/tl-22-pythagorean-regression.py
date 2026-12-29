from math import gcd,isqrt
from fractions import Fraction

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

LIMIT=400
expected=set()
for a in range(1,LIMIT):
    for b in range(1,a+1):
        c=isqrt(a*a+b*b)
        if c<=LIMIT and c*c==a*a+b*b:
            expected.add((b,a,c))
            check(4 in (4 if a%4==0 else 0,4 if b%4==0 else 0))
            check(a%3==0 or b%3==0)
            check(a%5==0 or b%5==0 or c%5==0)
            check((a*b)%12==0)
            if gcd(a,b,c)==1:
                check(gcd(a,b)==gcd(a,c)==gcd(b,c)==1)
                check((a+b)%2==1 and c%2==1)

produced=set()
seen=set()
for m in range(2,isqrt(LIMIT)+1):
    for n in range(1,m):
        if gcd(m,n)!=1 or (m+n)%2!=1:
            continue
        a,b,c=m*m-n*n,2*m*n,m*m+n*n
        if c>LIMIT:
            continue
        check(gcd(a,b,c)==1 and a%2==1 and b%2==0)
        check((a,b,c) not in seen)
        seen.add((a,b,c))
        for d in range(1,LIMIT//c+1):
            t=(*sorted((d*a,d*b)),d*c)
            check(t not in produced)
            produced.add(t)
check(produced==expected)
for a in range(1,81):
    predicted=set()
    for u in range(1,a):
        if a*a%u:
            continue
        v=a*a//u
        if (u+v)%2==0:
            b,c=(v-u)//2,(v+u)//2
            check(a*a+b*b==c*c and b>0)
            predicted.add((b,c))
    ref=set()
    for b in range(1,a*a//2+1):
        c=isqrt(a*a+b*b)
        if c*c==a*a+b*b:
            ref.add((b,c))
    check(predicted==ref)
    A=a if a%2 else a//2
    tau=sum(A*A%d==0 for d in range(1,A*A+1))
    check(len(predicted)==(tau-1)//2)
for v in range(1,81):
    for u in range(-80,81):
        if gcd(u,v)!=1:
            continue
        t=Fraction(u,v)
        x=Fraction(v*v-u*u,v*v+u*u)
        y=Fraction(2*u*v,v*v+u*u)
        check(x*x+y*y==1 and x!=-1)
        check(y/(x+1)==t)
        g=gcd(v*v-u*u,2*u*v,v*v+u*u)
        check(g==(2 if u%2 and v%2 else 1))
print(f"TL-22: {checks} exact checks PASS")
