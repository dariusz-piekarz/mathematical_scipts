"""Finite exact regressions; analytic statements are proved in the chapter."""
from fractions import Fraction as Q
from math import factorial, comb
from random import Random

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
def mod(x,p,k):
    x=Q(x)
    M=p**k
    assert x.denominator%p
    return x.numerator*pow(x.denominator,-1,M)%M
def gamma_table(p,M,N):
    g=[1]
    for n in range(N):
        g.append(g[-1]*(-n if n%p else -1)%M)
    return g
def mul(f,g):
    h=[Q(0)]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):h[i+j]+=a*b
    return h
def val(f,x):
    s=Q(0)
    for a in reversed(f):s=s*x+a
    return s
def power_sums(L):
    falling=[[Q(1)]]
    for i in range(L+1):falling.append(mul(falling[-1],[-i,1]))
    coeff=[1]
    out={}
    for l in range(1,L+1):
        nextc=[0]*(l+1)
        for i,c in enumerate(coeff):
            nextc[i]+=i*c
            nextc[i+1]+=c
        coeff=nextc
        f=[Q(0)]*(l+2)
        for i,c in enumerate(coeff):
            for j,b in enumerate(falling[i+1]):f[j]+=Q(c,i+1)*b
        out[l]=f
    return out

rng=Random(1616)
S=power_sums(24)
for p in (2,3,5,7,11):
    for h in range(1,5):
        M=p**h
        units=[x for x in range(M) if x%p]
        prod=1
        for a in units:prod=prod*a%M
        check(prod==((-1)%M if p>2 or h==2 else 1))
        expected=[1,M-1] if p>2 else ([1] if h==1 else ([1,3] if h==2 else [1,M-1,1+M//2,M//2-1]))
        check(sorted(x for x in units if x*x%M==1)==sorted(expected))
        # Gamma reflection modulo a high enough power, and periodicity
        K=max(h,3)
        P=p**K
        g=gamma_table(p,P,3*P+5)
        for _ in range(180):
            n=rng.randrange(P)
            shift=rng.randrange(1,3)
            dif=g[n+shift*M]-g[n]
            check(dif%(p**(h if p>2 or h!=2 else 1))==0)
            m=(1-n)%P
            if p==2:
                expectedH=-1 if n%4 in (0,1) else 1
            else:
                expectedH=(-1)**(n%p or p)
            check(g[n]*g[m]%P==expectedH%P)
            check(g[n+1]==g[n]*(-n if n%p else -1)%P)
    for l,f in S.items():
        check(max(norm(c,p) for c in f)<=p**((len(bin(l+1))-3) if p==2 else (next(k for k in range(30) if p**(k+1)>l+1))))
        for n in range(15):check(val(f,n)==sum(k**l for k in range(n)))
    # Test the analytic interpolation via truncated log/exp at integer arguments.
    # Terms after the finite cutoffs have valuations >= precision.
    H=1 if p>2 else 3
    M=p**H
    for prec in (3,4,5):
        P=p**prec
        table=gamma_table(p,P,10*M+M)
        lmax=3*prec+5
        for l in range(1,lmax+1):
            # exact norm bound used in analytic proof
            floorlog=next(k for k in range(30) if p**(k+1)>l+1)
            check(H*l-v(l,p)-floorlog >= (1 if p>2 else 2))
        for _ in range(20):
            a=rng.randrange(M);n=rng.randrange(10)
            J=[a+j for j in range(M) if (a+j)%p]
            C=(-1)**M
            for z in J:C*=z
            check((C-1)%M==0)
            logC=Q(0)
            for l in range(1,lmax+1):
                logC+=Q((-1)**(l+1)*(C-1)**l,l)
            # evaluate power sums using exact polynomials
            L=n*logC
            for l in range(1,lmax+1):
                poly=S[l]
                ps=val(poly,n)
                check(ps==sum(k**l for k in range(n)))
                L+=Q((-1)**(l+1),l)*sum(Q(M,z)**l for z in J)*ps
            x=mod(L,p,prec)
            check(x%p**(1 if p>2 else 2)==0)
            # exponential half of proof, from residue value of logarithm
            e=sum(Q(x**j,factorial(j)) for j in range(2*prec+5))
            check(table[a]*mod(e,p,prec)%P==table[a+M*n])
    # Explicit interpolation values of principal units and parity factors
    if p>2:
        for a in range(1,p):
            P=p**4
            # unique Teichmuller lift is a^(p^r) once r is large enough
            omega=pow(a,p**4,P)
            check(omega%p==a and pow(omega,p-1,P)==1)
            b=a*pow(omega,-1,P)%P
            check(b%p==1)
            for n in range(40):
                check(pow(omega,n%(p-1),P)*pow(b,n,P)%P==pow(a,n,P))
    else:
        for a in range(1,32,2):
            eps=1 if a%4==1 else -1
            b=eps*a
            check(b%4==1)
            for n in range(20):check(eps**(n%2)*pow(b,n,64)%64==pow(a,n,64))
check(gamma_table(2,16,5)[1]==15 and gamma_table(2,16,5)[5]==13)
for p in (2,3,5,7):
    H=1 if p>2 else 3
    P=p**60
    gamma=gamma_table(p,P,50)
    for n in range(51):
        coeff=sum((-1)**(n-j)*comb(n,j)*gamma[j] for j in range(n+1))
        check(coeff%p**v(factorial(n//p**H),p)==0)
    if p>2:
        check(v(gamma[1]-gamma[0],p)==0)
print(f"{checks} exact checks PASS")
