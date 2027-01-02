"""Finite exact arithmetic regressions for positive-characteristic equations."""
from math import comb, factorial
from random import Random
rng=Random(25)
checks=0


def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1


def add(a,b,p):
    return [(x+y)%p for x,y in zip(a,b)]


def scale(a,c,p):
    return [(x*c)%p for x in a]


def sub(a,b,p):
    return add(a,scale(b,-1,p),p)


def mul(a,b,p):
    N=len(a)
    out=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i):
                out[i+j]=(out[i+j]+x*b[j])%p
    return out


def D(a,p,k=1):
    N=len(a)
    for _ in range(k):
        a=[(i*a[i])%p for i in range(1,N)]+[0]
    return a


def delta(a,p,n):
    N=len(a)
    return [(comb(i,n)*a[i])%p for i in range(n,N)]+[0]*min(n,N)


def power(a,k,p):
    r=[1]+[0]*(len(a)-1)
    while k:
        if k&1:r=mul(r,a,p)
        a=mul(a,a,p)
        k//=2
    return r


def Xpower(j,N):
    return [int(i==j) for i in range(N)]


def canonical(f,k,p):
    N=len(f)
    y=[0]*N
    for m in range(N-k):
        c=1
        for j in range(1,k+1):
            c=c*(m+j)%p
        if c:
            y[m+k]=f[m]*pow(c,-1,p)%p
        else:
            assert f[m]==0
    return y


for p in (2,3,5,7,11):
    N=4*p # ideal (X^N) stable under D since p | N
    one=Xpower(0,N)
    zero=[0]*N
    for k in range(1,p):
        for m in range(N):
            v=Xpower(m,N)
            image_membership= (m%p < p-k)
            eq(D(v,p,p-k)==zero,image_membership)
            eq(D(v,p,k)==zero,m%p<k)
            if image_membership:
                eq(D(canonical(v,k,p),p,k),v)
        for _ in range(30):
            y=[rng.randrange(p) for _ in range(N)]
            f=D(y,p,k)
            eq(D(f,p,p-k),zero)
            eq(D(canonical(f,k,p),p,k),f)
            eq(D(sub(y,canonical(f,k,p),p),p,k),zero)
            eq(D(y,p,k),scale(delta(y,p,k),factorial(k),p))
    for _ in range(45):
        a=[rng.randrange(p) for _ in range(N)]
        f=[rng.randrange(p) for _ in range(N)]
        eq(D(f,p,p),zero)
        T=lambda v:sub(D(v,p),mul(a,v,p),p)
        tf=f[:]
        for j in range(p):
            tf=T(tf)
        P=scale(add(power(a,p,p),D(a,p,p-1),p),-1,p)
        eq(tf,mul(P,f,p))
    # gauge with a=h'/h; exact inverses truncated modulo X^N
    for _ in range(30):
        h=[1]+[rng.randrange(p) for _ in range(N-1)]
        inv=[1]+[0]*(N-1)
        for n in range(1,N):
            inv[n]=-sum(h[i]*inv[n-i] for i in range(1,n+1))%p
        eq(mul(h,inv,p),one)
        a=mul(D(h,p),inv,p)
        eq(add(power(a,p,p),D(a,p,p-1),p),zero)
        T=lambda v:sub(D(v,p),mul(a,v,p),p)
        th=one
        proj=zero
        for j in range(p):
            term=scale(mul(Xpower(j,N),th,p),(-1)**j*pow(factorial(j)%p,-1,p),p)
            proj=add(proj,term,p)
            th=T(th)
        eq(th,zero)
        eq(proj[0],1)
        eq(T(proj),zero)
        c=[rng.randrange(p) if j%p==0 else 0 for j in range(N)]
        eq(T(mul(proj,c,p)),zero)


# matrix operations on d=2 truncated power series; no commutativity assumed.
def mz(N):return [[[0]*N for _ in range(2)] for _ in range(2)]
def mi(N):
    out=mz(N)
    for i in range(2):out[i][i][0]=1
    return out

def mm(a,b,p):
    r=mz(len(a[0][0]))
    for i,j,k in ((i,j,k) for i in range(2) for j in range(2) for k in range(2)):
        r[i][j]=add(r[i][j],mul(a[i][k],b[k][j],p),p)
    return r


def ma(a,b,p):
    return [[add(a[i][j],b[i][j],p) for j in range(2)] for i in range(2)]


def ms(a,c,p):
    return [[scale(a[i][j],c,p) for j in range(2)] for i in range(2)]


