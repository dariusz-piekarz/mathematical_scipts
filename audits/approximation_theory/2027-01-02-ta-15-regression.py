"""Finite exact checks for ellipse identities, coefficients, and aliasing."""
from fractions import Fraction as F
n=0
def check(b):
    global n
    assert b
    n+=1
def T(k,x):
    a,b=F(1),x
    for _ in range(k):a,b=b,2*x*b-a
    return a
for i in range(1,21):
    for j in range(1,21):
        w=F(i,j)
        x=(w+1/w)/2
        y=(w-1/w)/2
        check(x*x-y*y==1)
        for k in range(9):check(T(k,x)==(w**k+w**(-k))/2)
# Laurent coefficients of Poisson kernel are exact via rational recurrence
for k in range(1,20):
    t=F(k,20)
    a=(t+1/t)/2
    D=(1/t-t)/2
    check(a*a-D*D==1)
    check(F(2)*t/(1-t*t)==1/D)
    for j in range(1,30):
        c=t**j/D
        check(a*c==(t**(j-1)/D+t**(j+1)/D)/2)
    check(a/D-t/D==1)
# Aliasing verified in the discrete cyclic frequency arithmetic: signed
# cosines have coefficients on ±k in the group of length 4N.
for N in range(1,31):
    for k in range(0,12*N):
        q,s=divmod(k,2*N)
        if s==N:
            for j in range(1,N+1):check((k*(2*j-1))%(2*N)==N)
        else:
            r=s if s<N else 2*N-s
            sign=(-1)**(q+(s>N))
            for j in range(1,N+1):
                a=k*(2*j-1)%(4*N)
                b=(r*(2*j-1)+(0 if sign==1 else 2*N))%(4*N)
                check((a-b)%(4*N)==0 or (a+b)%(4*N)==0)
print(f"TA-15: {n} exact assertions PASS")
