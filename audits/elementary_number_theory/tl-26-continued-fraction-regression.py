from fractions import Fraction
from math import gcd
from random import Random

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

def expansion(x):
    out=[]
    while True:
        a=x.numerator//x.denominator
        out.append(a)
        r=x-a
        if not r:
            return out
        x=1/r

def evaluate(A):
    x=Fraction(A[-1])
    for a in reversed(A[:-1]):
        x=a+1/x
    return x

def conv(A):
    P,Q=[],[]
    p0,p1,q0,q1=0,1,1,0
    for a in A:
        p0,p1=p1,a*p1+p0
        q0,q1=q1,a*q1+q0
        P.append(p1)
        Q.append(q1)
    return P,Q

for p in range(-80,81):
    for q in range(1,51):
        x=Fraction(p,q)
        A=expansion(x)
        check(evaluate(A)==x)
        check(len(A)==1 or A[-1]>=2)
        check(all(a>=1 for a in A[1:]))
        P,Q=conv(A)
        for j in range(len(A)):
            check(Fraction(P[j],Q[j])==evaluate(A[:j+1]))
            check(Q[j]>0 and gcd(P[j],Q[j])==1)
            if j:
                check(P[j]*Q[j-1]-P[j-1]*Q[j]==(-1)**(j+1))
            if j>=2:
                check(Q[j]>=Q[j-1]+Q[j-2]>Q[j-1])
        alt=A[:-1]+[A[-1]-1,1]
        check(evaluate(alt)==x)
        check(expansion(evaluate(alt))==A)

rng=Random(2619)
for trial in range(250):
    A=[rng.randrange(-9,10)]+[rng.randrange(1,10) for _ in range(14)]+[rng.randrange(2,10)]
    P,Q=conv(A)
    X=evaluate(A)
    check(expansion(X)==A)
    for j in range(len(A)-1):
        p,q=P[j],Q[j]
        pp,qq=(P[j-1],Q[j-1]) if j else (1,0)
        t=evaluate(A[j+1:])
        check(X==Fraction(t*p+pp,t*q+qq))
        err=X-Fraction(p,q)
        check(err==Fraction((-1)**j,q*(q*t+qq)))
        if j<len(A)-2:
            check(Fraction(1,q*(Q[j+1]+q))<abs(err)<Fraction(1,q*Q[j+1]))
            a,b,c=Fraction(P[j],Q[j]),Fraction(P[j+1],Q[j+1]),Fraction(P[j+2],Q[j+2])
            check(min(a,b)<c<max(a,b))
            check((c-a)*(-1)**j>0)
check(expansion(Fraction(-13,8))==[-2,2,1,2])
check(expansion(Fraction(13,8))==[1,1,1,1,2])
print(f"TL-26: {checks} exact checks PASS")