def md(a,p):
    return [[D(a[i][j],p) for j in range(2)] for i in range(2)]


def mdelta(a,p,n):
    return [[delta(a[i][j],p,n) for j in range(2)] for i in range(2)]


def mscalar(a,c,p):
    return [[mul(a[i][j],c,p) for j in range(2)] for i in range(2)]


def mpow(a,n,p):
    out=mi(len(a[0][0]))
    for _ in range(n):out=mm(out,a,p)
    return out


for p in (2,3,5,7):
    N=3*p
    ident=mi(N)
    zero=mz(N)
    for _ in range(15):
        A=[[[rng.randrange(p) for _ in range(N)] for _ in range(2)] for _ in range(2)]
        Y=[[[rng.randrange(p) for _ in range(N)] for _ in range(2)] for _ in range(2)]
        T=lambda v:ma(md(v,p),ms(mm(A,v,p),-1,p),p)
        py,pi=Y,ident
        for j in range(p):
            py=T(py);pi=T(pi)
        eq(py,mm(pi,Y,p))
        # constant-matrix curvature
        Ac=[[[A[i][j][0]]+[0]*(N-1) for j in range(2)] for i in range(2)]
        z=ident
        for _ in range(p):z=ma(md(z,p),ms(mm(Ac,z,p),-1,p),p)
        eq(z,ms(mpow(Ac,p,p),-1,p))
    for _ in range(15):
        # H=I+U with U(0)=0, exact inverse in truncated ring.
        U=[[[0]+[rng.randrange(p) for _ in range(N-1)] for j in range(2)] for i in range(2)]
        H=ma(ident,U,p)
        inv=ident
        V=ident
        for n in range(1,N):
            V=mm(V,ms(U,-1,p),p)
            inv=ma(inv,V,p)
        eq(mm(H,inv,p),ident)
        eq(mm(inv,H,p),ident)
        A=mm(md(H,p),inv,p)
        T=lambda v:ma(md(v,p),ms(mm(A,v,p),-1,p),p)
        z=ident
        proj=zero
        for j in range(p):
            proj=ma(proj,ms(mscalar(z,Xpower(j,N),p),
                            (-1)**j*pow(factorial(j)%p,-1,p),p),p)
            z=T(z)
        eq(z,zero)
        eq(T(proj),zero)
        eq([[proj[i][j][0] for j in range(2)] for i in range(2)],[[1,0],[0,1]])
        # Hasse derivative Delta^n does not preserve (X^N) for all n.
        # Compare compatibility only through degree N−1−m−n, where
        # exact full-series values are determined by the truncations.
        B=[mm(mdelta(H,p,n),inv,p) for n in range(min(N,7))]
        for m in range(4):
            for n in range(4):
                if m+n>=len(B) or m+n>=N:continue
                lhs=ms(B[m+n],comb(m+n,m),p)
                rhs=zero
                for i in range(m+1):
                    rhs=ma(rhs,mm(mdelta(B[n],p,i),B[m-i],p),p)
                for i in range(2):
                    for j in range(2):
                        eq(lhs[i][j][:N-m-n],rhs[i][j][:N-m-n])
        for n in range(len(B)):
            eq([[B[n][i][j][0] for j in range(2)] for i in range(2)],
               [[H[i][j][n] for j in range(2)] for i in range(2)])


# Artin–Schreier formal formula and exact order / coefficients.
for p in (2,3,5,7):
    for f in (1,2,3):
        q=p**f
        N=50
        zero=[0]*N
        for _ in range(25):
            a=[0]+[rng.randrange(p) for _ in range(N-1)]
            y=zero
            g=a
            while any(g):
                y=sub(y,g,p)
                g=power(g,q,p)
            eq(sub(power(y,q,p),y,p),a)
            eq(y[0],0)
            for c in range(p):
                z=add(y,scale(Xpower(0,N),c,p),p)
                eq(sub(power(z,q,p),z,p),a)
        y=zero
        m=1
        while m<N:
            y[m]=-1%p
            m*=q
        eq(sub(power(y,q,p),y,p),Xpower(1,N))

for p in (2,3,5,7,11):
    N=4*p
    T=lambda v:sub(D(v,p),v,p)
    for _ in range(50):
        b=[rng.randrange(p) for _ in range(N)]
        y=b[:]
        for j in range(p-1):
            y=T(y)
        y=scale(y,-1,p)
        eq(T(y),b)
        z=y[:]
        for j in range(p):
            z=T(z)
        eq(z,scale(y,-1,p))
print(f"ANI1-25: {checks} exact checks PASS")
