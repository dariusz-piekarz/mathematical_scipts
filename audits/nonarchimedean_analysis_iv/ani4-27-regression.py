"""Finite exact ultrametric ball-tree and retraction regression."""
from random import Random
r=Random(27)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Base-p residues mod p^N. A ball is (residue, depth). Its radius is p^-depth.
# All arguments use integers; hyperbolic lengths are units log p.
def vp(x,p,N):
    x=abs(x)
    if x==0:return N
    k=0
    while k<N and x%p==0:k+=1;x//=p
    return k
def ball(a,d,p):
    return (a%(p**d),d)
def contains(x,y,p): # x <= y
    a,d=x;b,e=y
    return d>=e and a%(p**e)==b
def join(x,y,p,N):
    a,d=x;b,e=y
    return ball(a,min(d,e,vp(a-b,p,N)),p)
def dist(x,y,p,N):
    return x[1]+y[1]-2*join(x,y,p,N)[1]
def enlarge(x,d,p):
    return ball(x[0],min(x[1],d),p)
for p in (2,3,5,7):
    N=12
    for _ in range(6000):
        x,y,z=[ball(r.randrange(p**N),r.randrange(N+1),p) for i in range(3)]
        j=join(x,y,p,N)
        eq(contains(x,j,p),True)
        eq(contains(y,j,p),True)
        eq(j,join(y,x,p,N))
        eq(dist(x,x,p,N),0)
        eq(dist(x,y,p,N)==0,x==y)
        eq(dist(x,y,p,N)<=dist(x,z,p,N)+dist(z,y,p,N),True)
        eq(dist(x,y,p,N),dist(x,j,p,N)+dist(j,y,p,N))
        if contains(x,z,p) and contains(y,z,p):eq(contains(j,z,p),True)
        t=r.randrange(N+1)
        w=enlarge(x,t,p)
        eq(contains(x,w,p),True)
        b=r.randrange(p**N)
        # negative log of |T-b| = min(ball depth, valuation center-b)
        comp=lambda u:min(u[1],vp(u[0]-b,p,N))
        eq(comp(w),min(t,comp(x)))
        # Retraction to skeleton centered at 0 preserves |T|.
        projection=enlarge(x, min(x[1],vp(x[0],p,N)),p)
        eq(projection,ball(0,min(x[1],vp(x[0],p,N)),p))
        eq(enlarge(projection,projection[1],p),projection)
        eq(min(x[1],vp(x[0],p,N)),min(projection[1],vp(projection[0],p,N)))
# Exact oscillation over all residue classes for a finite depth tree.
for p in (2,3,5,7):
    N=4
    for _ in range(500):
        x,y=[ball(r.randrange(p**N),r.randrange(N+1),p) for i in range(2)]
        values=[min(y[1],vp(y[0]-a,p,N))-min(x[1],vp(x[0]-a,p,N)) for a in range(p**N)]+[0]
        eq(max(values)-min(values),dist(x,y,p,N))
        # Permuting indices and subtracting a constant preserves oscillation.
        v=values[r.randrange(len(values))]
        eq(max(t-v for t in values)-min(t-v for t in values),dist(x,y,p,N))
print(f'{checks} exact assertions PASS')
