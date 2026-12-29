"""Finite exact arithmetic checks for TL-02; not substitutes for proofs."""
from math import gcd
from itertools import product
from fractions import Fraction as F
import random

count=0
def check(a,b):
    global count
    assert a==b,(a,b)
    count+=1

def ext(a,b):
    x,y=abs(a),abs(b);s,t,u,v=1,0,0,1
    while y:
        q,r=divmod(x,y);x,y=y,r;s,t,u,v=u,v,s-q*u,t-q*v
    return x,s*(-1 if a<0 else 1),t*(-1 if b<0 else 1)

def sol(a,b,c):
    d,s,t=ext(a,b)
    if not d:return None if c else "all"
    if c%d:return None
    return s*(c//d),t*(c//d),b//d,-a//d

def ceildiv(a,b):return -((-a)//b)
for a,b,c in product(range(-7,8),repeat=3):
    s=sol(a,b,c)
    if s is None:
        check(not any(a*x+b*y==c for x,y in product(range(-8,9),repeat=2)),True)
    elif s=="all":
        check((a,b,c),(0,0,0))
    else:
        x,y,v,w=s
        for t in range(-4,5):check(a*(x+v*t)+b*(y+w*t),c)
        for X,Y in product(range(-5,6),repeat=2):
            if a*X+b*Y==c:
                t=F(X-x,v) if v else F(Y-y,w)
                check(t.denominator,1)
                check((x+v*t,y+w*t),(X,Y))
        if b:
            r=x%abs(v);T=(r-x)//v
            check(0<=r<abs(v),True)
            check(a*r+b*(y+w*T),c)
        for lo,hi in ((-3,4),(0,3),(-7,0)):
            lower,upper=-10000,10000
            feasible=True
            for z,k in ((x,v),(y,w)):
                if not k:
                    feasible &= lo<=z<=hi
                elif k>0:
                    lower=max(lower,ceildiv(lo-z,k));upper=min(upper,(hi-z)//k)
                else:
                    lower=max(lower,ceildiv(hi-z,k));upper=min(upper,(lo-z)//k)
            pred={(x+v*t,y+w*t) for t in range(lower,upper+1)} if feasible and lower<=upper else set()
            real={(X,Y) for X,Y in product(range(lo,hi+1),repeat=2) if a*X+b*Y==c}
            check(pred,real)

for a,b in product(range(1,13),repeat=2):
    for c in range(-3,70):
        s=sol(a,b,c)
        if s is None: N=0
        else:
            x,y,v,w=s
            N=max(0,y//(-w)-ceildiv(-x,v)+1)
        check(N,sum(a*X+b*Y==c for X in range(max(0,c//a)+1) for Y in range(max(0,c//b)+1)))

# General whole-vector reduction using determinant-one column blocks.
rng=random.Random(2)
for _ in range(500):
    n=rng.randrange(1,7)
    a=[rng.randint(-30,30) for _ in range(n)]
    if not any(a): a[0]=1
    U=[[int(i==j) for j in range(n)] for i in range(n)]
    a0=a.copy()
    i=next(i for i,v in enumerate(a) if v)
    a[0],a[i]=a[i],a[0]
    for row in U:row[0],row[i]=row[i],row[0]
    if a[0]<0:
        a[0]=-a[0]
        for row in U:row[0]=-row[0]
    for j in range(1,n):
        e,b=a[0],a[j];d,s,t=ext(e,b)
        check(s*(e//d)+t*(b//d),1)
        for row in U:
            x,y=row[0],row[j]
            row[0],row[j]=s*x+t*y,-(b//d)*x+(e//d)*y
        a[0],a[j]=d,0
    check(a,[gcd(*a0)]+[0]*(n-1))
    check([sum(a0[i]*U[i][j] for i in range(n)) for j in range(n)],a)
    p=[rng.randint(-4,4) for _ in range(n)]
    x=[sum(row[j]*p[j] for j in range(n)) for row in U]
    check(sum(v*w for v,w in zip(a0,x)),a[0]*p[0])

for a,b,c,d,e,f in product(range(-2,3),repeat=6):
    delta=a*d-b*c
    if delta:
        x,y=F(d*e-b*f,delta),F(a*f-c*e,delta)
        check(a*x+b*y,e);check(c*x+d*y,f)
        integral=(x.denominator==y.denominator==1)
        check(integral,(d*e-b*f)%delta==0 and (a*f-c*e)%delta==0)
    elif a or b:
        predicted=(a*f==c*e and b*f==d*e and e%gcd(a,b)==0)
        if predicted:
            x,y,_,_=sol(a,b,e);check(c*x+d*y,f)
        else:
            check(not any(a*x+b*y==e and c*x+d*y==f for x,y in product(range(-4,5),repeat=2)),True)

def coins(a):
    H=(a[0]-1)*sum(a[1:])
    # include extra entries so independent checking of the conductor is possible
    S=[True]+[False]*(H+2*max(a)+1)
    for s in range(1,len(S)):
        S[s]=any(v<=s and S[s-v] for v in a)
    m=a[0];w=[next(s for s in range(r,len(S),m) if S[s]) for r in range(m)]
    check(max(w)<=H,True)
    for s in range(len(S)):
        check(S[s],s>=w[s%m])
    gaps=[s for s in range(len(S)) if not S[s]]
    check(len(gaps),sum(w)//m-(m-1)//2 if m%2 else F(sum(w),m)-F(m-1,2))
    check(max(gaps,default=-1),max(w)-m)
    return gaps

for a,b in product(range(1,22),repeat=2):
    if gcd(a,b)!=1:continue
    gaps=coins([a,b])
    G=a*b-a-b
    check(max(gaps,default=-1),G)
    check(len(gaps),(a-1)*(b-1)//2)
    for n in range(G+1):check((n in gaps)!=(G-n in gaps),True)
for a in ([4,7,9],[7,10,13],[1,8,9],[6,10,15],[8,12,15]):
    coins(a)
check(coins([4,7,9]),[1,2,3,5,6,10])
print(f"TL-02: {count} exact checks PASS")
