"""Finite exact regressions; the existence and uniqueness proofs are in ANI1-17."""
from fractions import Fraction as Q
from math import factorial
from random import Random
from itertools import product

checks=0
def check(b):
    global checks
    assert b
    checks+=1
def v(n,p):
    assert n
    n=abs(n);k=0
    while n%p==0:n//=p;k+=1
    return k
def norm(x,p):
    x=Q(x)
    return Q(p)**(v(x.denominator,p)-v(x.numerator,p)) if x else Q(0)
def mul(f,g,N):
    h=[Q(0)]*(N+1)
    for i,a in enumerate(f[:N+1]):
        if not a:continue
        for j,b in enumerate(g[:N+1-i]):
            if b:h[i+j]+=a*b
    return h
def rhs(g,z,N):
    h=[Q(0)]*(N+1)
    for (i,alpha),b in g.items():
        if i+sum(alpha)>N:continue
        term=[Q(0)]*i+[Q(b)]
        for a,w in zip(alpha,z):
            for _ in range(a):term=mul(term,w,N)
        for k,b0 in enumerate(term):h[k]+=b0
    return h
def solve(gs,N):
    z=[[Q(0)] for _ in gs]
    for n in range(N):
        nextv=[rhs(g,z,n)[n]/(n+1) for g in gs]
        for w,c in zip(z,nextv):w.append(c)
    return z

rng=Random(1717)
N=14
for m in (1,2,3):
    terms=[(0,(0,)*m),(1,(0,)*m),(2,(0,)*m)]
    for j in range(m):
        e=tuple(int(i==j) for i in range(m))
        terms.extend([(0,e),(1,e),(0,tuple(2*i for i in e)),(0,tuple(3*i for i in e))])
    if m>=2:
        terms.append((0,(1,1)+(0,)*(m-2)))
    for _ in range(40):
        gs=[{i:rng.randrange(-3,4) for i in terms} for j in range(m)]
        z=solve(gs,N)
        for g,w in zip(gs,z):
            check(w[0]==0)
            R=rhs(g,z,N-1)
            for n in range(N):check((n+1)*w[n+1]==R[n])
            for n in range(1,N+1):
                # normalized coefficients integral over Z (stronger test for integer data)
                check((factorial(n)*w[n]).denominator==1)
                for p in (2,3,5,7):check(norm(factorial(n)*w[n],p)<=1)
# nonintegral rational coefficients that are p-adically integral
for p in (2,3,5,7):
    for _ in range(45):
        den=[i for i in range(2,15) if i%p]
        gs=[{(0,(0,)):Q(rng.randrange(-8,9),rng.choice(den)),
             (1,(0,)):Q(rng.randrange(-8,9),rng.choice(den)),
             (0,(1,)):Q(rng.randrange(-8,9),rng.choice(den)),
             (0,(2,)):Q(rng.randrange(-8,9),rng.choice(den))}]
        z=solve(gs,N)
        for n in range(1,N+1):check(norm(factorial(n)*z[0][n],p)<=1)
        check(rhs(gs[0],z,N-1)==[(n+1)*z[0][n+1] for n in range(N)])
    # Primitive loss at unit boundary and exact critical factorial exponents
    for k in range(1,9):
        n=p**k
        check(norm(Q(p**k,n),p)==1)
        check(norm(p**k,p)==Q(1,p)**k)
        # Legendre sum without constructing enormous factorial
        j=n;s=0
        while j:
            j//=p;s+=j
        check(s*(p-1)==n-1)
# linear constant nilpotent and varying fundamental solution
def mm(A,B,M):
    m=len(A);out=[[[Q(0)]*(M+1) for _ in range(m)] for _ in range(m)]
    for i in range(m):
        for j in range(m):
            for k in range(m):
                pr=mul(A[i][k],B[k][j],M)
                out[i][j]=[a+b for a,b in zip(out[i][j],pr)]
    return out
M=8
I=[[[Q(int(i==j))]+[Q(0)]*M for j in range(2)] for i in range(2)]
A=[[[Q(0)],[Q(0),Q(2)]],[[Q(0)],[Q(0)]]]
Y=[[[Q(1)],[Q(0),Q(0),Q(1)]],[[Q(0)],[Q(1)]]]
Z=[[[Q(1)],[Q(0),Q(0),Q(-1)]],[[Q(0)],[Q(1)]]]
check(mm(Z,Y,M)==I)
check(mm(Y,Z,M)==I)
def derivative(f,M):
    return [Q(i+1)*f[i+1] if i+1<len(f) else Q(0) for i in range(M+1)]
check(mm(A,Y,M)==[[derivative(Y[i][j],M) for j in range(2)] for i in range(2)])
for b1,b2 in product(range(-10,11),repeat=2):
    x=[Q(b1),Q(0),Q(b2),Q(2,3)]
    y=[Q(b2),Q(1)]
    check(derivative(x,M)==mul([Q(0),Q(2)],y,M))
    check(derivative(y,M)==[Q(1)]+[Q(0)]*M)
# quadratic scalar y'=y² with arbitrary initial b, exact geometric coefficients
for b in range(-10,11):
    f=[Q(b)**(n+1) for n in range(M+2)]
    check(derivative(f,M)==mul(f,f,M))
for p in (2,3,5,7):
    for n in range(1,21):
        # A triangular matrix similar to diag(p, p²), with a large
        # off-diagonal entry; compare the exact norms of its powers.
        a,b=p,p*p
        off=Q(1,p**2)*(a**n-b**n)/(a-b)
        mx=max(norm(a**n,p),norm(b**n,p),norm(off,p))
        check(mx==Q(p)**(3-n))
        check(max(norm(Q(a**n,factorial(n)),p),norm(Q(b**n,factorial(n)),p),
                  norm(off/factorial(n),p))==mx*norm(Q(1,factorial(n)),p))
print(f"{checks} exact checks PASS")
