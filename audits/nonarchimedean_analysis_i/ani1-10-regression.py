"""Finite exact checks for ANI1-10. They do not prove general results."""
from fractions import Fraction as Q
from itertools import product, combinations

def val(x,p):
    x=Q(x)
    if not x: return float('inf')
    a,b=abs(x.numerator),x.denominator
    e=0
    while a%p==0: a//=p; e+=1
    while b%p==0: b//=p; e-=1
    return e

def norm(x,p):
    return Q(0) if not x else Q(p)**(-val(x,p))

def vn(xs,p): return max((norm(x,p) for x in xs),default=Q(0))
def vs(a,b): return tuple(x-y for x,y in zip(a,b))
def va(a,b): return tuple(x+y for x,y in zip(a,b))
def mv(A,x): return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def mm(A,B): return tuple(mv(tuple(zip(*B)),row) for row in A)
def rank(A):
    a=[list(map(Q,row)) for row in A]
    if not a: return 0
    r=0
    for j in range(len(a[0])):
        pi=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pi is None: continue
        a[r],a[pi]=a[pi],a[r]
        lead=a[r][j]; a[r]=[v/lead for v in a[r]]
        for i in range(r+1,len(a)):
            lead=a[i][j]; a[i]=[x-lead*y for x,y in zip(a[i],a[r])]
        r+=1
    return r
def digit_embed(x,p):
    out=0; place=1
    while x:
        x,d=divmod(x,p)
        out+=d*place; place*=p*p
    return out

count=0
I=((1,0),(0,1))
for p in (2,3,5,7):
    points=list(product(range(-3,4),repeat=2))
    A=((p,1),(0,1))
    Ai=((Q(1,p),-Q(1,p)),(0,1))
    assert mm(A,Ai)==mm(Ai,A)==I
    count+=2
    for e in product((-1,0,1),repeat=4):
        E=((p*e[0],p*e[1]),(p*e[2],p*e[3]))
        for h in points:
            assert vn(va(h,mv(E,h)),p)==vn(h,p)
            count+=1
    F=lambda x:va(mv(A,x),(x[0]**2,x[1]**2))
    ball=[tuple(p*p*t for t in h) for h in points]
    for x,y in combinations(ball,2):
        df=vs(F(x),F(y)); h=vs(x,y)
        d=mv(Ai,df)
        assert vn(vs(d,h),p)<=Q(1,p)*vn(h,p)
        assert vn(d,p)==vn(h,p)
        count+=2
    f=lambda h:h[0] if norm(h[0],p)==norm(h[1],p) else 0
    for j in range(1,12):
        t=p**j
        assert f((t,0))==f((0,t))==0
        assert norm(f((t,t)),p)==vn((t,t),p)
        count+=2
    for a,b in combinations(range(p**2),2):
        assert norm(digit_embed(a,p)-digit_embed(b,p),p)==norm(a-b,p)**2
        count+=1
for p in (3,5,7):
    B=((2,0),(1,2))
    Bi=((Q(1,2),0),(-Q(1,4),Q(1,2)))
    assert mm(B,Bi)==mm(Bi,B)==I
    count+=2
    ys=list(product([1+p*i for i in range(-2,3)],repeat=2))
    F=lambda x,y:(y[0]*y[0]-x[0],y[1]*y[1]+y[0]-x[1])
    for y,v in product(ys,repeat=2):
        d=vs(y,v)
        x=(1,2); u=(1+p,2-p)
        dx=vs(x,u)
        rem=vs(va(vs(F(x,y),F(u,v)),dx),mv(B,d))
        assert rem==tuple((y[i]-v[i])*(y[i]+v[i]-2) for i in range(2))
        assert vn(rem,p)<=Q(1,p)*max(vn(dx,p),vn(d,p))
        D=((2*y[0],0),(1,2*y[1]))
        Di=((Q(1,2*y[0]),0),(-Q(1,4*y[0]*y[1]),Q(1,2*y[1])))
        assert mm(D,Di)==mm(Di,D)==I
        xv=(v[0]**2,v[1]**2+v[0])
        assert F(xv,v)==(0,0)
        assert vn(mv(Bi,F(xv,y)),p)==vn(vs(y,v),p)
        count+=5
# Rank block identity with all small integer blocks, including
# nontrivial off-diagonal entries and arbitrary residual rank.
for a,b,c,d,e,f,g,h in product((-1,0,1),repeat=8):
    H=((e,f),(g,h))
    M=((1,0,0,0),(0,1,0,0),(a,b,e,f),(c,d,g,h))
    assert rank(M)==2+rank(H)
    count+=1
print(count,'exact regression cases PASS')
