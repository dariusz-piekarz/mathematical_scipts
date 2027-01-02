"""Exact geometric-series, finite character, and multiplier regressions."""
from fractions import Fraction as F
from itertools import product
from random import Random

checks=0
def check(c):
    global checks
    assert c
    checks+=1

# Strip the common self-dual factor s0=q^(cd/2), which may be
# irrational. Check the coefficient after multiplying by s0.
for q,d,c,m,alpha in product((2,3,4,5,9),(1,2,3),range(-3,4),range(-4,5),(1,2,3)):
    J=c+m
    qa=F(q)**alpha
    Q=F(q)**d
    # Tail beyond a variable finite truncation, using an independent
    # summation with exact residual geometric series.
    lower=J-8
    tail=(1-1/Q)*(qa**lower)/(qa-1)
    truncated=sum((1-1/Q)*qa**j for j in range(lower,J-1))+qa**(J-1)
    coeff=tail+truncated
    expected=qa**J*(1-1/(Q*qa))/(qa-1)
    check(coeff==expected)
    C_s0=(qa-1)/(qa**c*(1-1/(Q*qa)))
    check(C_s0*coeff==qa**m)
    for n in (-3,0,3):
        interior=C_s0*(1-1/Q)*qa**n/(qa-1)
        check(interior==(1-1/Q)*qa**(n-c)/(1-1/(Q*qa)))
        # Integral on whole field of D^alpha chi_{D_n}, divide by s0.
        exterior=-C_s0*Q**(-n)*(1-1/Q)*qa**n/(qa-1)
        check(Q**(-n)*interior+exterior==0)

# Check the exceptional shell using exact sums of roots of unity on
# finite quotients (Z/p^k)^d. The pairing conductor is shifted by the
# chosen finite group coordinates; the boundary is still determined by
# p-adic divisibility.
def cyc(p,k,exps):
    N=p**k;m=N//p;deg=N-m
    a=[0]*N
    for e in exps:a[e%N]+=1
    for i in range(m):
        t=a[deg+i]
        for j in range(p-1):a[i+j*m]-=t
    return tuple(a[:deg])

def val(x,p,k):
    if not x:return k
    t=0
    while x%p==0:x//=p;t+=1
    return t

for p,k,d in [(2,4,1),(3,3,1),(5,2,1),(2,2,2),(3,2,2)]:
    N=p**k
    G=list(product(range(N),repeat=d))
    zero=(0,)*len(cyc(p,k,[]))
    for xi in G:
        J=k-min(val(x,p,k) for x in xi)
        for j in range(k):
            shell=[y for y in G if min(val(t,p,k) for t in y)==j]
            phases=[sum(x*y for x,y in zip(xi,y)) for y in shell]
            # sum(1-psi) directly in cyclotomic basis
            s=cyc(p,k,[0]*len(shell))
            ph=cyc(p,k,[-e for e in phases])
            diff=tuple(a-b for a,b in zip(s,ph))
            if j>=J:expected=0
            elif j==J-1:expected=p**(d*(k-j))
            else:expected=len(shell)
            check(diff==(expected,)+(0,)*(len(zero)-1))

# Weighted diagonal graph norm; powers agree and norm controls lower powers.
rng=Random(1801)
for q,c,alpha,beta in product((2,3,5),(-2,0,2),(1,2),(1,2)):
    ns=list(range(-5,6))
    A=[F(q)**(alpha*(n+1-c)) for n in ns]
    B=[F(q)**(beta*(n+1-c)) for n in ns]
    AB=[F(q)**((alpha+beta)*(n+1-c)) for n in ns]
    for _ in range(10):
        f=[F(rng.randrange(-7,8),rng.randrange(1,7)) for n in ns]
        check([a*b*x for a,b,x in zip(A,B,f)]==[a*x for a,x in zip(AB,f)])
        check(sum((b*x)**2 for b,x in zip(B,f))<=sum(x*x+(a*x)**2 for a,x in zip(AB,f)))
        full=sum((1+a*a)*x*x for a,x in zip(A,f))
        for t in range(len(ns)+1):
            partial=sum((1+a*a)*x*x for a,x in zip(A[:t],f[:t]))
            remainder=sum((1+a*a)*x*x for a,x in zip(A[t:],f[t:]))
            check(full==partial+remainder)

# Exact finite models for the range and its non-closed limiting example.
for q,alpha,c in product((2,3,5),(1,2),(-2,0,2)):
    for length in range(1,21):
        lam=[F(q)**(alpha*(-j+1-c)) for j in range(1,length+1)]
        check(sum((g/l)**2 for g,l in zip(lam,lam))==length)
        check(sum(g*g for g in lam)==lam[0]**2*(1-F(q)**(-2*alpha*length))/(1-F(q)**(-2*alpha)))
        check([l*(g/l) for l,g in zip(lam,lam)]==lam)

print(f"{checks} exact finite-model checks PASS")
