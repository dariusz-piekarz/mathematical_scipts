"""Finite exact regressions for indices, division and Newton slopes; not a substitute for proof."""
from fractions import Fraction as Q
from random import Random

checks=0
def check(b):
    global checks
    assert b
    checks+=1

def norm(x,p):
    x=Q(x)
    if not x:return Q(0)
    a,b=abs(x.numerator),x.denominator
    e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return Q(p)**(-e)

def clean(f):return {i:Q(a) for i,a in f.items() if a}
def plus(f,g):
    h=f.copy()
    for i,b in g.items():h[i]=h.get(i,0)+b
    return clean(h)
def scale(f,a):return clean({i:a*b for i,b in f.items()})
def mul(f,g):
    h={}
    for i,a in f.items():
        for j,b in g.items():h[i+j]=h.get(i+j,0)+a*b
    return clean(h)
def gauss(f,r,p):return max((norm(a,p)*r**i for i,a in f.items()),default=Q(0))
def extrema(f,r,p):
    M=gauss(f,r,p)
    assert M
    I=[i for i,a in f.items() if norm(a,p)*r**i==M]
    return min(I),max(I)
def divide(g,P):
    assert P
    N=max(P)
    assert P[N]==1
    q={}
    R=g.copy()
    while R and max(R)>=N:
        k=max(R)
        b=R[k]
        term={k-N:b}
        q=plus(q,term)
        R=plus(R,scale(mul(term,P),-1))
    return q,R

rng=Random(1414)
for p in (2,3,5,7):
    for r in (Q(1,p),Q(1),Q(p),Q(3,4),Q(5,3)):
        for _ in range(90):
            f=clean({i:Q(rng.randrange(-20,21),rng.choice((1,p,p*p))) for i in range(7)})
            g=clean({i:Q(rng.randrange(-20,21),rng.choice((1,p,p*p))) for i in range(5)})
            if not f or not g:continue
            h=mul(f,g)
            m,N=extrema(f,r,p);u,V=extrema(g,r,p)
            check(extrema(h,r,p)==(m+u,N+V))
            check(gauss(h,r,p)==gauss(f,r,p)*gauss(g,r,p))
            P=scale({i:a for i,a in f.items() if i<=N},1/f[N])
            H=scale({i:a for i,a in f.items() if i>N},1/f[N])
            check(gauss(P,r,p)==r**N and extrema(P,r,p)[1]==N)
            check(gauss(H,r,p)<r**N)
            Qg,R=divide(g,P)
            check(plus(mul(P,Qg),R)==g)
            check(not R or max(R)<N)
            check(gauss(Qg,r,p)<=gauss(g,r,p)/r**N)
            check(gauss(R,r,p)<=gauss(g,r,p))
            check(gauss(plus(mul(plus(P,H),Qg),R),r,p)==max(r**N*gauss(Qg,r,p),gauss(R,r,p)))
            # Polynomial iteration of Q <- Q_P(G-HQ); check contraction
            # and residual of the finite approximation to analytic division.
            G={N:Q(1)}
            q={}
            qratio=gauss(H,r,p)/r**N
            prev=None
            for j in range(5):
                new,R=divide(plus(G,scale(mul(H,q),-1)),P)
                d=gauss(plus(new,scale(q,-1)),r,p)
                if prev is not None:check(d<=qratio*prev)
                check(gauss(new,r,p)<=1)
                check(gauss(plus(new,{0:Q(-1)}),r,p)<=qratio)
                W=plus(G,scale(R,-1))
                check(max(W)==N and W[N]==1 and gauss(W,r,p)==r**N)
                residual=plus(plus(mul(plus(P,H),new),R),scale(G,-1))
                check(residual==mul(H,plus(new,scale(q,-1))))
                check(gauss(residual,r,p)<=gauss(H,r,p)*d)
                prev=d;q=new
        # exact indices of split polynomial and multiplicities at every radius
        for roots in ((Q(0),),(Q(1),Q(p)),(Q(p),Q(p),Q(1,p)),(Q(0),Q(0),Q(p**2)),(Q(1,p),Q(1,p),Q(p),Q(p))):
            f={0:Q(1)}
            for a in roots:f=mul(f,clean({0:-a,1:Q(1)}))
            check(extrema(f,r,p)==(sum(norm(a,p)<r for a in roots),sum(norm(a,p)<=r for a in roots)))
            for a in set(roots):
                h=f.copy();order=0
                while h:
                    q,R=divide(h,clean({1:Q(1),0:-a}))
                    if R:break
                    order+=1;h=q
                check(order==roots.count(a))
        for N in range(10):
            # exact Newton support for the truncation of p^(n^2)
            for k in range(N):
                r0=Q(p)**(2*k+1)
                f={n:Q(p)**(n*n) for n in range(N+1)}
                check(extrema(f,r0,p)==(k,k+1))
                # infinitesimal test represented by rational neighboring s/log(p)
                # evaluate using integer slopes after scaling by denominator 2
                for sign,expected in ((1,k),(-1,k+1)):
                    s2=-2*(2*k+1)+sign
                    v=[2*n*n+n*s2 for n in range(N+1)]
                    M=min(v)
                    check([n for n,b in enumerate(v) if b==M]==[expected])
# Q3: no root of X^2+1 modulo3 among all residue classes
check(all((a*a+1)%3 for a in range(3)))
print(f"{checks} exact checks PASS")
