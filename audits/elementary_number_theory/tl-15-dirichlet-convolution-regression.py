from math import gcd,comb,prod
from fractions import Fraction
from functools import lru_cache

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

@lru_cache(maxsize=None)
def divs(n):
    return tuple(d for d in range(1,n+1) if n%d==0)

@lru_cache(maxsize=None)
def factor(n):
    k=2
    out=[]
    while k*k<=n:
        v=0
        while n%k==0:
            n//=k
            v+=1
        if v:
            out.append((k,v))
        k+=1
    if n>1:
        out.append((n,1))
    return tuple(out)

def mu(n):
    fs=factor(n)
    return 0 if any(e>=2 for _,e in fs) else (-1)**len(fs)

def liouville(n):
    return (-1)**sum(e for _,e in factor(n))

def jordan(k,n):
    return prod(p**(k*e)-p**((e-1)*k) for p,e in factor(n))

def conv(f,g,N):
    return {n:sum(f[d]*g[n//d] for d in divs(n)) for n in range(1,N+1)}

def inverse(f,N):
    g={1:Fraction(1,f[1])}
    for n in range(2,N+1):
        g[n]=-sum(f[d]*g[n//d] for d in divs(n) if d>1)/f[1]
    return g

N=600
E={n:int(n==1) for n in range(1,N+1)}
U={n:1 for n in E}
M={n:mu(n) for n in E}
I={n:n for n in E}
Q={n:mu(n)**2 for n in E}
L={n:liouville(n) for n in E}
R={n:int(all(e%2==0 for _,e in factor(n))) for n in E}
F={n:Fraction((n*n+2)%7-3,3) for n in E}
F[1]=Fraction(2,3)
G={n:Fraction((n*3+1)%11-5,4) for n in E}
H={n:Fraction(n%5-2,2) for n in E}
fg=conv(F,G,N)
gf=conv(G,F,N)
fgh=conv(fg,H,N)
f_gh=conv(F,conv(G,H,N),N)
sumgh={n:G[n]+H[n] for n in E}
dis1=conv(F,sumgh,N)
dis2=conv(F,H,N)
fi=conv(F,inverse(F,N),N)
FU=conv(F,U,N)
mob_back=conv(M,FU,N)
for n in E:
    check(fg[n]==gf[n])
    check(fgh[n]==f_gh[n])
    check(dis1[n]==fg[n]+dis2[n])
    check(fi[n]==E[n])
    check(mob_back[n]==F[n])
check(conv(M,U,N)==E)
check(conv(Q,L,N)==E)
check(conv(L,U,N)==R)
check(conv(Q,R,N)==U)
check(inverse(U,N)==M)
phi=conv(I,M,N)
check(inverse(phi,N)==conv(U,{n:mu(n)*n for n in E},N))
for k in range(1,5):
    power={n:n**k for n in E}
    jp=conv(power,M,N)
    for n in E:
        check(jp[n]==jordan(k,n))
    check(conv(jp,U,N)==power)
d=U
D={1:d}
for k in range(2,6):
    d=conv(d,U,N)
    D[k]=d
    for n in E:
        check(d[n]==prod(comb(e+k-1,k-1) for _,e in factor(n)))
for k in (1,2,3):
    for l in (1,2):
        check(conv(D[k],D[l],N)==D[k+l])
for f,g in [(I,M),(Q,L),(L,I)]:
    c=conv(f,g,N)
    inv=inverse(f,N)
    for m in range(1,51):
        for n in range(1,min(50,N//m)+1):
            if gcd(m,n)==1:
                check(c[m*n]==c[m]*c[n])
                check(inv[m*n]==inv[m]*inv[n])
for cap in range(1,61):
    mf={n:sum(F[n*j] for j in range(1,cap//n+1)) for n in range(1,cap+1)}
    for n in mf:
        check(sum(mu(d)*mf[n*d] for d in range(1,cap//n+1))==F[n])
for x in range(1,101):
    check(sum(FU[n] for n in range(1,x+1))==sum(F[d]*(x//d) for d in range(1,x+1)))
    check(sum(mu(d)*(x//d) for d in range(1,x+1))==1)
# log identities: compare exponents of every prime exactly instead of floats
for n in E:
    for p,e in factor(n):
        exponent=sum(dict(factor(d)).get(p,0)*mu(n//d) for d in divs(n))
        check(exponent==int(len(factor(n))==1))
print(f"TL-15: {checks} exact checks PASS")
