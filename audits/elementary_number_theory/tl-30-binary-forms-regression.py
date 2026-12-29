from math import gcd,isqrt
from itertools import product
from functools import lru_cache

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

def disc(f):
    A,B,C=f
    return B*B-4*A*C

def value(f,x,y):
    A,B,C=f
    return A*x*x+B*x*y+C*y*y

def transform(f,T):
    A,B,C=f
    r,s,t,u=T
    return (A*r*r+B*r*t+C*t*t,
            2*A*r*s+B*(r*u+s*t)+2*C*t*u,
            A*s*s+B*s*u+C*u*u)

def reduced(f):
    A,B,C=f
    return A>0 and disc(f)<0 and abs(B)<=A<=C and (B>=0 or (abs(B)!=A and A!=C))

@lru_cache(maxsize=None)
def reduce_form(f):
    D=disc(f)
    A,B,C=f
    assert A>0 and D<0
    while True:
        k=(A-B)//(2*A)
        A,B,C=transform((A,B,C),(1,k,0,1))
        assert -A<B<=A
        if C<A:
            old=A
            A,B,C=transform((A,B,C),(0,-1,1,0))
            check(0<A<old)
        else:
            if A==C and B<0:
                A,B,C=transform((A,B,C),(0,-1,1,0))
            break
    g=A,B,C
    check(reduced(g) and disc(g)==D and gcd(*g)==gcd(*f))
    return g

def classes(D):
    R=[]
    for A in range(1,isqrt((-D)//3)+1):
        for B in range(1-A,A+1):
            t=B*B-D
            if t%(4*A):
                continue
            f=(A,B,t//(4*A))
            if reduced(f):
                R.append(f)
    return R

def reps(f,N):
    A,B,C=f
    D=disc(f)
    bound=isqrt((4*A*N)//(-D))
    out=set()
    for y in range(-bound,bound+1):
        R=4*A*N+D*y*y
        if R<0:
            continue
        z=isqrt(R)
        if z*z==R:
            for w in {z,-z}:
                if (w-B*y)%(2*A)==0:
                    out.add(((w-B*y)//(2*A),y))
    return out

Ts=[T for T in product(range(-3,4),repeat=4) if T[0]*T[3]-T[1]*T[2]==1]
for D in range(-300,0):
    if D%4 not in (0,1):
        continue
    for f in classes(D):
        check(reduce_form(f)==f)
        for T in Ts:
            g=transform(f,T)
            check(reduce_form(g)==f)
            check(disc(g)==D and gcd(*g)==gcd(*f))
        A,B,C=f
        for x,y in product(range(-3,4),repeat=2):
            if (x,y)!=(0,0):
                check(value(f,x,y)>=A)
                if A<C and value(f,x,y)==A:
                    check((x,y) in ((1,0),(-1,0)))
for f in [(1,1,6),(2,1,3),(2,-1,3),(1,0,5),(2,2,3),(7,9,4),(1,1,1),(3,2,5)]:
    D=disc(f)
    for N in range(1,151):
        R=reps(f,N)
        # independent bounding from completion and direct enumeration
        ref={(x,y) for x,y in product(range(-30,31),repeat=2) if value(f,x,y)==N}
        check(R==ref)
        prim=any(gcd(x,y)==1 for x,y in R)
        cand=any(reduce_form((N,b,(b*b-D)//(4*N)))==reduce_form(f)
                 for b in range(1-N,N+1) if (b*b-D)%(4*N)==0)
        check(prim==cand)
check(classes(-23)==[(1,1,6),(2,-1,3),(2,1,3)])
check(reduce_form((7,9,4))==(2,1,4))
for D,u,v in [(2,3,2),(3,2,1),(13,649,180)]:
    f=(1,0,-D)
    T=(u,D*v,v,u)
    check(transform(f,T)==f)
print(f"TL-30: {checks} exact checks PASS")
