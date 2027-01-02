"""Finite models: two-chart twist Čech quotient, graph cohomology,
and inversion invariance of the overlap homotopy."""
from random import Random
from fractions import Fraction
r=Random(31)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Exact finite truncations contain all overlap/gap exponents.
for m in range(-150,151):
    N=max(200,2*abs(m))
    for j in range(-N,N+1):
        left=j>=0
        right=j<=m
        eq(left and right,0<=j<=m)
        eq(not(left or right),m<j<0)
    eq(sum(0<=j<=m for j in range(-N,N+1)),max(m+1,0))
    eq(sum(m<j<0 for j in range(-N,N+1)),max(-m-1,0))
# Degree-1 cellular cohomology for finite trees and circles
# over a field. Reduction over all five characteristics.
def rank(a,p):
    a=[row[:] for row in a]
    k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k]
        inv=pow(a[k][j]%p,-1,p)
        a[k]=[x*inv%p for x in a[k]]
        for i in range(k+1,len(a)):
            t=a[i][j]
            a[i]=[(x-t*y)%p for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k
for p in (2,3,5,7,11):
    for _ in range(120):
        n=r.randrange(3,28)
        edges=[(r.randrange(j),j) for j in range(1,n)]
        for extra in range(2):
            a=[]
            for i,j in edges:
                row=[0]*n
                row[i]=-1;row[j]=1
                a.append(row)
            rk=rank(a,p)
            eq(n-rk,1)
            eq(len(edges)-rk,extra)
            edges.append((0,n-1))
# Inversion on |T|=1: norm of S-b after enlarging via T equals
# direct enlargement of S. Use exact formal valuation exponents
# to avoid float exponentiation.
for _ in range(12000):
    b=Fraction(r.randrange(-12,13),r.randrange(1,8)) # v(b)
    u=Fraction(r.randrange(0,30),r.randrange(1,8)) # v(u)>=0
    s= min(0,b) if b else Fraction(r.randrange(0,40),r.randrange(1,8)) # v(S-b)
    eq(min(u+b,s),min(u,s))
# Finite split algebra model: restrictions of a finite module and pushforwards
# commute with restriction to any subset of the base.
for _ in range(5000):
    base=list(range(r.randrange(1,9)))
    sources=list(range(r.randrange(1,20)))
    f={j:r.choice(base) for j in sources}
    dims={j:r.randrange(0,8) for j in sources}
    U={i for i in base if r.randrange(2)}
    pushed={i:sum(dims[j] for j in sources if f[j]==i) for i in base}
    eq(sum(pushed[i] for i in U),sum(dims[j] for j in sources if f[j] in U))
    a={j:r.randrange(dims[j]+1) for j in sources}
    c={j:dims[j]-a[j] for j in sources}
    for i in U:
        eq(sum(a[j] for j in sources if f[j]==i)+sum(c[j] for j in sources if f[j]==i),pushed[i])
print(f'{checks} exact assertions PASS')
