from math import gcd,isqrt

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

def period(D):
    a0=isqrt(D)
    P,Q,a=0,1,a0
    A=[]
    seen=set()
    while True:
        P=a*Q-P
        Q=(D-P*P)//Q
        a=(a0+P)//Q
        if (P,Q) in seen:
            return [a0]+A
        seen.add((P,Q))
        A.append(a)

def convergent(D,j):
    A=period(D)
    p0,p1,q0,q1=0,1,1,0
    for i in range(j+1):
        a=A[0] if i==0 else A[1+(i-1)%(len(A)-1)]
        p0,p1=p1,a*p1+p0
        q0,q1=q1,a*q1+q0
    return p1,q1

def norm(u,D):
    x,y=u
    return x*x-D*y*y

def mul(u,v,D):
    a,b=u;c,d=v
    return a*c+D*b*d,a*d+b*c

def sign(u,D):
    a,b=u
    if not b:
        return (a>0)-(a<0)
    if a==0 or (a>0)==(b>0):
        return (b>0)-(b<0)
    c=a*a-b*b*D
    return ((c>0)-(c<0))*((a>0)-(a<0))

def cmp(u,v,D):
    return sign((u[0]-v[0],u[1]-v[1]),D)

for D in range(2,181):
    if isqrt(D)**2==D:
        continue
    l=len(period(D))-1
    eps=convergent(D,l-1 if l%2==0 else 2*l-1)
    check(norm(eps,D)==1)
    delta=convergent(D,l-1) if l%2 else None
    if delta:
        check(norm(delta,D)==-1 and mul(delta,delta,D)==eps)
        check(cmp(delta,eps,D)<0)
    for j in range(3*l):
        value=norm(convergent(D,j),D)
        check((abs(value)==1)==((j+1)%l==0))
        if abs(value)==1:
            check(value==(-1)**(j+1))
    # independent positive solutions within a bounded interval
    bound=3000
    plus=set()
    u=eps
    while u[1]<=bound:
        plus.add(u)
        u=mul(u,eps,D)
    minus=set()
    if delta:
        u=delta
        while u[1]<=bound:
            minus.add(u)
            u=mul(u,eps,D)
    refplus,refminus=set(),set()
    for y in range(1,bound+1):
        for s,T in [(1,refplus),(-1,refminus)]:
            v=D*y*y+s
            x=isqrt(v)
            if x*x==v:
                T.add((x,y))
    check(refplus==plus)
    check(refminus==minus)
# Exact finite-orbit representative reduction for D=2, M=7.
D=2
eps=(3,2)
inverse=(3,-2)
reps=set()
for b in range(-200,201):
    c=7+2*b*b
    a=isqrt(c)
    if a*a!=c:
        continue
    for x in (a,-a):
        u=(x,b)
        assert norm(u,D)==7
        if sign(u,D)<0:
            u=(-u[0],-u[1])
        while cmp(u,(1,0),D)<0:
            u=mul(u,eps,D)
        while cmp(u,eps,D)>=0:
            u=mul(u,inverse,D)
        check(norm(u,D)==7)
        reps.add(u)
check(reps=={(3,1),(3,-1)})
check(convergent(13,4)==(18,5))
check(convergent(13,9)==(649,180))
print(f"TL-29: {checks} exact checks PASS")
