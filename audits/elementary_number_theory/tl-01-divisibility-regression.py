"""Finite exact regressions for TL-01; mathematical proofs remain in the chapter."""
from math import gcd,lcm
from itertools import product
from functools import reduce

count=0
def check(a,b):
    global count
    assert a==b,(a,b)
    count+=1

def divides(a,b):
    return b==0 if a==0 else b%a==0

def div(a,b):
    assert b
    q,r=divmod(a,abs(b))
    if b<0: q=-q
    return q,r

def extended(A,B):
    a,b=abs(A),abs(B);s,t,u,v=1,0,0,1
    n=0
    while b:
        q,r=div(a,b)
        check(s*v-t*u,(-1)**n)
        check(s*abs(A)+t*abs(B),a)
        check(u*abs(A)+v*abs(B),b)
        a,b=b,r
        s,t,u,v=u,v,s-q*u,t-q*v
        n+=1
    return a,s*(-1 if A<0 else 1),t*(-1 if B<0 else 1),n

def binary(A,B):
    a,b=abs(A),abs(B);h=1;n=0
    if not a or not b:return a+b
    target=gcd(a,b);P=a*b
    while a!=b:
        old=a*b
        if a%2==0 and b%2==0: a//=2;b//=2;h*=2
        elif a%2==0:a//=2
        elif b%2==0:b//=2
        elif a>b:a=(a-b)//2
        else:b=(b-a)//2
        n+=1
        check(h*gcd(a,b),target)
        check(2*a*b<=old,True)
        check((1<<n)*a*b<=P,True)
    check(n<=P.bit_length()-1,True)
    return h*a

def fib(n):
    a,b=0,1
    for _ in range(n):a,b=b,a+b
    return a

for a,b in product(range(-50,51),repeat=2):
    if b:
        q,r=div(a,b);check(a,b*q+r);check(0<=r<abs(b),True)
    d,x,y,N=extended(a,b)
    check(d,gcd(a,b));check(a*x+b*y,d)
    check(d*lcm(a,b),abs(a*b));check(binary(a,b),d)
    if a or b:check(lcm(a,b),abs(a*b)//d)
    for k in (-3,-1,0,1,3):
        check(gcd(k*a,k*b),abs(k)*d)
        check(gcd(a+k*b,b),d)
    if a>=b>0:
        check(b>=fib(N+1),True)
    for c in (-3,-1,0,1,3):
        if gcd(a,b)==1 and divides(a,b*c):
            check(divides(a,c),True)

for N in range(1,151):
    A,B=fib(N+2),fib(N+1)
    check(extended(A,B)[3],N)

for a,m,n in product(range(2,7),range(15),range(15)):
    check(gcd(a**m-1,a**n-1),a**gcd(m,n)-1)

for a,b,c in product(range(-8,9),repeat=3):
    vals=[a,b,c]
    d=reduce(gcd,vals);m=reduce(lcm,vals)
    check(d,gcd(a,gcd(b,c)));check(m,lcm(a,lcm(b,c)))
    check(all(divides(d,x) and divides(x,m) for x in vals),True)
    for e in (-5,-2,0,1,2,5):
        check(divides(e,d),all(divides(e,x) for x in vals))
        check(divides(m,e),all(divides(x,e) for x in vals))

check(extended(414,662)[:3],(2,8,-5))
check(lcm(414,662),137034)
print(f"TL-01: {count} exact checks PASS")
