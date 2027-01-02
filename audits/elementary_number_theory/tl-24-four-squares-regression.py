from math import isqrt
from itertools import product

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def norm(x):
    return sum(a*a for a in x)

def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e+b*f+c*g+d*h,-a*f+b*e-c*h+d*g,
            -a*g+b*h+c*e-d*f,-a*h-b*g+c*f+d*e)

def prime_rep(p):
    if p==2:
        return (1,1,0,0)
    h=(p-1)//2
    reps={a*a%p:a for a in range(-h,h+1)}
    x=next(a for a in range(-h,h+1) if (-1-a*a)%p in reps)
    y=reps[(-1-x*x)%p]
    X=(x,y,1,0)
    m=norm(X)//p
    check(norm(X)==m*p and 1<=m<p)
    while m>1:
        old=m
        if m%2==0:
            X=sorted(X,key=lambda a:a%2)
            a,b,c,d=X
            check(a%2==b%2 and c%2==d%2)
            X=((a+b)//2,(a-b)//2,(c+d)//2,(c-d)//2)
            m//=2
        else:
            Y=tuple((a+m//2)%m-m//2 for a in X)
            r=norm(Y)//m
            check(norm(Y)==m*r and 0<r<m)
            Z=mul(X,Y)
            check(all(a%m==0 for a in Z))
            X=tuple(a//m for a in Z)
            m=r
        check(norm(X)==m*p and 0<m<old)
    return X

for x in product(range(-2,3),repeat=4):
    for y in [(1,2,-3,4),(-2,0,2,1),x,(0,0,0,0)]:
        check(norm(mul(x,y))==norm(x)*norm(y))
        if x==y:
            check(mul(x,y)==(norm(x),0,0,0))

P={}
for p in range(2,801):
    if prime(p):
        P[p]=prime_rep(p)
        check(norm(P[p])==p)

for n in range(1,1501):
    m=n
    X=(1,0,0,0)
    for p,Y in P.items():
        while m%p==0:
            X=mul(X,Y)
            m//=p
        if p*p>m:
            break
    if m>1:
        if m not in P:
            P[m]=prime_rep(m)
        X=mul(X,P[m])
    check(norm(X)==n)

R={0,1,4}
check(7 not in {(x+y+z)%8 for x,y,z in product(R,repeat=3)})
for x,y,z in product(range(4),repeat=3):
    if (x*x+y*y+z*z)%4==0:
        check(x%2==y%2==z%2==0)
check(mul((5,19,1,0),(-4,1,1,0))==(0,-81,-9,-18))
check(norm((-5,-4,-1,1))==43)
print(f"TL-24: {checks} exact checks PASS")
