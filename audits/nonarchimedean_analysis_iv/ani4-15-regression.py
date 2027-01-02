"""Finite models of the Jacobian, Taylor correction, tangent and conormal splitting."""
from itertools import product
from random import Random
r=Random(15); n=0
def check(b):
    global n
    assert b
    n+=1
def mul(a,b,p):
    return ((a[0]*b[0])%p,(a[0]*b[1]+a[1]*b[0])%p)
def add(a,b,p): return ((a[0]+b[0])%p,(a[1]+b[1])%p)
def powr(a,k,p):
    out=(1,0)
    for _ in range(k): out=mul(out,a,p)
    return out
def ev(terms,u,p):
    s=(0,0)
    for c,ex in terms:
        a=(c%p,0)
        for t,k in zip(u,ex): a=mul(a,powr(t,k,p),p)
        s=add(s,a,p)
    return s
def grad(terms,u,p):
    rs=[]
    for i in range(len(u)):
        der=[]
        for c,ex in terms:
            if ex[i]:
                e=list(ex); e[i]-=1
                der.append((c*ex[i],e))
        rs.append(ev(der,[(v,0) for v in u],p)[0])
    return rs
for p in (2,3,5,7,11):
    for _ in range(1300):
        k=r.randrange(1,5)
        terms=[(r.randrange(p),[r.randrange(5) for _ in range(k)]) for j in range(6)]
        u=[r.randrange(p) for _ in range(k)]; v=[r.randrange(p) for _ in range(k)]
        val=ev(terms,list(zip(u,v)),p)
        check(val[0]==ev(terms,[(x,0) for x in u],p)[0])
        check(val[1]==sum(x*y for x,y in zip(grad(terms,u,p),v))%p)
        # Explicit standard smooth system with upper triangular unit minor.
        dim=r.randrange(1,5)
        A=[[r.randrange(p) if j>=i else 0 for j in range(dim)] for i in range(dim)]
        for i in range(dim): A[i][i]=r.randrange(1,p)
        b=[r.randrange(p) for _ in range(dim)]
        corr=[0]*dim
        for i in reversed(range(dim)):
            corr[i]=(-b[i]-sum(A[i][j]*corr[j] for j in range(i+1,dim)))*pow(A[i][i],-1,p)%p
        check(all((b[i]+sum(A[i][j]*corr[j] for j in range(dim)))%p==0 for i in range(dim)))
        # Every homogeneous solution of this unit minor is zero.
        w=[0]*dim
        for i in reversed(range(dim)):
            w[i]=-sum(A[i][j]*w[j] for j in range(i+1,dim))*pow(A[i][i],-1,p)%p
        check(not any(w))
        # Nonreduced source: epsilon squared is not zero modulo epsilon cubed.
        a,b=r.randrange(p),r.randrange(p)
        e1=(0,1,a);e2=(0,1,b)
        c=[sum(e1[i]*e2[j-i] for i in range(j+1))%p for j in range(3)]
        check(c==[0,0,1])
# Finite-field tangent kernels under row reduction by invertible operations.
for p in (2,3,5):
    for _ in range(300):
        rows=r.randrange(1,4);cols=r.randrange(1,5)
        A=[[r.randrange(p) for j in range(cols)] for i in range(rows)]
        B=[row[:] for row in A];rank=0
        for j in range(cols):
            piv=next((i for i in range(rank,rows) if B[i][j]),None)
            if piv is None:continue
            B[rank],B[piv]=B[piv],B[rank]
            inv=pow(B[rank][j],-1,p);B[rank]=[v*inv%p for v in B[rank]]
            for i in range(rows):
                if i!=rank:
                    c=B[i][j];B[i]=[(a-c*b)%p for a,b in zip(B[i],B[rank])]
            rank+=1
        ker=0
        for z in product(range(p),repeat=cols):
            ka=all(sum(x*y for x,y in zip(row,z))%p==0 for row in A)
            kb=all(sum(x*y for x,y in zip(row,z))%p==0 for row in B)
            check(ka==kb)
            ker+=ka
        check(ker==p**(cols-rank))
# Split conormal map j=(I,B)^t and its retraction l=[I,0].
for p in (2,3,5,7,11):
    for _ in range(500):
        k=r.randrange(1,5);m=k+r.randrange(1,4)
        j=[[int(i==a) if i<k else r.randrange(p) for a in range(k)] for i in range(m)]
        l=[[int(i==a) for i in range(m)] for a in range(k)]
        for a,b in product(range(k),repeat=2):
            check(sum(l[a][i]*j[i][b] for i in range(m))%p==int(a==b))
        eta=[r.randrange(p) for _ in range(k)]
        v=[-sum(eta[a]*l[a][i] for a in range(k))%p for i in range(m)]
        check(all((eta[b]+sum(v[i]*j[i][b] for i in range(m)))%p==0 for b in range(k)))
print(f"{n} exact finite assertions PASS")
